# GIF to Video Converter

A simple, beginner-friendly desktop application built with Python and Tkinter that effortlessly converts GIF animations into MP4 video files.

![GIF to MP4 Converter](https://img.shields.io/badge/Python-3.6%2B-blue.svg)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-green.svg)
![MoviePy](https://img.shields.io/badge/Library-MoviePy-orange.svg)

## ✨ Features

- **Clean and Intuitive GUI**: A straightforward Tkinter interface that makes it easy for anyone to use.
- **Background Processing**: Video conversions are handled on a background thread, ensuring the UI remains completely responsive and doesn't freeze during heavy processing.
- **Smart Path Auto-fill**: Automatically suggests the output path based on the selected source GIF.
- **Input Validation**: Provides helpful warnings and error messages via friendly message boxes to guide the user.

## 🛠️ Technologies Used

- **Python**: Core programming language.
- **Tkinter**: Built-in GUI library for Python used to create the application window.
- **MoviePy**: A powerful Python module for video editing, which handles the actual conversion from GIF to MP4 (using `imageio` and `ffmpeg` under the hood).
- **Threading**: Used to separate the UI thread from the processing thread to prevent the app from freezing.

## 📋 Prerequisites

Before you begin, ensure you have met the following requirements:
- **Python 3.6** or higher installed on your system.
- Basic understanding of running Python scripts from the command line.

## 🚀 Setup and Installation

1. Clone the repository or download the source code:
   ```bash
   git clone https://github.com/Soutikkk/ZIP_to_Video.git
   cd ZIP_to_Video
   ```

2. Install the required Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the application:
   ```bash
   python gif_converter.py
   ```

## 💻 Usage Guide

1. Launch the application by running the script.
2. Click **Browse...** next to "Source GIF" to select the `.gif` file you wish to convert.
3. The destination file path will automatically be populated. If you want to change it, click **Browse...** next to "Save As (MP4)".
4. Click the **Convert to MP4** button to start the process.
5. A status message will appear at the bottom indicating progress, followed by a success pop-up once the video is ready!

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).
