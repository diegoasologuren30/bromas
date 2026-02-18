require 'faker'

puts "iniciando protocolo de intrusion.."
5.times do

 puts ">> "#{Faker::Hacker.say_something_smart}"
 sleep 0.8
end
puts "CONEXION ESTABLECIDA CON: {Faker::Internet.ip_v4_address}"
