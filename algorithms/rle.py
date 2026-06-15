import os

def compress(input_file, output_file):

    with open(input_file,'rb') as f:

        data=f.read()

    result=bytearray()

    count=1

    prev=data[0]

    for b in data[1:]:

        if b==prev and count<255:

            count+=1

        else:

            result.append(count)

            result.append(prev)

            prev=b

            count=1

    result.append(count)

    result.append(prev)

    with open(output_file,'wb') as f:

        f.write(result)

    return os.path.getsize(output_file)