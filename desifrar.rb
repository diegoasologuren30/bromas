# Configuración
target_word = "POTOLIN"
available_chars = ('A'..'Z').to_a + ('0'..'9').to_a


def colorize(text, color_code)
  "\e[#{color_code}m#{text}\e[0m"
end

current_match = ""
target_word.each_char do |char|
  attempts = 0
  loop do
    test_char = available_chars.sample
    print "\r#{colorize(current_match + test_char, 32)}" # Green
    sleep 0.05 # Slower for visual effect
    if test_char == char 
    current_match += test_char
    break
    end
   end
  end
  
  puts "\n\n" + colorize("--- MATCH FOUND ---", 31)
