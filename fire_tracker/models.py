from django.db import models

class Category(models.Model):
    '''A Category the user is budgetting for.'''
    text = models.CharField(max_length=200)
    date_added = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = 'categories'

    def __str__(self):
        '''Return a string representation of the model.'''
        return self.text
    


class Expense(models.Model):
    '''A specific expense in the budget.'''
    topic = models.ForeignKey(Category, on_delete=models.CASCADE)
    text = models.TextField()
    date_added = models.DateTimeField(auto_now_add=True)



    class Meta:
        verbose_name_plural = 'expenses'


    def __str__(self):
            '''Return a simple string representing the expense.'''
            return f"{self.text[:50]}..."
