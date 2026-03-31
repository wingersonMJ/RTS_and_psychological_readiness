# Return to sport

**Return to sport participation after sport-related concussion: 
Associations with kinesiophobia or psychological readiness.**  

## Purpose:
(1) To evaluate if fear of movement (kinesiophobia) or self-reported 
psychological readiness to return to sport were associated with the proportion 
of adolescents participating in sports or the hours of organized sport participation 
in the month after symptom resolution from sport-related concussion.  
(2) To explore if participation in organized sports (yes vs no) or the 
hours of sport participation in the month following concussion 
symptom resolution were associated with fear of movement (kinesiophobia) or 
self-reported psychological readiness to return to sport at a 
short-term follow-up two months later.  

## Aims:
Aim 1: Are psychological factors at the time of symptom resolution 
(i.e., starting to return to sports) associated with sport participation 
(yes vs no) or the hours spent in sports in the subsequent month?  

*Clinical question: Do adolescents who sustained sport-related concussion 
struggle with re-integration into sports? Do fear of movement or psychological 
readiness to return to sports impact sport participation or the ammount of time 
people spend in sports after they have recovered from their concussion?*  

Aim 2: Are sport participation (yes vs no) or the hours spent in sports in 
the month after symptom resolution associated with psychological factors 
at a short-term follow-up two months later?  

*Clinical question: If adolescent athletes rush back into sports, as 
evidenced by participating in a lot of hours of sports after concussion, 
do they have less fear of movement or greater psychological readiness 
to return to sports at a later timepoint? If, instead, we were to slowly 
progress someone back into sports if they have low readiness or high fear, 
would that be helpful in promoting better readiness and less fear a month 
later?*  

**Timeline:**  
**Visit 1:** Initially within 21-days post-concussion.  
**Symptom resolution visit:** Within a few days of patient-reported symptom 
resolution.  
**1-month sport participation monitoring:** Over the ~1-month after 
symptom resolution.  
**Short-term follow-up visit:** 2-months (8-weeks) after symptom resolution.  

## Statistical Methods:

Data are presented as mean (standard deviation) for continous variables 
and n (% in group) for categorical variables. We grouped subjects into 
participating vs not participating groups based on whether they reported 
participation in organized sports for any number of hours in the 1-month 
following concussion symptom resolution. We used independent samples 
t-tests or Mann-Whittney U tests to compare continuous demographics, injury 
characteristics, and medical history between groups, depending on if the variable 
was normally or non-normally distributed. We used Chi-squared or Fisher's exact 
tests to compare categorical demographics, injury characteristics, and medical 
history between groups, depending on if subgroup sizes were less than 5 subjects. 
We then used Spearman Rho correlations or Mann-Whittney U tests to assess if the 
number of hours of sport participation was related to demographics, injury 
characteristics, or medical history.  

For a confirmatory analysis, we constructed several multivariable linear regressions. 
The purpose of the regression models was to supplement our univariable analyses 
with additional hypothesis testing after controling for relevant covaraites. We 
evaluated whether sport participation (yes vs no) or hours spent in sports 
were associated with IPRRS or TSK scores at the two-month short-term follow-up 
visit. The outcome for each model was either IPRRS score or TSK score at the 
short-term follow-up. The primary predictor for each model was either sport 
participation (yes vs no) or hours spent in sports (continuous). Time to symptom 
resolution was included as a covariate in each model to adjust for differences 
in the number of days since injury, which varied by participant 
given that our timeline for assessing outcomes was dependent on when participants 
reported resolution of symptoms. We also controled for IPRRS or TSK score at 
symptom resolution, depending on which variable was used as the model outcome.  

Two subjects reported >200 hours of sport participation in the month, which
we deemed biologically implausible and likely a survey error. Past research 
suggests overtraining begins when adolescents' weekly sport hours exceed 
their age (in years); for our oldest participants (18 years old), this 
equates to 72 hours per month (18 hrs/week x 4 weeks). We set 144 hours 
in the month, double the overtraining threshold, as the upper plausibility 
limit and excluded any values above this from analysis.  

Cite: https://www.nata.org/nata-now/articles/youth-sport-specialization-recommendations  

All statistical tests were evaluated at a significance level of p<0.05 and conducted 
in Python.  

## Results:  

