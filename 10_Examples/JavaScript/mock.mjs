import assert from 'node:assert/strict'
class MockPlatformAdapter {
  pauses = new Set()
  granted = new Set()
  goods = new Set()
  balance = 0
  owner = 'guest'
  pause(reason, value) { value ? this.pauses.add(reason) : this.pauses.delete(reason) }
  get playing(){ return this.pauses.size === 0 }
  login(next, approved){ if(approved) this.owner=next; return this.owner }
  show(id, events) {
    this.pause('ad',true)
    try {
      for(const event of events) {
        if(event==='error') throw new Error('mock')
        if(event==='reward' && !this.granted.has(id)){ this.granted.add(id); this.balance++ }
      }
    } finally { this.pause('ad',false) }
  }
  deliver(transaction,status){
    if(status!=='verified'||this.goods.has(transaction)) return false
    this.goods.add(transaction);return true
  }
}
const x=new MockPlatformAdapter()
assert.equal(x.login('player',false),'guest')
assert.equal(x.login('player',true),'player')
x.pause('background',true);x.show('1',['reward','reward','close'])
assert.equal(x.balance,1);assert.equal(x.playing,false)
x.pause('background',false);assert.equal(x.playing,true)
assert.throws(()=>x.show('2',['error']));assert.equal(x.playing,true)
x.show('1',['reward']);x.show('3',['close']);assert.equal(x.balance,1)
assert.equal(x.deliver('a','pending'),false)
assert.equal(x.deliver('a','verified'),true)
assert.equal(x.deliver('a','verified'),false)
console.log('PASS')
