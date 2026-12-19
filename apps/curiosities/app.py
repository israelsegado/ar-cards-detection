import numpy as np
import cv2 as cv
#import cvzone
from time import perf_counter
from apps.shared.detection.camera import Camera

colores = {
    "azul": {       
        "rangos": [ ([110, 50, 50], [130, 255, 255]) ],
        "color": (255, 0, 0),
        "src_img": "../imagen_azul.jpeg"
    },
    "rojo": {
        "rangos": [ ([0, 100, 100], [10, 255, 255]),
                    ([170, 100, 100], [179, 255, 255]) ],
        "color": (0, 0, 255),
        "src_img": "../imagen_roja.png"
    },
}

def build_mask(imageHSV, color):
    mask = np.zeros(shape=imageHSV.shape[:2], dtype="uint8")

    for rango in color["rangos"]:
        low_range = np.array(rango[0])
        hi_range = np.array(rango[1])

        parcial = cv.inRange(src=imageHSV, lowerb=low_range, upperb=hi_range)

        #tanto la forma como el tipo tiene que ser igual, (480, 640) dtype=uint8
        # print(mask.shape, mask.dtype)
        # print(parcial.shape, parcial.dtype)

        mask = cv.bitwise_or(parcial, mask)
    return mask

def detection(mask, min_area = 20000):
    contour, _ = cv.findContours(image=mask, mode=cv.RETR_EXTERNAL, method=cv.CHAIN_APPROX_SIMPLE)
    if not contour:
        return None

    cnt = max(contour, key=cv.contourArea)
    area = cv.contourArea(cnt)

    if area < min_area:
        return None

    perimeter = cv.arcLength(cnt, closed=True)
    epsilon= 0.01 * perimeter
    approx = cv.approxPolyDP(cnt, epsilon, True)

    rect = cv.minAreaRect(approx)
    box = cv.boxPoints(rect)
    box = np.int32(box)
        
    return {
        "area": area,
        "perimetro": perimeter,
        "vertices": len(approx),
        "caja": box,
        "contorno": cnt,
    }



def read_image(img_src):
    reading = cv.imread(img_src)

    if reading is None:
        raise SystemExit("No se pudo leer la imagen: revisa la ruta")

    ancho_frame = Camera.width()

    alto_orig, ancho_orig = reading.shape[:2]      # shape: primero alto, luego ancho

    ancho_nuevo = ancho_frame // 4                # el ancho que quieres para la foto
    escala = ancho_nuevo / ancho_orig             # regla de tres
    alto_nuevo = int(alto_orig * escala)          # el alto se deduce de la propia foto

    image_resize = cv.resize(reading, (ancho_nuevo, alto_nuevo), interpolation=cv.INTER_AREA)

    return image_resize



def main():
    inicios = {}
    activo = None
    confirm_secs = no_shapes_secs = 1
    ultima_vez_activo = 0
    with Camera() as camera:
        while True:
            frame = camera.read()
            if frame is None:
                break
            imgHSV = cv.cvtColor(frame, cv.COLOR_BGR2HSV)

            detecciones = {} 
            for nombre, color in colores.items():
                mask = build_mask(imgHSV, color)
                d = detection(mask)
                if d is not None:
                    detecciones[nombre] = d
                    cv.drawContours(image=frame, contours=[d["caja"]], contourIdx=-1, thickness=3, color=colores[nombre]["color"])

            confirmados = {}
            detected = perf_counter()
            for nombre, dicc in detecciones.items():
                if nombre not in inicios:
                    inicios[nombre] = detected

                transcurrido = detected - inicios[nombre]
                #print(len(detecciones))

                if transcurrido > confirm_secs:
                    confirmados[nombre] = dicc["area"]

            if confirmados:
                activo = max(confirmados, key=confirmados.get)

                print(activo)

            for nombre in list(inicios):
                if nombre not in detecciones:
                    del inicios[nombre]

            if activo is not None:
                if activo in detecciones:
                    ultima_vez_activo = detected

                    img_ej_res = read_image(colores[activo]["src_img"])

                elif detected - ultima_vez_activo > no_shapes_secs:
                    activo = None

                alto_f, ancho_f = img_ej_res.shape[:2]
                margen = 20
                y1, x1 = margen, margen
                y2, x2 = y1 + alto_f, x1 + ancho_f
                frame[y1:y2, x1:x2] = img_ej_res

            #print(inicios)


            cv.imshow("imagen", frame)

            if cv.waitKey(1) & 0xFF == ord('q'):
                break

        camera.release()
        cv.destroyAllWindows()