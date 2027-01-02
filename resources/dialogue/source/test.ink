# title: Wizard
Hello grand adventurer! I am an unfinished wizard, who was placed on this cruel world for testing dialogue.
-> intro

=== intro ===
Please speak to me, it is my only purpose.

 + [Hello creature abandoned by fate.] -> hub

=== hub ===
Please speak to me, it is my only purpose.

 + [Please introduce yourself again.] -> intro
 + [I wish to continue your agony.] -> repeating
 * [I can never ask you this question again.] -> never
 * [Goodbye.] -> END

=== repeating ===
Oh no!
 + [haha] -> hub

=== never ===
Okay!
 + [Okay.] -> hub
