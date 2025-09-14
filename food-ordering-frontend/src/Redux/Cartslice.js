import { createSlice } from '@reduxjs/toolkit';



const cartSlice = createSlice({
    name: 'cart',
    initialState:{
      items:[],
      count:0,
      restaurantId: null,
    },
    reducers: {
        addItem: (state, action) => {
            const item = action.payload;
             if (state.restaurantId && state.restaurantId !== item.restaurant_id) {
              alert("⚠️ You can only order from one restaurant at a time. Clear cart to continue.");
              return; 
            }
            const existingItem = state.items.find((cartItem) => cartItem.item_name === item.item_name);
            if (!existingItem) {
              state.items.push({ ...item, quantity: 1 });
              state.count++;
              state.restaurantId = item.restaurant_id;
            }
          },

        incrementItem: (state, action) => {
            const item_name = action.payload.item_name;
            const existingItem = state.items.find((cartItem) => cartItem.item_name === item_name);
            if (existingItem) {
              existingItem.quantity += 1;
              state.count++; // Increment total count
            }
        },

        decrementItem: (state, action) => {
          const item_name = action.payload.item_name;
          const existingItemIndex = state.items.findIndex((cartItem) => cartItem.item_name === item_name);
          if (existingItemIndex !== -1) {
            state.items[existingItemIndex].quantity -= 1;
            if (state.items[existingItemIndex].quantity <= 0) {
              state.items.splice(existingItemIndex, 1);
            }
            state.count--; // Decrement total count
          }

          if (state.items.length === 0) {
            state.restaurantId = null;
          }
        
        },

        clearCart: (state) => {
          state.items = [];
          state.count = 0;
          state.restaurantId = null
        },
    },
  },
);

export const { addItem, incrementItem, decrementItem,clearCart } = cartSlice.actions;
export default cartSlice.reducer;

        



