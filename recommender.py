import pandas as pd

def get_taste_score(recipe, taste_prefs):
    sum = 0
    for aspect, score in taste_prefs.items():
        sum += abs(recipe[aspect] - score)
    return 1- (0.1 *sum)




def get_onhand_score(recipe, onhand):
    if isinstance(onhand, list):
        onhand = {
            item.get('name', '').strip(): item.get('priority', 0)
            for item in onhand
            if isinstance(item, dict) and item.get('name')
        }
    if not isinstance(onhand, dict) or not onhand:
        return 0
    total_priority = sum(onhand.values())
    if total_priority == 0:
        return 0
    score = 0
    for ingredient, priority in onhand.items():
        if ingredient in recipe['Cleaned_Ingredients']:
            score += priority
    return score / total_priority





def recommend_recipe(priorities, taste_prefs, onhand, recipes_df):
    w_taste, w_onhand, w_cost, w_time = priorities

    recipes_df['taste_score'] = recipes_df.apply(lambda r: get_taste_score(r, taste_prefs), axis=1)
    recipes_df['onhand_score'] = recipes_df.apply(lambda r: get_onhand_score(r, onhand), axis=1)

    
    
    # Combine scores 
    recipes_df['final_score'] = ((w_taste * recipes_df['taste_score']) + (w_onhand * recipes_df['onhand_score'])) #+
                                 #(w_cost * recipes_df['cost_score']) + (w_time * recipes_df['time_score']))
    
    # Recommend top recipe
    recommended_recipe = recipes_df.sort_values('final_score', ascending=False).iloc[:5]
    return recommended_recipe


