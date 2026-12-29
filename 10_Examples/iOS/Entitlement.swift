// Модель представления, входные данные приходят после проверки у провайдера.
import Foundation
struct Entitlement {
    let expires: Date?
    let revoked: Bool
    func active(at date: Date) -> Bool {
        if revoked { return false }
        return expires.map { $0 > date } ?? true
    }
}
