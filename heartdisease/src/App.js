import React, { useState } from 'react';
import './App.css';

function App() {
  const [formData, setFormData] = useState({
    age: '',
    sex: '1',
    cp: '0',
    trestbps: '',
    chol: '',
    fbs: '0',
    restecg: '0',
    thalach: '',
    exang: '0',
    oldpeak: '',
    slope: '0',
    ca: '0',
    thal: '0'
  });

  const [prediction, setPrediction] = useState(null);

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prevState => ({
      ...prevState,
      [name]: value
    }));
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    console.log("Form Data Submitted:", formData);
    // Placeholder for prediction logic or API call
    // For demonstration, let's simulate a prediction
    const output = Math.random() > 0.5 ? 1 : 0;
    setPrediction({
      result: output,
      probability: (Math.random() * 100).toFixed(2)
    });
  };

  return (
    <div className="App">
      <div className="container">
        <header className="header">
          <h1>Heart Disease Prediction</h1>
          <p>Enter patient details to assess heart disease risk</p>
        </header>

        <div className="form-container">
          <form onSubmit={handleSubmit}>
            <div className="form-grid">

              <div className="form-group">
                <label>Age</label>
                <input
                  type="number"
                  name="age"
                  value={formData.age}
                  onChange={handleChange}
                  required
                  placeholder="e.g. 45"
                />
              </div>

              <div className="form-group">
                <label>Gender</label>
                <select name="sex" value={formData.sex} onChange={handleChange}>
                  <option value="1">Male</option>
                  <option value="0">Female</option>
                </select>
              </div>

              <div className="form-group">
                <label>Chest Discomfort Type</label>
                <select name="cp" value={formData.cp} onChange={handleChange}>
                  <option value="0">0: No Discomfort</option>
                  <option value="1">1: Mild Discomfort</option>
                  <option value="2">2: Moderate Discomfort</option>
                  <option value="3">3: Severe Discomfort</option>
                </select>
              </div>

              <div className="form-group">
                <label>Blood Pressure</label>
                <input
                  type="number"
                  name="trestbps"
                  value={formData.trestbps}
                  onChange={handleChange}
                  required
                  placeholder="e.g. 120"
                />
              </div>

              <div className="form-group">
                <label>Cholesterol Level</label>
                <input
                  type="number"
                  name="chol"
                  value={formData.chol}
                  onChange={handleChange}
                  required
                  placeholder="e.g. 200"
                />
              </div>

              <div className="form-group">
                <label>High Blood Sugar</label>
                <select name="fbs" value={formData.fbs} onChange={handleChange}>
                  <option value="0">No</option>
                  <option value="1">Yes</option>
                </select>
              </div>

              <div className="form-group">
                <label>Heart Test Result</label>
                <select name="restecg" value={formData.restecg} onChange={handleChange}>
                  <option value="0">Normal</option>
                  <option value="1">Minor Irregularity</option>
                  <option value="2">Major Irregularity</option>
                </select>
              </div>

              <div className="form-group">
                <label>Highest Heart Rate</label>
                <input
                  type="number"
                  name="thalach"
                  value={formData.thalach}
                  onChange={handleChange}
                  required
                  placeholder="e.g. 150"
                />
              </div>

              <div className="form-group">
                <label>Chest Pain During Activity</label>
                <select name="exang" value={formData.exang} onChange={handleChange}>
                  <option value="0">No</option>
                  <option value="1">Yes</option>
                </select>
              </div>

              <div className="form-group">
                <label>Stress Test Value</label>
                <input
                  type="number"
                  step="0.1"
                  name="oldpeak"
                  value={formData.oldpeak}
                  onChange={handleChange}
                  required
                  placeholder="e.g. 1.0"
                />
              </div>

              <div className="form-group">
                <label>Stress Trend</label>
                <select name="slope" value={formData.slope} onChange={handleChange}>
                  <option value="0">Improving</option>
                  <option value="1">Stable</option>
                  <option value="2">Worsening</option>
                </select>
              </div>

              <div className="form-group">
                <label>Blocked Major Vessels</label>
                <select name="ca" value={formData.ca} onChange={handleChange}>
                  <option value="0">0</option>
                  <option value="1">1</option>
                  <option value="2">2</option>
                  <option value="3">3</option>
                </select>
              </div>

              <div className="form-group">
                <label>Blood Disorder Indicator (Thal)</label>
                <select name="thal" value={formData.thal} onChange={handleChange}>
                  <option value="0">Normal</option>
                  <option value="1">Fixed Issue</option>
                  <option value="2">Reversible Issue</option>
                </select>
              </div>

            </div>

            <div className="actions">
              <button type="submit" className="predict-btn">Predict Risk</button>
            </div>
          </form>

          {prediction && (
            <div className={`result-section ${prediction.result === 1 ? 'high-risk' : 'low-risk'}`}>
              <div className="result-title">
                {prediction.result === 1 ? '⚠️ High Risk Detected' : '✅ Low Risk Detected'}
              </div>
              <div className="result-probability">
                Confidence: {prediction.probability}%
              </div>
            </div>
          )}

        </div>
      </div>
    </div>
  );
}

export default App;
