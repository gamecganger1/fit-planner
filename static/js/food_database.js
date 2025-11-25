// Common foods database with nutritional values per 100g unless specified
const foodDatabase = {
    // Indian Foods
    "roti": { calories: 120, protein: 3, fat: 3.1, carbs: 21, serving: "1 piece", servingGrams: 30, commonServings: ["1 piece (30g)", "2 pieces (60g)", "3 pieces (90g)"] },
    "dal": { calories: 120, protein: 7, fat: 1.5, carbs: 20, serving: "1 cup", servingGrams: 100, commonServings: ["1/2 cup (50g)", "1 cup (100g)", "1.5 cups (150g)"] },
    "rice": { calories: 130, protein: 2.7, fat: 0.3, carbs: 28, serving: "1 cup cooked", servingGrams: 100, commonServings: ["1/2 cup (50g)", "1 cup (100g)", "1.5 cups (150g)"] },
    "chicken curry": { calories: 190, protein: 19, fat: 12, carbs: 4, serving: "1 cup", servingGrams: 100, commonServings: ["1/2 cup (50g)", "1 cup (100g)", "1.5 cups (150g)"] },
    "paneer": { calories: 265, protein: 18.3, fat: 20.8, carbs: 1.2, serving: "1 cup", servingGrams: 100, commonServings: ["50g", "100g", "150g"] },
    "curd": { calories: 98, protein: 11, fat: 4, carbs: 3.4, serving: "1 cup", servingGrams: 100, commonServings: ["1/2 cup (50g)", "1 cup (100g)", "2 cups (200g)"] },
    
    // Breakfast Items
    "oatmeal": { calories: 68, protein: 2.4, fat: 1.4, carbs: 12, serving: "1 cup cooked", servingGrams: 100, commonServings: ["1/2 cup (50g)", "1 cup (100g)", "1.5 cups (150g)"] },
    "bread slice": { calories: 66, protein: 2.25, fat: 0.8, carbs: 12.25, serving: "1 slice", servingGrams: 25, commonServings: ["1 slice (25g)", "2 slices (50g)", "4 slices (100g)"] },
    "egg": { calories: 155, protein: 13, fat: 11, carbs: 1.1, serving: "1 large egg", servingGrams: 50, commonServings: ["1 egg (50g)", "2 eggs (100g)", "3 eggs (150g)"] },
    "milk": { calories: 42, protein: 3.4, fat: 1, carbs: 5, serving: "1 cup", servingGrams: 240, commonServings: ["1 cup (240ml)", "1/2 cup (120ml)", "2 cups (480ml)"] },
    "butter": { calories: 717, protein: 0.9, fat: 81, carbs: 0.1, serving: "1 tbsp", servingGrams: 14, commonServings: ["1 tsp (5g)", "1 tbsp (14g)", "2 tbsp (28g)"] },
    "jam": { calories: 278, protein: 0.5, fat: 0.2, carbs: 69, serving: "1 tbsp", servingGrams: 20, commonServings: ["1 tsp (7g)", "1 tbsp (20g)", "2 tbsp (40g)"] },
    
    // Indian Breakfast
    "idli": { calories: 146, protein: 4.5, fat: 0.6, carbs: 30, serving: "2 pieces", servingGrams: 100, commonServings: ["2 pieces (100g)", "3 pieces (150g)", "4 pieces (200g)"] },
    "dosa": { calories: 184, protein: 4.5, fat: 6, carbs: 29, serving: "1 piece", servingGrams: 100, commonServings: ["1 dosa (100g)", "2 dosas (200g)"] },
    "upma": { calories: 85, protein: 2.7, fat: 1.4, carbs: 15.8, serving: "1 cup", servingGrams: 100, commonServings: ["1/2 cup (50g)", "1 cup (100g)", "1.5 cups (150g)"] },
    "poha": { calories: 130, protein: 2.5, fat: 1.5, carbs: 27, serving: "1 cup", servingGrams: 100, commonServings: ["1/2 cup (50g)", "1 cup (100g)", "1.5 cups (150g)"] },
    
    // Fruits
    "apple": { calories: 52, protein: 0.3, fat: 0.2, carbs: 14, serving: "1 medium", servingGrams: 100, commonServings: ["1 small (80g)", "1 medium (100g)", "1 large (120g)"] },
    "banana": { calories: 89, protein: 1.1, fat: 0.3, carbs: 23, serving: "1 medium", servingGrams: 100, commonServings: ["1 small (80g)", "1 medium (100g)", "1 large (120g)"] },
    "orange": { calories: 47, protein: 0.9, fat: 0.1, carbs: 12, serving: "1 medium", servingGrams: 100, commonServings: ["1 small (80g)", "1 medium (100g)", "1 large (120g)"] },
    "mango": { calories: 60, protein: 0.8, fat: 0.4, carbs: 15, serving: "1 cup", servingGrams: 100, commonServings: ["1/2 cup (50g)", "1 cup (100g)", "1.5 cups (150g)"] },
    
    // Vegetables
    "carrot": { calories: 41, protein: 0.9, fat: 0.2, carbs: 10, serving: "1 medium", servingGrams: 100, commonServings: ["1 medium (100g)", "1 cup chopped (128g)"] },
    "tomato": { calories: 18, protein: 0.9, fat: 0.2, carbs: 3.9, serving: "1 medium", servingGrams: 100, commonServings: ["1 medium (100g)", "1 cup chopped (180g)"] },
    "potato": { calories: 77, protein: 2, fat: 0.1, carbs: 17, serving: "1 medium", servingGrams: 100, commonServings: ["1 small (70g)", "1 medium (100g)", "1 large (130g)"] },
    "onion": { calories: 40, protein: 1.1, fat: 0.1, carbs: 9.3, serving: "1 medium", servingGrams: 100, commonServings: ["1 medium (100g)", "1 cup chopped (160g)"] },
    
    // Indian Main Course
    "butter chicken": { calories: 247, protein: 23, fat: 15, carbs: 8, serving: "1 cup", servingGrams: 100, commonServings: ["1/2 cup (50g)", "1 cup (100g)", "1.5 cups (150g)"] },
    "palak paneer": { calories: 180, protein: 11, fat: 13, carbs: 6, serving: "1 cup", servingGrams: 100, commonServings: ["1/2 cup (50g)", "1 cup (100g)", "1.5 cups (150g)"] },
    "biryani": { calories: 292, protein: 9, fat: 16, carbs: 31, serving: "1 cup", servingGrams: 100, commonServings: ["1/2 cup (50g)", "1 cup (100g)", "1.5 cups (150g)"] },
    "naan": { calories: 260, protein: 9, fat: 3.3, carbs: 49, serving: "1 piece", servingGrams: 100, commonServings: ["1/2 piece (50g)", "1 piece (100g)", "1.5 pieces (150g)"] },
    
    // Snacks
    "samosa": { calories: 262, protein: 6.7, fat: 17, carbs: 24, serving: "1 piece", servingGrams: 100, commonServings: ["1 piece (60g)", "2 pieces (120g)"] },
    "pakora": { calories: 290, protein: 8, fat: 20, carbs: 24, serving: "100g", servingGrams: 100, commonServings: ["50g", "100g", "150g"] },
    "almonds": { calories: 579, protein: 21, fat: 49, carbs: 22, serving: "1 handful", servingGrams: 30, commonServings: ["10 pieces (10g)", "1 handful (30g)", "50g"] },
    "peanuts": { calories: 567, protein: 26, fat: 49, carbs: 16, serving: "1 handful", servingGrams: 30, commonServings: ["10g", "1 handful (30g)", "50g"] },
    
    // Beverages
    "chai": { calories: 40, protein: 2, fat: 1.6, carbs: 5, serving: "1 cup", servingGrams: 150, commonServings: ["1 cup (150ml)", "1 large cup (200ml)"] },
    "coffee": { calories: 2, protein: 0.3, fat: 0, carbs: 0, serving: "1 cup black", servingGrams: 240, commonServings: ["1 cup (240ml)", "1 large cup (350ml)"] },
    "lassi": { calories: 75, protein: 3, fat: 2.1, carbs: 12, serving: "1 glass", servingGrams: 200, commonServings: ["1 small glass (150ml)", "1 glass (200ml)", "1 large glass (300ml)"] },
    
    // Desserts
    "gulab jamun": { calories: 385, protein: 4.5, fat: 14, carbs: 62, serving: "1 piece", servingGrams: 50, commonServings: ["1 piece (50g)", "2 pieces (100g)"] },
    "rasgulla": { calories: 186, protein: 4, fat: 4, carbs: 34, serving: "1 piece", servingGrams: 50, commonServings: ["1 piece (50g)", "2 pieces (100g)"] },
    "kheer": { calories: 143, protein: 3.5, fat: 4, carbs: 23, serving: "1 cup", servingGrams: 100, commonServings: ["1/2 cup (50g)", "1 cup (100g)", "1.5 cups (150g)"] }
};

