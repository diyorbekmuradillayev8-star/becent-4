import requests
import json

def test_image_upload():
    print("--- Testing Multipart Upload ---")
    url = 'http://127.0.0.1:8000/upload/image-withdescription'
    files = {
        'image': ('test_image.png', b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01\x08\x06\x00\x00\x00\x1f\x15\xc4\x89\x00\x00\x00\x0aIDATx\x9cc\x00\x01\x00\x00\x05\x00\x01\x0d\n-\xb4\x00\x00\x00\x00IEND\xaeB`\x82', 'image/png')
    }
    data = {
        'description': 'Test Description'
    }

    try:
        response = requests.post(url, data=data, files=files)
        if response.status_code == 201:
            print("SUCCESS: Image uploaded successfully.")
            data = response.json()
            print(f"Response: {data}")
            return "http://127.0.0.1:8000" + data['image']
        else:
            print(f"FAILURE: Upload failed. Status: {response.status_code}")
            print(f"Response: {response.text}")
            return None
    except Exception as e:
        print(f"ERROR: {e}")
        return None

def test_json_upload(image_url):
    if not image_url:
        print("\n--- Skipping JSON Upload (no image URL) ---")
        return

    print("\n--- Testing JSON Upload with URL ---")
    print(f"Using Image URL: {image_url}")
    url = 'http://127.0.0.1:8000/upload/image-withdescription'
    headers = {'Content-Type': 'application/json'}
    data = {
        "description": "JSON Description",
        "image": image_url
    }

    try:
        response = requests.post(url, headers=headers, json=data)
        if response.status_code == 201:
            print("SUCCESS: JSON Image uploaded successfully.")
            print(f"Response: {response.json()}")
        else:
            print(f"FAILURE: Upload failed. Status: {response.status_code}")
            print(f"Response: {response.text}")
    except Exception as e:
        print(f"ERROR: {e}")

if __name__ == '__main__':
    uploaded_url = test_image_upload()
    test_json_upload(uploaded_url)
