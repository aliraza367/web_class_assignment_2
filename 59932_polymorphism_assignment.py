class File:

    def __init__(self, filename):
        self.filename = filename
    
    def play(self):
        print(f"Opening file: {self.filename}")

# Audio File Class
class AudioFile(File):

    def __init__(self, filename):
        super().__init__(filename)
    
    def play(self):
        print(f"  Playing audio: {self.filename}")
        print("   ♪ ♫ Music is playing... ♪ ♫")


# Video File Class
class VideoFile(File):

    def __init__(self, filename):
        super().__init__(filename)
    
    def play(self):
    
        print(f" Playing video: {self.filename}")
        print("  Video is streaming...")

# Text File Class
class TextFile(File):

    def __init__(self, filename):
        super().__init__(filename)
    
    def play(self):

        print(f"  Reading text file: {self.filename}")
        print("   Displaying content...")


# Image File Class
class ImageFile(File):

    def __init__(self, filename):
        super().__init__(filename)
    
    def play(self):

        print(f"  Displaying image: {self.filename}")
        print("   Image viewer opened...")



def play_file(file_obj):

    file_obj.play()

if __name__ == "__main__":
    
    print("=" * 50)
    print("   POLYMORPHISM DEMONSTRATION")
    print("=" * 50)
    print()
    
    # Creating objects of different file types
    audio = AudioFile("song.mp3")
    video = VideoFile("movie.mp4")
    text = TextFile("document.txt")
    image = ImageFile("photo.jpg")
    
    # Store all files in a single list
    all_files = [audio, video, text, image]
    
    # Using ONE SINGLE COMMAND to play different file types
    print("Playing all files using single play_file() function:\n")
    print("-" * 50)
    
    for file in all_files:
        play_file(file)  
        print("-" * 50)
    
    print()
    print("   Polymorphism successfully demonstrated!")
    print("   Same play() method behaves differently for each file type.")
