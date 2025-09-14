import React from "react";
import {Routes,Route, BrowserRouter} from "react-router"
import Home from "../pages/Home"
import Login from "../pages/Login"
import Signup from "../pages/Signup"
import SearchRestaurant from "../pages/SearchRestaurant"
import RestaurantMenu from "../pages/restaurantmenu";
import SecondaryHome from "../pages/SecondaryHome";
import { Provider} from "react-redux";
import { store } from "./Redux/Store";
import Checkout from "../pages/Checkout";
import RegisterRestaurant from "../pages/Registerrestaurant";
import MyOrders from "../pages/Myorders";
import RestaurantMenuManagement from "../pages/RestaurantMenuManagement";
import ViewProfile from "../pages/ViewProfile";
import Logout from "../pages/Logout";
import EditProfile from "../pages/EditProfile";
import ReviewForm from "../pages/ReviewForm";
import MenuItemReview from "../pages/MenuItemReview";
import ViewReview from "../pages/ViewReview";
import FavoritesPage from "../pages/FavoritesPage";
import CustomerOrders from "../pages/CustomerOrders";
import UpdateMenu from "../pages/UpdateMenu";
import DeleteMenu from "../pages/DeleteMenu";
import ViewFeedback from "../pages/ViewFeedback";
import SubmitFeedback from "../pages/SubmitFeedback";




function App(){
  return(
    <>
    <Provider store={store}>
    <Routes>
      <Route path='/' element={<Home></Home>}></Route>
      <Route path='/login' element={<Login></Login>}></Route>
      <Route path='/Signup' element={<Signup></Signup>}></Route>
      <Route path='/Checkout' element={<Checkout></Checkout>}></Route>
      <Route path="/profile" element={<ViewProfile></ViewProfile>}></Route>
      <Route path="/restaurants/:id/menu" element={<RestaurantMenuManagement></RestaurantMenuManagement>}></Route>
      <Route path="/register-restaurant" element={<RegisterRestaurant></RegisterRestaurant>}></Route>
      <Route path="/orders" element={<MyOrders></MyOrders>}></Route>
      <Route path="/logout" element={<Logout></Logout>}></Route>
      <Route path="/editprofile" element={<EditProfile></EditProfile>}></Route>
      <Route path="/:restid/review" element={<ReviewForm></ReviewForm>}></Route>
      <Route path="/menuitemreview/:id" element={<MenuItemReview></MenuItemReview>}></Route>
      <Route path="/viewreview/:id" element={<ViewReview></ViewReview>}></Route>
      <Route path="/favorites" element={<FavoritesPage></FavoritesPage>}></Route>
      <Route path="/my-orders" element={<CustomerOrders></CustomerOrders>}></Route>
      <Route path="/owner/restaurant/:id/update" element={<UpdateMenu></UpdateMenu>}></Route>
      <Route path="/owner/restaurant/:id/delete" element={<DeleteMenu></DeleteMenu>}></Route>
      <Route path="/feedback/submit" element={<SubmitFeedback></SubmitFeedback>}></Route>      
      <Route path="/feedback/view" element={<ViewFeedback></ViewFeedback>}></Route> 
      <Route element={<SecondaryHome></SecondaryHome>}>
          <Route path="/search" element={<SearchRestaurant></SearchRestaurant>}></Route>
          <Route path="/restaurant/:id" element={<RestaurantMenu></RestaurantMenu>}></Route>
      </Route>

       
    </Routes>
    </Provider>
    
    </>
  )

}

export default App