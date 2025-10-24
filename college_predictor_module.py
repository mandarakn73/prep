import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.linear_model import HuberRegressor
import warnings
warnings.filterwarnings('ignore')

class CollegePredictor:
    """ML-based college predictor using XGBoost/Huber Regressor"""
    
    def __init__(self):
        self.model = None
        self.label_encoders = {}
        self.model_trained = False
        self.feature_columns = ['rank', 'category_encoded', 'branch_encoded', 'location_encoded']
        
    def create_sample_data(self):
        """Create sample cutoff data for demonstration"""
        np.random.seed(42)
        
        colleges = [
            "RV College of Engineering", "BMS College of Engineering", 
            "PES University", "MS Ramaiah Institute of Technology",
            "BMS Institute of Technology", "Dayananda Sagar College",
            "NIE Institute of Technology, Mysore", "NMAM Institute of Technology, Nitte",
            "KLE Technological University", "Manipal Institute of Technology",
            "Siddaganga Institute of Technology", "JSS Science & Technology University",
            "Canara Engineering College", "SJCE Mysore", "Basaveshwar Engineering College"
        ]
        
        branches = [
            "Computer Science", "Information Science", "Electronics", 
            "Mechanical", "Civil", "Electrical", "Chemical"
        ]
        
        locations = ["Bangalore", "Mysore", "Mangalore", "Hubli"]
        categories = ["General", "OBC", "SC", "ST", "EWS"]
        
        data = []
        
        for college in colleges:
            college_rank = colleges.index(college)
            base_cutoff = 500 + (college_rank * 500)
            
            for branch in branches:
                branch_factor = branches.index(branch) * 300
                
                for category in categories:
                    if category == "General":
                        cat_factor = 0
                    elif category == "OBC":
                        cat_factor = 1000
                    elif category == "SC":
                        cat_factor = 3000
                    elif category == "ST":
                        cat_factor = 5000
                    else:  # EWS
                        cat_factor = 500
                    
                    cutoff = base_cutoff + branch_factor + cat_factor + np.random.randint(-200, 200)
                    cutoff = max(100, cutoff)
                    
                    location = np.random.choice(locations)
                    
                    data.append({
                        'college': college,
                        'branch': branch,
                        'category': category,
                        'location': location,
                        'cutoff_rank': cutoff,
                        'year': 2024
                    })
        
        return pd.DataFrame(data)
    
    def preprocess_data(self, df):
        """Preprocess data for training"""
        # Create a copy
        df_processed = df.copy()
        
        # Encode categorical variables
        categorical_cols = ['category', 'branch', 'location']
        
        for col in categorical_cols:
            if col not in self.label_encoders:
                self.label_encoders[col] = LabelEncoder()
                df_processed[f'{col}_encoded'] = self.label_encoders[col].fit_transform(df_processed[col])
            else:
                df_processed[f'{col}_encoded'] = self.label_encoders[col].transform(df_processed[col])
        
        return df_processed
    
    def train_model(self, data, model_type='huber'):
        """Train the prediction model"""
        try:
            # Preprocess data
            df_processed = self.preprocess_data(data)
            
            # Prepare features and target
            X = df_processed[['category_encoded', 'branch_encoded', 'location_encoded']]
            y = df_processed['cutoff_rank']
            
            # Split data
            X_train, X_test, y_train, y_test = train_test_split(
                X, y, test_size=0.2, random_state=42
            )
            
            # Train model
            if model_type == 'huber':
                self.model = HuberRegressor(epsilon=1.35, max_iter=200)
            else:
                self.model = GradientBoostingRegressor(
                    n_estimators=100, 
                    learning_rate=0.1,
                    max_depth=5,
                    random_state=42
                )
            
            self.model.fit(X_train, y_train)
            
            # Calculate accuracy
            score = self.model.score(X_test, y_test)
            self.model_trained = True
            
            return score
            
        except Exception as e:
            print(f"Error training model: {str(e)}")
            return None
    
    def predict_colleges(self, rank, category, branch, location, data=None):
        """Predict suitable colleges based on input"""
        if not self.model_trained:
            print("Model not trained yet!")
            return pd.DataFrame()
        
        try:
            # Load or use provided data
            if data is None:
                data = self.create_sample_data()
            
            # Preprocess
            df_processed = self.preprocess_data(data)
            
            # Filter by preferences
            filtered_data = df_processed.copy()
            
            if location != "Any":
                filtered_data = filtered_data[filtered_data['location'] == location]
            
            if branch != "Any":
                filtered_data = filtered_data[filtered_data['branch'] == branch]
            
            # Add probability based on rank vs cutoff
            filtered_data['admission_probability'] = filtered_data['cutoff_rank'].apply(
                lambda x: max(0, min(100, 100 * (1 - (rank / x)) if x > 0 else 0))
            )
            
            # Filter colleges where student has a chance
            filtered_data = filtered_data[filtered_data['cutoff_rank'] >= rank * 0.8]
            
            # Sort by cutoff rank (ascending) and probability (descending)
            filtered_data = filtered_data.sort_values(
                ['cutoff_rank', 'admission_probability'], 
                ascending=[True, False]
            )
            
            # Select relevant columns
            result = filtered_data[[
                'college', 'branch', 'category', 'location', 
                'cutoff_rank', 'admission_probability'
            ]].head(20)
            
            return result
            
        except Exception as e:
            print(f"Error predicting colleges: {str(e)}")
            return pd.DataFrame()
    
    def get_cutoff_trends(self, college_name, branch, data=None):
        """Get cutoff trends for a specific college and branch"""
        if data is None:
            data = self.create_sample_data()
        
        trends = data[
            (data['college'] == college_name) & 
            (data['branch'] == branch)
        ].sort_values('year')
        
        return trends
    
    def compare_colleges(self, college_list, branch, category, data=None):
        """Compare cutoffs across multiple colleges"""
        if data is None:
            data = self.create_sample_data()
        
        comparison = data[
            (data['college'].isin(college_list)) &
            (data['branch'] == branch) &
            (data['category'] == category)
        ][['college', 'cutoff_rank', 'location']]
        
        return comparison.sort_values('cutoff_rank')


if __name__ == "__main__":
    # Test the predictor
    predictor = CollegePredictor()
    
    # Create sample data
    sample_data = predictor.create_sample_data()
    print("Sample data created:")
    print(sample_data.head())
    
    # Train model
    print("\nTraining model...")
    accuracy = predictor.train_model(sample_data)
    print(f"Model trained with R² score: {accuracy:.4f}")
    
    # Test prediction
    print("\nTesting prediction...")
    predictions = predictor.predict_colleges(
        rank=5000,
        category="General",
        branch="Computer Science",
        location="Bangalore",
        data=sample_data
    )
    print("\nTop 5 Predictions:")
    print(predictions.head())