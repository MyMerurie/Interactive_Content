from PIL import Image,ImageFilter
import sys,os
D='C:/Users/user/Desktop/Hatch Labs/Scrom Package/square_numbers/p06/accelerate/lesson/assets/img/'
for a,b,w in (('tilel','tile_line',160),('plaque','plaque',620),('plaqueg','plaque_gold',620),('board','board',700)):
    im=Image.open('out/%s.png'%a).convert('RGBA');im=im.crop(im.getbbox());im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS);im.save(D+b+'.webp',quality=86,method=6);print(b,im.size,os.path.getsize(D+b+'.webp'))
im=Image.open('out/alcove.png').convert('RGB').filter(ImageFilter.MedianFilter(3)).filter(ImageFilter.GaussianBlur(1.1))
im.save(D+'alcove.webp',quality=84,method=6);print('alcove',os.path.getsize(D+'alcove.webp'))
