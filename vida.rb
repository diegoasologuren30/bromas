class Creature
attr_accessor :name, :health

def initialize(name, health)
  @name = name
  @health = health
end

def attack(other_creature)
  damage = rand(5..15)
  puts "#{name} attacks #{other_creature.name} for #{damage}  damage!"
  other_creature.health -= damage
  if other_creature.health <= 0
    puts "#{other_creature.name} has been defeated!"
  else
    puts "#{other_creature.name} now has #{other_creature.health} health!"
    end
  end
end

goblin = Creature.new("Goblin", 50)
hero = Creature.new("Hero", 100)

while goblin.health > 0 && hero.health > 0
  hero.attack(goblin)
  break if goblin.health <= 0
  goblin.attack(hero)
  break if hero.health <= 0
  puts "\n -- Next Round ---"
  sleep 1
end

puts "\nBattle over."


