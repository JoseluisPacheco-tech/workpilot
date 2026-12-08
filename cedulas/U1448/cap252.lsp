;;; cap252.lsp - Ajusta la capacidad instalada a 252 ninos (U-1448)
;;; Uso en AutoCAD:  APPLOAD -> cap252.lsp
;;;   Abrir XREF-A-00.dwg  -> comando CAPA00  (etiquetas de salas y SUM)
;;;   Abrir A-01.dwg       -> comando CAPA01  (tabla CAPACIDAD INSTALADA PROPUESTA)
;;; Solo cambia el numero; conserva estilo, fuente y la palabra NINOS.

(vl-load-com)

(defun cap:near (p x y tol)
  (and (< (abs (- (car p) x)) tol) (< (abs (- (cadr p) y)) tol)))

;; x y valor-actual valor-nuevo sala
(setq cap:a00
  '((27.50  4.02 "19" "24"  "LACTANTES A")
    (44.53  4.09 "24" "24"  "LACTANTES B")
    (53.80  7.16 "27" "30"  "LACTANTES C")
    (17.54  9.89 "30" "30"  "MATERNAL A")
    (20.66 17.76 "30" "36"  "MATERNAL B1")
    (36.48 17.76 "30" "36"  "MATERNAL B2")
    (47.15 17.79 "30" "36"  "MATERNAL C1")
    (42.40 11.04 "26" "36"  "MATERNAL C2")
    (36.38  3.31 "43" "48"  "SUM LACTANTES A Y B")
    (48.90  9.91 "27" "30"  "SUM LACTANTES C")
    (29.86 10.25 "84" "102" "SUM MATERNALES 2 TIEMPOS")))

(defun c:CAPA00 (/ ss i e ed p o txt hit n)
  (setq n 0)
  (if (setq ss (ssget "X" '((0 . "TEXT,MTEXT") (8 . "TXT - Capacidad"))))
    (progn
      (setq i 0)
      (repeat (sslength ss)
        (setq e (ssname ss i) ed (entget e) p (cdr (assoc 10 ed))
              o (vlax-ename->vla-object e) txt (vla-get-TextString o))
        (foreach r cap:a00
          (if (and (cap:near p (nth 0 r) (nth 1 r) 0.6)
                   (wcmatch txt (strcat "*" (nth 2 r) "*")))
            (progn
              (vla-put-TextString o (vl-string-subst (nth 3 r) (nth 2 r) txt))
              (setq n (1+ n))
              (princ (strcat "\n  " (nth 4 r) ": " (nth 2 r) " -> " (nth 3 r))))))
        (setq i (1+ i)))))
  (princ (strcat "\nCAPA00: " (itoa n) " de 11 etiquetas revisadas. Verifique y guarde."))
  (princ))

;; Orden de la tabla del A-01 (filas 1 a 8) y total en fila 9
(setq cap:a01 '("30" "36" "36" "36" "36" "24" "24" "30"))

(defun c:CAPA01 (/ ss i o r txt done)
  (if (setq ss (ssget "X" '((0 . "ACAD_TABLE"))))
    (progn
      (setq i 0)
      (repeat (sslength ss)
        (setq o (vlax-ename->vla-object (ssname ss i)))
        (if (wcmatch (strcase (vla-GetText o 0 0)) "*PROPUESTA*")
          (progn
            (setq r 1)
            (foreach v cap:a01
              (setq txt (vla-GetText o r 1))
              (vla-SetText o r 1
                (vl-string-subst v (substr (vl-string-left-trim " " txt) 1 2) txt))
              (setq r (1+ r)))
            (setq txt (vla-GetText o 9 1))
            (vla-SetText o 9 1 (vl-string-subst "252" "216" txt))
            (setq done T)))
        (setq i (1+ i)))))
  (princ (if done "\nCAPA01: tabla PROPUESTA actualizada a 252 ninos."
                  "\nCAPA01: no se encontro la tabla PROPUESTA."))
  (princ))

(princ "\ncap252 cargado: CAPA00 (planta A-00) y CAPA01 (tabla A-01).")
(princ)
