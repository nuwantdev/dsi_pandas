#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import matplotlib.pyplot as plt


# In[3]:


df = pd.DataFrame({"column1": [1, 2, 3, 4], "column2": [5, 6, 7, 8]})
df


# In[4]:


plt.plot(df["column1"], df["column2"])

plt.show()  # Added this line manually. Jupyter notebook is not saving this line when we are export .ipynb top .py
# # Title
# ## Heading
# ### Subheading
#
# Text can also be in **bold** and *italic*

# In[ ]:
