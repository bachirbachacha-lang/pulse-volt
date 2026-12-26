import sys
from PIL import Image
n=sys.argv[2].split(','); a=[Image.open(f'shots/{x}.png').convert('RGB') for x in n]; c=int(sys.argv[3]) if len(sys.argv)>3 else 2; w,h=a[0].size; im=Image.new('RGB',(w*c,h*((len(a)+c-1)//c)))
for i,x in enumerate(a): im.paste(x,(w*(i%c),h*(i//c)))
im.save(sys.argv[1])
