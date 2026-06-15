from PIL import Image
import os

def compress(

        input_file,

        output_file,

        quality=40

):

    img=Image.open(input_file)

    img.save(

        output_file,

        format='JPEG',

        quality=quality,

        optimize=True

    )

    return os.path.getsize(output_file)
