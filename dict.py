dict={"1":"One","2":"Two","3":"Three","4":"Four"}
phone=input("enter phone number")
output=""
for i in phone:
    output+=(dict[i])+" "
print(output)