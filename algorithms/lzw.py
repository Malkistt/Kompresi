import os

def compress(input_file,output_file):

    with open(input_file,'rb') as f:

        data=f.read()

    dictionary={bytes([i]):i for i in range(256)}

    string=b''

    code=256

    result=[]

    for symbol in data:

        symbol=bytes([symbol])

        temp=string+symbol

        if temp in dictionary:

            string=temp

        else:

            result.append(

                dictionary[string]

            )

            dictionary[temp]=code

            code+=1

            string=symbol


    if string:

        result.append(

            dictionary[string]

        )


    with open(output_file,'w') as f:

        for r in result:

            f.write(str(r)+" ")


    return os.path.getsize(output_file)