We enrolled and followed 91 adolescents after a sport-related concussion 
(mean age: 15.7 +- 1.5 years; 49.5% female; 13.6 +- 5.0 days post-concussion). 
Participants were initially enrolled in the study 13.6 (5.0) days after concussion, 
and completed IPRRS and TSK scales around the time of symptom resolution at 
follow-up research asessments 38.6 (26.7) days later. The short-term 
follow-up assessment occured approximately two months after self-reported 
symptom resolution, 63.7 (11.4) days after the symptom resolution asessment.  

N=71 (78.0%) reported participating in organized sports in the month after 
symptom resolution and n=20 (22.0%) did not. There were no significant 
differences in the timing of assessments between participants who were 
vs were not participating in organized sport. Common sports included: 
soccer (n=18), basketball (n=9), volleyball (n=7), baseball, 
ice hockey, and lacrosse (all n=6), and several other sports with <6 occurances.  

Adolescents participating vs not participating in organized sports in the month 
following symptom resolution from sport-related concussion were not significantly 
different in age, proportion female, or proportion with history of concussion. 
Groups were also not significantly different in time to symptom resolution or 
medical return-to-play clearance time (Table 1).  

**Table 1:** Summary statistics for demographics, injury characteristics, 
and medical history.  
|             |          | Overall     | Not Participating | Participating | p-value |
|-------------|----------|-------------|-------------------|---------------|---------|
| n           |          | 91          | 20                | 71            |         |
| Age (years) |          | 15.7 (1.5)  | 15.9 (1.5)        | 15.6 (1.5)    | 0.427   |
| Height (cm) |          | 63.9 (13.4) | 64.4 (14.5)       | 63.7 (13.2)   | 0.371   |
| Weight (kg) |          | 83.4 (35.7) | 82.8 (29.1)       | 83.6 (37.6)   | 0.535   |
| Biological Sex | Female| 45 (49.5%)  | 7 (35.0%)         | 38 (53.5%)    | 0.226   |
| Race        |          |             |                   |               | -       |
|| American Indian or Alaska Native | 3 (3.3%) | 1 (5.0%)  | 2 (2.8%)      |         |
|             | Asian    | 5 (5.5%)    | 1 (5.0%)          | 4 (5.6%)      |         |
|| Black or African American | 8 (8.8%)| 1 (5.0%)          | 7 (9.9%)      |         |
|             | White    | 81 (89.0%)  | 18 (90.0%)        | 63 (88.7%)    |         |
|| Unknown or Not Reported | 4 (4.4%)  | 1 (5.0%)          | 3 (4.2%)      |         |
| Ethnicity | Hispanic or Latino | 16 (17.6%)| 5 (25.0%)   | 11 (15.5%)    | -       |
| Concussion History |   | 51 (56.0%)  | 9 (45.0%)         | 42 (59.2%)    | 0.383   |
| Musculoskeletal Injury History || 57 (62.6%)| 10 (50.0%) | 47 (66.2%)    | 0.289   |
| Time to initial visit (days) || 13.6 (5.0)  | 14.0 (4.8) | 13.5 (5.1)    | 0.693   |
| Time to symptom resolution (days) || 35.5 (25.2) |40.3 (31.7)|34.2 (23.4)| 0.823   |
| Time to return to play clearance (days)||44.5 (27.6)|42.3 (20.4)|45.1 (29.1)| 0.938|
| PCSI initial visit |   | 36.2 (21.6) | 37.8 (14.5)       | 35.8 (23.3)   | 0.714   |
| PCSI symptom resolution visit || 4.6 (7.5)  | 7.5 (9.2)  | 3.8 (6.8)     | 0.095   |

Compared to adolescent athletes participating in sports, those who reported not 
participating in sports in the month following concussion symptom resolution had 
marginally, but not statistically significantly, higher kinesiophobia at symptom 
resolution (33.9 +- 7.3 vs 31.4 +- 5.9; p=0.12) and at the short-term 
follow-up two months later (34.5 +- 6.4 vs 31.1 +- 6.4; p=0.07). Psychological 
readiness to return to sport was also marginally lower, but not significantly 
different, in those not participating in sports both at symptom resolution 
(48.3 +- 11.6 vs 53.2 +- 7.3; p=0.07) and at the short-term follow-up 
two months later (49.1 +- 13.4 vs 55.7 +- 7.1; p=0.30).  

**Figure 1:** TSK and IPRRS scores at symptom resolution and short-term follow-up 
assessments between adolescents participating vs not participating in organized sport 
in the month following concussion symptom resolution. Median values for each group 
are included as a black bar.  

<img src="./figs/Figure_1.jpg" width=800>
<br>
<br>

