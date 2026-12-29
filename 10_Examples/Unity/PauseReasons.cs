using System.Collections.Generic;
// Независимый класс. Сервис сцены применяет IsPaused к вводу, микшеру и симуляции.
public sealed class PauseReasons {
    private readonly HashSet<string> reasons = new HashSet<string>();
    public bool IsPaused => reasons.Count != 0;
    public void Set(string cause, bool active) {
        if (active) reasons.Add(cause);
        else reasons.Remove(cause);
    }
}
