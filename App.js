import React, { useState } from 'react';
import axios from 'axios';

function App() {
  const [url, setUrl] = useState('');
  const [recipe, setRecipe] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleExtract = async () => {
    if (!url) return alert("Please enter a URL");
    setLoading(true);
    try {
      const response = await axios.post(`http://127.0.0.1:8000/extract?url=${encodeURIComponent(url)}`);
      setRecipe(response.data);
    } catch (error) {
      console.error(error);
      alert("Error: Backend run అవుతుందో లేదో చూసుకో!");
    }
    setLoading(false);
  };

  return (
    <div style={{ padding: '40px', fontFamily: 'Segoe UI', backgroundColor: '#f4f7f6', minHeight: '100vh' }}>
      <h1 style={{ color: '#2c3e50' }}>Gemini Recipe Extractor</h1>
      <div style={{ marginBottom: '20px' }}>
        <input 
          type="text" 
          placeholder="Recipe URL ని ఇక్కడ పేస్ట్ చేయి..." 
          value={url} 
          onChange={(e) => setUrl(e.target.value)}
          style={{ width: '70%', padding: '12px', borderRadius: '5px', border: '1px solid #ccc' }}
        />
        <button onClick={handleExtract} style={{ padding: '12px 25px', marginLeft: '10px', backgroundColor: '#27ae60', color: 'white', border: 'none', borderRadius: '5px', cursor: 'pointer' }}>
          {loading ? 'Extracting...' : 'Get Recipe'}
        </button>
      </div>

      {recipe && (
        <div style={{ backgroundColor: 'white', padding: '20px', borderRadius: '10px', boxShadow: '0 4px 6px rgba(0,0,0,0.1)' }}>
          <h2 style={{ color: '#e67e22' }}>{recipe.title}</h2>
          <hr />
          <h3>Ingredients:</h3>
          <ul>
            {recipe.ingredients.map((ing, i) => (
              <li key={i}>{ing.quantity} {ing.unit} {ing.item}</li>
            ))}
          </ul>
          <h3>Instructions:</h3>
          <ol>
            {recipe.instructions.map((step, i) => (
              <li key={i}>{step}</li>
            ))}
          </ol>
        </div>
      )}
    </div>
  );
}

export default App;