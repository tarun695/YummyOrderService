import { Outlet } from "react-router";
import RestHeader from "./RestHeader";
import React from "react";

export default function SecondaryHome(){
    return(
        <div>
            <RestHeader></RestHeader>
            <Outlet></Outlet>
        </div>
    )
}