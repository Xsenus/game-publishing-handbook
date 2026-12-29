// Чистая функция UI. Финальный результат сверяет сервер.
enum class Order { IDLE, STARTED, PENDING, GRANTED, CANCELLED }
fun allowPurchase(inCatalog: Boolean, approved: Boolean, state: Order): Boolean =
    inCatalog && approved && (state == Order.IDLE || state == Order.CANCELLED)