// Exercise database with calories burned per minute based on body weight
const exerciseDatabase = {
    // Cardio Exercises
    "walking": { calories: 5, description: "Moderate pace walking (5-6 km/h)" },
    "brisk walking": { calories: 7, description: "Fast-paced walking (6-7 km/h)" },
    "running": { calories: 11.4, description: "Jogging/running at 10 km/h" },
    "sprinting": { calories: 15, description: "High-intensity running (>12 km/h)" },
    "cycling": { calories: 8.5, description: "Moderate pace cycling (15-20 km/h)" },
    "mountain biking": { calories: 12.5, description: "Intense cycling on varied terrain" },
    "swimming": { calories: 8, description: "Moderate pace freestyle swimming" },
    "butterfly stroke": { calories: 13, description: "Intense swimming - butterfly stroke" },
    
    // HIIT & Plyometrics
    "jumping rope": { calories: 12, description: "Basic jump rope at moderate pace" },
    "double unders": { calories: 15, description: "Advanced jump rope - rope passes twice per jump" },
    "burpees": { calories: 13, description: "Full body exercise combining squat, push-up, and jump" },
    "mountain climbers": { calories: 10, description: "Dynamic plank with alternating knee drives" },
    "box jumps": { calories: 11, description: "Explosive jumps onto elevated platform" },
    
    // Strength Training
    "weight training": { calories: 6, description: "General resistance training with weights" },
    "powerlifting": { calories: 8.5, description: "Heavy compound lifts (deadlift, squat, bench)" },
    "bodyweight training": { calories: 5.5, description: "Exercises using body weight as resistance" },
    "pushups": { calories: 7, description: "Upper body pressing movement" },
    "pull ups": { calories: 9, description: "Upper body pulling movement" },
    "squats": { calories: 8, description: "Lower body compound movement" },
    "lunges": { calories: 7.5, description: "Single-leg lower body exercise" },
    
    // Core & Stability
    "planking": { calories: 4.5, description: "Static core hold in push-up position" },
    "russian twists": { calories: 6, description: "Seated rotational core exercise" },
    "leg raises": { calories: 5.5, description: "Lying core exercise targeting lower abs" },
    "crunches": { calories: 4, description: "Basic abdominal exercise" },
    
    // Sports & Recreation
    "basketball": { calories: 9.5, description: "Full-court competitive play" },
    "tennis": { calories: 8.5, description: "Singles tennis match play" },
    "football": { calories: 10, description: "Competitive soccer/football play" },
    "volleyball": { calories: 7.5, description: "Recreational volleyball" },
    
    // Flexibility & Mind-Body
    "yoga": { calories: 3.5, description: "General yoga practice" },
    "power yoga": { calories: 6, description: "Dynamic, strength-focused yoga" },
    "pilates": { calories: 4.5, description: "Core-strengthening exercise method" },
    "stretching": { calories: 2.5, description: "General flexibility work" },
    
    // Martial Arts
    "kickboxing": { calories: 11, description: "High-intensity martial arts training" },
    "karate": { calories: 9, description: "Traditional martial arts practice" },
    "taekwondo": { calories: 10, description: "Dynamic kicking-focused martial art" },
    
    // Dance Fitness
    "zumba": { calories: 8, description: "Dance-based cardio workout" },
    "aerobic dance": { calories: 7.5, description: "Choreographed cardio exercises" },
    "ballet": { calories: 6.5, description: "Classical dance training" }
};