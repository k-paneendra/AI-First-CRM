import { configureStore, createSlice, createAsyncThunk } from "@reduxjs/toolkit";
import axios from "axios";

const API_URL = "http://127.0.0.1:8000";

// This tells Redux to fetch all our logged meetings from our FastAPI backend
export const fetchInteractions = createAsyncThunk(
  "interactions/fetchAll",
  async () => {
    const response = await axios.get(`${API_URL}/interactions/`);
    return response.data;
  }
);

// This tells Redux to send a new meeting to our backend and save it
export const addInteraction = createAsyncThunk(
  "interactions/add",
  async (interactionData) => {
    const response = await axios.post(`${API_URL}/interactions/`, interactionData);
    return response.data.data;
  }
);

const interactionSlice = createSlice({
  name: "interactions",
  initialState: {
    list: [],
    loading: false,
    error: null,
  },
  reducers: {},
  extraReducers: (builder) => {
    builder
      // Fetch interactions
      .addCase(fetchInteractions.pending, (state) => {
        state.loading = true;
      })
      .addCase(fetchInteractions.fulfilled, (state, action) => {
        state.loading = false;
        state.list = action.payload;
      })
      .addCase(fetchInteractions.rejected, (state, action) => {
        state.loading = false;
        state.error = action.error.message;
      })
      // Add a new interaction
      .addCase(addInteraction.fulfilled, (state, action) => {
        state.list.push(action.payload);
      });
  },
});

export const store = configureStore({
  reducer: {
    interactions: interactionSlice.reducer,
  },
});