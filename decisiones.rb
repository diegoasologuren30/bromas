puts "¿que decision quieres tomar?"
decision = gets.chomp

puts "Consultando al universo.."
sleep 2

puts "Respuesta definitiva:"
puts ["si","No","Tal vez", "Definitivamente no", "pregunta mañana"].sample
