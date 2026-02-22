def calculate_score(slots_used, item_counts, set_sizes):
    # Appeal values
    appeal_values = {
        "Basic": 2,
        "Elusive": 5,
        "Historic": 13,
        "Infamy": 24,
        "Relic": 38
    }
    
    # Set Bonuses
    bonuses = {2: 2, 3: 4, 4: 7, 5: 11}
    
    # 1. Base Appeal from items
    total_appeal = sum(item_counts[grade] * appeal_values[grade] for grade in item_counts)
    
    # 2. Set Bonuses
    total_bonus = sum(bonuses.get(size, 0) for size in set_sizes)
    
    return total_appeal + total_bonus

# Scenarios for 12 Slots
scenarios = [
    {
        "name": "Quantity (4 sets of 3, All Basic)",
        "items": {"Basic": 12, "Elusive": 0, "Historic": 0, "Infamy": 0, "Relic": 0},
        "sets": [3, 3, 3, 3]
    },
    {
        "name": "Quality Mix (3 sets of 4, All Elusive)",
        "items": {"Basic": 0, "Elusive": 12, "Historic": 0, "Infamy": 0, "Relic": 0},
        "sets": [4, 4, 4]
    },
    {
        "name": "Efficiency (2 sets of 5 + 1 set of 2, All Elusive)",
        "items": {"Basic": 0, "Elusive": 12, "Historic": 0, "Infamy": 0, "Relic": 0},
        "sets": [5, 5, 2]
    },
    {
        "name": "The 'Museum' (2 sets of 5 + 1 set of 2, All Historic)",
        "items": {"Basic": 0, "Elusive": 0, "Historic": 12, "Infamy": 0, "Relic": 0},
        "sets": [5, 5, 2]
    },
    {
        "name": "High-Tier Hybrid (1 set of 5 [Elusive], 1 set of 4 [Historic], 3 Relics [No set])",
        "items": {"Basic": 0, "Elusive": 5, "Historic": 4, "Infamy": 0, "Relic": 3},
        "sets": [5, 4]
    }
]

print(f"{'Scenario':<45} | Total Score")
print("-" * 60)
for s in scenarios:
    score = calculate_score(12, s["items"], s["sets"])
    print(f"{s['name']:<45} | {score}")
