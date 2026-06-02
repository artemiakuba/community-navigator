import { useState } from "react";
import api from "./services/api";

function App() {
  const [resources, setResources] = useState([]);

 const loadResources = async () => {
   try {
     const response = await api.get("/resources/");
     console.log(response.data);
     setResources(response.data);
   } catch (error) {
     console.error(error);
     console.error(error.response);
     alert("Could not load resources.");
   }
 };

  return (
    <div style={{ padding: "20px" }}>
      <h1>Community Resource Navigator</h1>

      <button onClick={loadResources}>
        Load Resources
      </button>

      <hr />

      {resources.map((resource) => (
        <div
          key={resource.id}
          style={{
            border: "1px solid #ccc",
            padding: "10px",
            marginBottom: "10px"
          }}
        >
          <h3>{resource.name}</h3>
          <p><strong>Category:</strong> {resource.category}</p>
          <p><strong>Address:</strong> {resource.address}</p>
        </div>
      ))}
    </div>
  );
}

export default App;
