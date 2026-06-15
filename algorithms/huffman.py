from collections import Counter
import heapq
import os

class Node:

    def __init__(self,freq,symbol,left=None,right=None):

        self.freq=freq

        self.symbol=symbol

        self.left=left

        self.right=right


    def __lt__(self,other):

        return self.freq<other.freq



def build_codes(node,current="",codes={}):

    if node is None:

        return

    if node.symbol is not None:

        codes[node.symbol]=current

        return

    build_codes(node.left,current+"0",codes)

    build_codes(node.right,current+"1",codes)



def compress(input_file,output_file):

    with open(input_file,'rb') as f:

        data=f.read()

    freq=Counter(data)

    heap=[]

    for symbol,f in freq.items():

        heapq.heappush(

            heap,

            Node(f,symbol)

        )


    while len(heap)>1:

        left=heapq.heappop(heap)

        right=heapq.heappop(heap)

        merged=Node(

            left.freq+right.freq,

            None,

            left,

            right

        )

        heapq.heappush(

            heap,

            merged

        )


    root=heap[0]

    codes={}

    build_codes(root,"",codes)


    encoded=""

    for b in data:

        encoded+=codes[b]


    with open(output_file,'w') as f:

        f.write(encoded)


    return os.path.getsize(output_file)