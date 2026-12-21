# A-1 Sadhya Snapshot walkthrough

**Spoiler warning.** This guide contains the answers for the fictional offline challenge. [Download the published player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/a1-v1.0.0/A-1-sadhya-snapshot.zip).

Organizer and teaching copy. Contains the answer.

## Before you begin

Use the [player ZIP](https://github.com/JijoShibu/operation-vilakku/releases/download/a1-v1.0.0/A-1-sadhya-snapshot.zip). Use a browser and a local image metadata reader. ExifTool is one offline option for reading the GPS fields.

**Access for every step:** Open the supplied files on your device. No username, password, or token is required. Use any search text and record references shown in the steps.

## Solve the challenge

1. Extract the ZIP. Open `START-HERE.html`. A witness says the photo may place the subject near East Fort. Find `sadya.jpg` in the extracted folder.
2. Read the original image's GPS fields. Metadata is information saved inside the image file. Choose `sadya.jpg` in your local metadata viewer. With ExifTool, open a terminal in the extracted folder and run the command below.
3. Write down latitude **8.5074 N** and longitude **76.9730 E**. Latitude is the north–south position. Longitude is the east–west position. Keep all four decimal places.
4. Open `east-fort-directory.html`. Compare both numbers to each listing. The only listing that matches both is **Ariya Nivaas Sadhya**. A match on only one number can point to a different eatery.
5. Put the eatery name in lowercase, replace spaces with underscores, and place the result inside `flag{}`.

With ExifTool, run this from the extracted folder.

```powershell
exiftool -n -GPSLatitude -GPSLongitude -ImageDescription -UserComment sadya.jpg
```

## Flag

`flag{ariya_nivaas_sadhya}`

Use the local organizer run sheet for blind playtests and the local organizer answer key for scoring and evidence notes.
