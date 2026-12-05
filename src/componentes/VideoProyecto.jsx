import { useIdioma } from '../i18n/index.js'
import { TextoIdioma } from './MarcaSoloEspanol.jsx'

// Video de ejemplo del proyecto en el idioma de la página. preload="none": no baja nada hasta que se reproduce.
export default function VideoProyecto({ video, nombre }) {
  const { idioma, t } = useIdioma()
  const actual = video[idioma] || video.es
  return (
    <figure className="video-proyecto m-0 flex flex-col items-center gap-2 self-start">
      <video
        key={actual.mp4}
        controls
        playsInline
        preload="none"
        poster={actual.poster}
        width={actual.ancho}
        height={actual.alto}
        aria-label={t('proyecto.video_aria', { nombre })}
        className="marco block h-auto max-h-[80vh] w-full max-w-[360px] bg-black"
      >
        <source src={actual.mp4} type="video/mp4" />
      </video>
      <TextoIdioma valor={video.descripcion} como="figcaption" className="max-w-[360px] text-center text-sm text-tinta-suave" />
    </figure>
  )
}
