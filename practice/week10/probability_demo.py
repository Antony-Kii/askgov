
# Synthetic urgent service ticket classification

total_tickets = 1000
urgent_tickets = 100
nonurgent_tickets = 900

true_positives = 80
false_positives = 90

# Prior probability
p_urgent = urgent_tickets / total_tickets
p_nonurgent = nonurgent_tickets / total_tickets

# Conditional probabilities
p_flagged_given_urgent = true_positives / urgent_tickets

p_flagged_given_nonurgent = (
    false_positives / nonurgent_tickets
)

# Total probability of flagging a ticket
p_flagged = (
    p_flagged_given_urgent * p_urgent
    + p_flagged_given_nonurgent * p_nonurgent
)

# Bayes' theorem
p_urgent_given_flagged = (
    p_flagged_given_urgent * p_urgent
) / p_flagged

print("=== Probability Analysis ===")

print(f"Prior probability of urgency: {p_urgent:.1%}")

print(
    f"Flagged given urgent: "
    f"{p_flagged_given_urgent:.1%}"
)

print(
    f"Flagged given non-urgent: "
    f"{p_flagged_given_nonurgent:.1%}"
)

print(f"Probability of being flagged: {p_flagged:.1%}")

print(
    f"Actually urgent given flagged: "
    f"{p_urgent_given_flagged:.1%}"
)
