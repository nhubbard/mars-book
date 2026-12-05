package edu.missouristate.mars.book

import java.awt.Rectangle
import java.awt.Robot
import java.awt.image.BufferedImage

/** Keep Swing's logical geometry and the native screenshot in their respective pixel spaces. */
internal data class BookScreenCapture(
    val logicalImage: BufferedImage,
    val image: BufferedImage,
    val scale: Int,
)

internal fun captureBookScreen(viewport: Rectangle): BookScreenCapture {
  val variants =
      Robot()
          .createMultiResolutionScreenCapture(viewport)
          .resolutionVariants
          .filterIsInstance<BufferedImage>()
  return selectBookScreenCapture(viewport, variants)
}

internal fun selectBookScreenCapture(
    viewport: Rectangle,
    variants: List<BufferedImage>,
): BookScreenCapture {
  require(variants.isNotEmpty()) { "No screenshot variants were returned" }
  val logicalImage = variants.minBy { it.width * it.height }
  val image = variants.maxBy { it.width * it.height }
  require(logicalImage.width == viewport.width && logicalImage.height == viewport.height) {
    "Screenshot lacks a logical-size variant for screen-state checks"
  }
  require(image.width % viewport.width == 0 && image.height % viewport.height == 0) {
    "Screenshot is not an integer multiple of the logical viewport"
  }
  val horizontal = image.width / viewport.width
  val vertical = image.height / viewport.height
  require(horizontal == vertical && horizontal >= 1) {
    "Screenshot has inconsistent HiDPI scaling"
  }
  return BookScreenCapture(logicalImage, image, horizontal)
}

internal fun scaleBookBox(box: Map<String, Int>, scale: Int): Map<String, Int> {
  require(scale >= 1)
  return box.mapValues { (_, value) -> value * scale }
}

internal fun scaleBookRectangle(rectangle: Rectangle, scale: Int): Rectangle {
  require(scale >= 1)
  return Rectangle(
      rectangle.x * scale,
      rectangle.y * scale,
      rectangle.width * scale,
      rectangle.height * scale,
  )
}