Among participants who were involved in organized sports in the month following 
symptom resolution, the average total hours of combined practice and game 
participation for the month was 26.3 (17.6) hours, or approximately six and a half 
hours per week, and ranged from 1.5 to 83 hours in the month.  

There were no significant differences in hours of sport participation based on 
biological sex (female: 25.8 +- 15.9 vs male: 26.9 +- 19.1; p=0.99), concussion 
history (yes: 28.1 +- 17.9 vs no: 23.6 +- 16.6; p=0.29), or musculoskeletal injury 
history (yes: 24.2 +- 16.7 vs no: 30.1 +- 18.3; p=0.18). Hours of sport participation 
was non-significantly associated with age (Rho correlation coefficient: 0.23; p=0.06). 
Time to symptom resolution and return to play clearance were not associated with 
hours of sport participation in the month following symptom resolution 
(respectively: Rho=-0.04, p=0.72; Rho=-0.03, p=0.84), nor were PCSI score initially 
post-injury or at the time of symptom resolution (respectively: Rho=0.05, p=0.68; 
Rho=-0.01, p=0.94).  

In univariable correlations, TSK scores at symptom resolution and follow-up 
were moderately associated with each other, as were IPRRS scores (Table 2), 
such that higher TSK or IPRRS scores at earlier timepoints were associated with 
higher scores on the same scale at later timepoints. IPRRS and TSK at 
either timepoint were inversely associated with each other, such that higher 
TSK scores were associated with lower IPRRS scores.  

IPRRS and TSK scores at symptom resolution were weakly and non-significantly 
associated with the hours of sport participation in the subsequent month. 
The hours of sport participation in the month after symptom 
resolution was weakly, non-significantly associated with IPRRS and TSK scores 
at the follow-up assessment a month later (Table 2).  

**Table 2:** Associations between IPRRS, TSK, and hours of sport participation. 
Data are presented as Spearman Rho correlation coefficient (p-value for association).  
|      | IPRRS (sx resolution) | IPRRS (follow-up) | TSK (sx resolution) | TSK (follow-up) | Hours of Partic. |
| ---- | ------------------ | ----------------- | ---------------- | --------------- | ---------------- |
| **IPRRS (sx resolution)** | 1.0 | 0.49 (<0.001)  | -0.42 (<0.001)   | -0.44 (<0.001)  | 0.09 (0.48)      |
| **IPRRS (follow-up)**  |     | 1.0            | -0.27 (0.02)     | -0.49 (<0.001)  | 0.08 (0.56)      |
| **TSK (sx resolution)**   |     |                | 1.0              | 0.62 (<0.001)   | -0.14 (0.27)     |
| **TSK (follow-up)**    |     |                |                  | 1.0             | -0.09 (0.50)     |
| **Hours of Partic.**   |     |                |                  |                 | 1.0              |

**Multivariate Analysis:**  
After controlling for time to symptom resolution and psychological readiness 
at the symptom resolution assessment, whether or not athletes participated in 
organized sports in the month following symptom resolution was not significantly 
associated with psychological readiness at the two month follow-up (B=4.9, 
95% CI=[-0.27, 10.1], p=0.06). However, the number of hours of sport participation 
was significantly associated (B=-0.12, 95% CI=[-0.23, -0.01], p=0.036).  

In unadjusted analyses, hours spent in sports was not associated with 
psychological readiness. When psychological readiness is held constant 
across participants, spending more time in sports in the month after 
symptom resolution is associated with marginally lower readiness 
scores at follow-up. However, in this same multivariable model, 
higher baseline psychological readiness at symptom resolution appeared 
to be the primary driver of readiness scores at follow-up (B=0.29, 
95% CI=[0.03, 0.55], p=0.033).  

After controling for time to symptom resolution and fear of movement at 
symptom resolution, whether athletes participated in 
organized sports or the hours spent in sports were not significantly 
associated with fear of movement at follow-up (participating: B=-0.82, 
95% CI=[-3.8, 2.2], p=0.59; hours of participation: B=0.02, 
95% CI=[-0.06, 0.09], p=0.66). Baseline fear of movement at the 
symptom resolution visit was a significant predictor of later 
fear of movement (p<0.03 in both TSK models).  

## Layperson summary:

(1) No demographic, medical history, or injury characteristics were associated with 
participating vs not participating in sports in the month after symptoms 
resolved, nor were they associated with the number of hours spent in sports 
in that same timeframe. **Demographics and such don't tell us much about whether an 
athlete will be involved in organized sports immediately after symptom 
resolution.** This makes sense to me - organized sport participation is probably 
more dependent on other factors, such as whether or not your sport is still in 
season...  

