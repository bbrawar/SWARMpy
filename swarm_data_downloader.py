import os
import requests
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timedelta
from tqdm import tqdm


def get_satellite_choice():
    """Prompt the user to select the satellite."""
    print("Select satellite data to download:")
    print("1. SAT_A")
    print("2. SAT_B")
    print("3. SAT_C")

    choice = input("Enter 1, 2, or 3: ").strip()
    satellite_map = {"1": "Sat_A", "2": "Sat_B", "3": "Sat_C"}

    if choice in satellite_map:
        return satellite_map[choice]
    else:
        print("Invalid choice. Defaulting to SAT_C.")
        return "SAT_C"


def get_date_range():
    """Prompt the user to input date range."""
    start_date_str = input("Enter start date (YYYY-MM-DD): ").strip()
    end_date_str = input("Enter end date (YYYY-MM-DD): ").strip()

    try:
        start_date = datetime.strptime(start_date_str, "%Y-%m-%d")
        end_date = datetime.strptime(end_date_str, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format. Using default range: 2022-01-08 to 2022-01-10.")
        start_date = datetime(2022, 1, 8)
        end_date = datetime(2022, 1, 10)

    return start_date, end_date


def generate_urls(satellite, start_date, end_date):
    """Generate file URLs for the given satellite and date range."""
    base_url = "https://swarm-diss.eo.esa.int/?do=download&file="
    file_path_template = (
        "swarm/Level1b/Entire_mission_data/EFIx_LP/{satellite}/"
        "SW_OPER_EFI{last}_LP_1B_{date}T000000_{date}T235959_0602.CDF.ZIP"
    )

    date = start_date
    urls = []
    while date <= end_date:
        file_path = file_path_template.format(
            satellite=satellite, last=satellite[-1], date=date.strftime("%Y%m%d")
        )
        urls.append(base_url + file_path.replace("/", "%2F"))
        date += timedelta(days=1)
    return urls


def download_file(url, output_dir):
    """Download a single file."""
    file_name = url.split("file=")[-1].split("%2F")[-1]
    output_path = os.path.join(output_dir, file_name)

    try:
        response = requests.get(url, stream=True, timeout=10)
        if response.status_code == 200:
            content_length = int(response.headers.get('Content-Length', 0))
            if content_length == 0:
                return file_name, "Failed (Empty File Content)"

            with open(output_path, "wb") as file:
                for chunk in response.iter_content(chunk_size=8192):
                    file.write(chunk)
            return file_name, "Success"
        else:
            return file_name, f"Failed (Status Code: {response.status_code})"
    except requests.RequestException as e:
        return file_name, f"Failed (Error: {e})"


def download_files_in_parallel(urls, output_dir, max_workers=4):
    """Download multiple files in parallel with progress."""
    os.makedirs(output_dir, exist_ok=True)
    results = []

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        with tqdm(total=len(urls), desc="Downloading files", unit="file") as pbar:
            future_to_url = {executor.submit(download_file, url, output_dir): url for url in urls}
            for future in as_completed(future_to_url):
                url = future_to_url[future]
                try:
                    result = future.result()
                    results.append(result)
                except Exception as e:
                    results.append((url.split("file=")[-1].split("%2F")[-1], f"Failed (Error: {e})"))
                pbar.update(1)

    return results


if __name__ == "__main__":
    # Ask the user to select the satellite
    selected_satellite = get_satellite_choice()

    # Ask for date range
    start_date, end_date = get_date_range()

    # Define output directory
    output_dir = f"swarm_data/{selected_satellite}"

    # Generate file URLs
    urls = generate_urls(selected_satellite, start_date, end_date)
    print(f"Generated {len(urls)} URLs for download for {selected_satellite}.")

    # Download files in parallel
    print(f"Starting parallel download for {selected_satellite} data...")
    results = download_files_in_parallel(urls, output_dir, max_workers=8)

    # Print download results
    print("\nDownload Results:")
    for file_name, status in results:
        print(f"{file_name}: {status}")
