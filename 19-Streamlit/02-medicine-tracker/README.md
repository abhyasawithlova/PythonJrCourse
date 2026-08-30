# Home Medicine Tracker

## Database approach

### InMemory.

We are going to maintain in a dictionary form.
Easy to implement, it is not permanently persistent.

### File storage.

We can use a file may be a CSV file, to store the data. It is easy to implement and persistent, but it is not scalable, write, read, update operations more critical.

### SQL Database.

We can use a SQL database to store the data. It is easy to implement and persistent.
For example. SQLite, Oracle, PostgreSQL, etc..

## UI Wireframe design

![alt text](assets/image.png)

# What could be improved?

## Completed

- Inventory Page, where we are showing the list of medicines available in the inventory.
- Add Medicine Page, where we can add new medicine to the inventory.
- Update Medicine Page, where we can edit the existing medicine in the inventory.
- Delete Medicine Page, where we can delete the existing medicine in the inventory.

## Pending/Todo

- Implement Profile page, where you can allow user to update their profile. i.e Name, Age, Contact.
  ![alt text](assets/image-1.png)
- View Profile, where you can show the current profile information.
- Implement a search functionality, where you can search for a medicine in the inventory.
  ![alt text](assets/image-2.png)