(2) At the time of symptom resolution and at the follow-up assessment two months 
later, adolescents involved in organized sports had slightly lower TSK scores and 
slightly higher IPRRS scores. This was NOT statistically significant, so there is 
not a ton we can say here. I would guess based on our data that psychological 
readiness and fear of movement are not significant factors in an athletes 
decision to participate in organized sports after injury. **There are currently 
no established recommendations to guide clinicians or patients in RTP when 
they are experiencing fear/anxiety or low psychological readiness.** 
Therefore, it makes sense that TSK and IPRRS at symptom resolution are not 
associated with hours spent in sports. If your symptoms have resolved, and 
your sport is still in-season, it's likely that an adolescent athlete will 
return to normal sport participation regardless of self-percieved readiness.  

(3) After controling for IPRRS at symptom resolution, spending more time in 
sports is negatively associated with IPRRS at the two month follow-up. This 
is admittedly a strange and unexpected finding. A few things could be happening. 
First, this could be an artifact - a false finding that would disappear if we 
enrolled more subjects in the study. Second, it's possible that some strange 
combination of shorter or longer time to symptom resolution, plus higher or 
lower baseline IPRRS at symptom resolution is contributing to hours in sport 
being a negative factor for later-on IPRRS. Third, it could be that, because 
the beta coefficent is so low for this variable (-0.12), the relationship 
is weak and not clinically meaningful. **Our beta coefficient is telling us 
that, when participants differ in their hours spent in sports, then on 
average they also differ in their IPRRS at follow-up. For every 1 hour 
more sports one person does compared to another, we would expect their 
follow-up IPRRS score to go down by 0.12 points.** This is a very weak 
association - I'm not sure what a meaningful difference in IPRRS is, but 
someone would have to do 10 more hours of sports for that month (like 
adding a whole extra 2+ hour practice each week) in order for their 
expected follow-up IPRRS score to go down by 1.2 points (basically nothing).  

(4) Consistently, a significant predictor of later psychological readiness or 
fear of movement is earlier readiness or fear...  

## Layperson clinical take-aways:

Most athletes participate in sports and a few don't in the month after 
concussion-related symptoms resolve. Demographics, medical history, and 
other related factors are not associated with participation vs 
non-participation. And participation vs non-participation decisions 
seem to not be impacted by psychological readiness or fear of movement 
at the time of symptom resolution (e.g., when people would be gearing up 
to return to play). Participation in sports vs non-participation altogether 
does not appear to be associated with fear of movement or psychological 
readiness when assessed two months later.  

When athletes are involved in sports in the month after their symptoms 
resolve, some people come back to lots of hours of sport participation 
(as high as 80 hours in the month, or about ~2.5 per day) and others 
do very little (as low as 1.5 hours for the whole month). The average 
is about 26 hours per month, or less than 1 hour per day.  

The people doing more hours of sports might be slightly older (nearly 
associated with age), but sex, concussion history, time to symptom 
resolution, or time to return to play clearance are not factors that 
appear to matter much...  

Baseline psychological readiness to return to sport and fear of movement, 
when measured right around the time of symptom resolution, are important 
factors to consider. Athletes with higher psychological readiness or 
lower fear of movement really didn't end up spending more time in 
sports than others. But, these two factors are majorly associated with 
later on psychological readiness and fear of movement - when you're 
more confident or less afraid at symptom resolution, you remain so 
at later timepoints! Though, for psychological readiness specifically, 
just participating in more hours of sports is not an effective method 
for increaseing readiness later on. In fact, spending more hours in 
sport may actually decrease your readiness later on.  

## Final Summary

Participation in sports in the month after concussion symptom resolution 
is normal (~78% of athletes do). Usually, that sport participation is around 
26 hours per month, or about 6.5 hours per week.  

Psychological readiness to return to sport or fear of movement at symptom 
resolution are not associated with sport participation.  

Sport participation is a weak predictor of later-on psychological 
readiness to return to sport, such that doubling your participation hours 
from 26 to 52 hours in that month (a crazy high increase) would still 
only mean an expected decrease in follow-up IPRRS of about 3 points.   

Therefore, just prescribing more sports is really not an effective method 
for improving IPRRS or TSK between symptom resolution and follow-up 
timepoints. We need to look for other alternative interventions!  

The main driver of IPRRS and TSK at two month follow-up assessments are 
baseline IPRRS and TSK at symptom resolution.  
