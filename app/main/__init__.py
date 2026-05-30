"""
   Routes



   db.session handles database create, read, update n delete   
   creates a sessiom for that whole database currently been used by that app instance

   delete all rows
   db.session.query(tabale_name).delete()

   delete one row
   deb.session.delete(row fetched)
   db.session.query(ModelName).filter_by(id=id).delete()

   delete tables
   db.drop_all()

   create data
   item=Item(data)

   db.session.add(item)
   db.session.commit()

   add many data
   db.session.add_all(list_items)
   db.session.commit()

   read all
   db.session.query(table_name).all()

   read one
   db.session.get(modelname ,id)

   read with filter
   db.session.get(modelname).fileter_by(email).first()


   

   you can use model.query its fpor reading only 
   red all
   ModelName.query.all()


   datetime.now(datetime.UTC) for date and time then use .isoformat() to convert to string;
   the deprecated datetime.utcnow() can be replaced with datetime.now(datetime.UTC) to get the current date and time in UTC. To convert it to a string format, you can use the .isoformat() method. Here's an example:
"""