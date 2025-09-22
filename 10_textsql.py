from a10_edition import app, db, TodoItem  # Import from models.py
#insert data :

with app.app_context(): # Required to use the database outside of a request context.
    try :
        def f_insert():
            num = input("what you want to insert")
            new_insert = TodoItem(content=num)
            db.session.add(new_insert)
            db.session.commit()
            print("insert successfully")
    except Exception as e:
        db.session.rollback()
        print(f"Error deleting: {e}")
    finally:
        db.session.close()
        # delete data

    def f_delete():
        try:
            num_delete = int(input("what you want to delete"))
            delete_num = TodoItem.query.get(num_delete)
            if delete_num:
                db.session.delete(delete_num)
                db.session.commit()
                print("delete successfully")
            else :
                print("not found item")
        except ValueError:
            print("enter Integer")
        except Exception as e:
            db.session.rollback()
            print(f"Error deleting: {e}")
        finally:
            db.session.close()

    def f_bianli():
        todos = TodoItem.query.all()
        if todos :
            for t in todos:
                print(t.id, t.content)
        else :
            print("empty there")
    # Create all tables
    db.create_all()  # Create tables
    while True:
        num_chose=input("1 add 2 delete 3 biali other to quie")
        if num_chose=='1':
            f_insert()
        elif num_chose=='2':
            f_delete()
        elif num_chose=='3':
            f_bianli()
        else :
            break

