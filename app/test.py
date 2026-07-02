# from app.openai.vector_store import get_or_create_vector_store

# vector_store_id = get_or_create_vector_store()

# print(vector_store_id)



# from pathlib import Path

# from app.openai.uploader import upload_file
# from app.openai.vector_store import get_or_create_vector_store

# vector_store_id = get_or_create_vector_store()

# upload_file(
#     vector_store_id,
#     Path("data/markdown/360016174554-Amazon-Firestick.md")
# )



# from app.geminiai.client import client

# response = client.models.generate_content(
#     model="gemini-2.5-flash",
#     contents="Say hello! can you calculate 5 + 5?",
# )

# print(response.text)

# from app.openai.client import client


# def delete_all_files():
#     """
#     Delete all files from OpenAI Storage.
#     """

#     files = client.files.list()

#     print(f"Found {len(files.data)} files")

#     for file in files.data:
#         print(f"Deleting {file.id} ({file.filename})")
#         client.files.delete(file.id)

#     print("Done.")
# delete_all_files()
