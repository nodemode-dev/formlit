package ai.nodemode.formlit

import android.app.Application

class FormlitApp : Application() {
    val engine: Engine by lazy { Engine(this) }
}
