import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import StandardScaler
import warnings
warnings.filterwarnings('ignore')

class SkillRecommender:
    """ML-based skill and branch recommendation system"""
    
    def __init__(self):
        self.kmeans_model = None
        self.tree_model = None
        self.scaler = StandardScaler()
        self.model_trained = False
        
        # Branch descriptions
        self.branch_info = {
            "Computer Science Engineering": {
                "description": "Focus on software development, algorithms, AI/ML, and computing systems. Best for students strong in mathematics and logical thinking.",
                "skills": ["Programming", "Problem Solving", "Mathematics", "Logical Thinking"],
                "career": ["Software Engineer", "Data Scientist", "AI Engineer", "Web Developer"],
                "avg_package": "8-15 LPA"
            },
            "Information Science Engineering": {
                "description": "Blend of CS and IT, focusing on data management, networks, and software systems.",
                "skills": ["Programming", "Database Management", "Networks", "Software Development"],
                "career": ["Software Developer", "System Analyst", "Database Administrator"],
                "avg_package": "7-12 LPA"
            },
            "Electronics & Communication": {
                "description": "Study of electronic devices, circuits, communication systems, and signal processing.",
                "skills": ["Circuit Design", "Signal Processing", "Communication Systems", "Physics"],
                "career": ["Electronics Engineer", "VLSI Engineer", "Telecom Engineer"],
                "avg_package": "6-10 LPA"
            },
            "Mechanical Engineering": {
                "description": "Design, analysis, and manufacturing of mechanical systems. Core engineering branch.",
                "skills": ["CAD/CAM", "Thermodynamics", "Manufacturing", "Physics"],
                "career": ["Mechanical Engineer", "Design Engineer", "Production Manager"],
                "avg_package": "5-9 LPA"
            },
            "Civil Engineering": {
                "description": "Design and construction of infrastructure like buildings, roads, bridges, and dams.",
                "skills": ["Structural Analysis", "Construction", "Surveying", "Project Management"],
                "career": ["Civil Engineer", "Structural Engineer", "Site Engineer"],
                "avg_package": "4-8 LPA"
            },
            "Electrical Engineering": {
                "description": "Study of electricity, electronics, and electromagnetism including power systems.",
                "skills": ["Power Systems", "Control Systems", "Electrical Machines", "Physics"],
                "career": ["Electrical Engineer", "Power Engineer", "Control Engineer"],
                "avg_package": "5-9 LPA"
            },
            "Chemical Engineering": {
                "description": "Application of chemistry, physics, and biology to convert raw materials into useful products.",
                "skills": ["Chemistry", "Process Design", "Thermodynamics", "Research"],
                "career": ["Chemical Engineer", "Process Engineer", "Quality Engineer"],
                "avg_package": "6-10 LPA"
            }
        }
    
    def create_training_data(self):
        """Create synthetic training data for model"""
        np.random.seed(42)
        
        data = []
        
        # Computer Science pattern: High Math, High Computer
        for i in range(50):
            data.append({
                'math': np.random.randint(75, 100),
                'physics': np.random.randint(60, 90),
                'chemistry': np.random.randint(50, 80),
                'biology': np.random.randint(30, 60),
                'computer': np.random.randint(75, 100),
                'english': np.random.randint(60, 90),
                'branch': 'Computer Science Engineering'
            })
        
        # Electronics pattern: High Physics, Good Math
        for i in range(50):
            data.append({
                'math': np.random.randint(65, 90),
                'physics': np.random.randint(70, 95),
                'chemistry': np.random.randint(55, 85),
                'biology': np.random.randint(30, 60),
                'computer': np.random.randint(50, 80),
                'english': np.random.randint(55, 85),
                'branch': 'Electronics & Communication'
            })
        
        # Mechanical pattern: High Physics, Good Math
        for i in range(50):
            data.append({
                'math': np.random.randint(60, 85),
                'physics': np.random.randint(65, 90),
                'chemistry': np.random.randint(50, 80),
                'biology': np.random.randint(30, 60),
                'computer': np.random.randint(40, 70),
                'english': np.random.randint(50, 80),
                'branch': 'Mechanical Engineering'
            })
        
        # Chemical pattern: High Chemistry
        for i in range(40):
            data.append({
                'math': np.random.randint(60, 85),
                'physics': np.random.randint(55, 85),
                'chemistry': np.random.randint(70, 95),
                'biology': np.random.randint(50, 80),
                'computer': np.random.randint(40, 70),
                'english': np.random.randint(50, 80),
                'branch': 'Chemical Engineering'
            })
        
        # Civil pattern: Balanced, Good Physics
        for i in range(40):
            data.append({
                'math': np.random.randint(55, 80),
                'physics': np.random.randint(60, 85),
                'chemistry': np.random.randint(50, 75),
                'biology': np.random.randint(30, 60),
                'computer': np.random.randint(40, 70),
                'english': np.random.randint(55, 85),
                'branch': 'Civil Engineering'
            })
        
        # Information Science: Good Programming, Math
        for i in range(40):
            data.append({
                'math': np.random.randint(70, 95),
                'physics': np.random.randint(60, 85),
                'chemistry': np.random.randint(50, 75),
                'biology': np.random.randint(30, 60),
                'computer': np.random.randint(70, 95),
                'english': np.random.randint(60, 90),
                'branch': 'Information Science Engineering'
            })
        
        # Electrical: High Physics, Good Math
        for i in range(40):
            data.append({
                'math': np.random.randint(65, 88),
                'physics': np.random.randint(70, 92),
                'chemistry': np.random.randint(52, 82),
                'biology': np.random.randint(30, 60),
                'computer': np.random.randint(45, 75),
                'english': np.random.randint(52, 82),
                'branch': 'Electrical Engineering'
            })
        
        return pd.DataFrame(data)
    
    def train_model(self):
        """Train both KMeans and Decision Tree models"""
        try:
            # Create training data
            training_data = self.create_training_data()
            
            # Prepare features
            features = ['math', 'physics', 'chemistry', 'biology', 'computer', 'english']
            X = training_data[features]
            y = training_data['branch']
            
            # Scale features
            X_scaled = self.scaler.fit_transform(X)
            
            # Train KMeans for clustering
            self.kmeans_model = KMeans(n_clusters=7, random_state=42, n_init=10)
            self.kmeans_model.fit(X_scaled)
            
            # Train Decision Tree for classification
            self.tree_model = DecisionTreeClassifier(max_depth=6, random_state=42)
            self.tree_model.fit(X_scaled, y)
            
            self.model_trained = True
            
            # Calculate accuracy
            accuracy = self.tree_model.score(X_scaled, y)
            
            return accuracy
            
        except Exception as e:
            print(f"Error training model: {str(e)}")
            return None
    
    def recommend_branch(self, marks_data):
        """
        Recommend engineering branches based on marks
        marks_data: dict with keys: math, physics, chemistry, biology, computer, english
        """
        if not self.model_trained:
            self.train_model()
        
        try:
            # Prepare input
            features = ['math', 'physics', 'chemistry', 'biology', 'computer', 'english']
            input_data = np.array([[marks_data[f] for f in features]])
            
            # Scale input
            input_scaled = self.scaler.transform(input_data)
            
            # Get prediction from Decision Tree
            predicted_branch = self.tree_model.predict(input_scaled)[0]
            
            # Get probabilities for all classes
            probabilities = self.tree_model.predict_proba(input_scaled)[0]
            branches = self.tree_model.classes_
            
            # Calculate match scores based on subject strengths
            recommendations = []
            
            for branch, prob in zip(branches, probabilities):
                # Calculate match score (0-100)
                match_score = self._calculate_match_score(marks_data, branch) * prob
                match_score = min(100, match_score * 100)
                
                description = self.branch_info.get(branch, {}).get('description', 'No description available')
                
                recommendations.append((branch, match_score, description))
            
            # Sort by match score
            recommendations.sort(key=lambda x: x[1], reverse=True)
            
            return recommendations
            
        except Exception as e:
            print(f"Error recommending branch: {str(e)}")
            return []
    
    def _calculate_match_score(self, marks_data, branch):
        """Calculate match score based on subject requirements"""
        # Define subject weights for each branch
        branch_weights = {
            "Computer Science Engineering": {
                'math': 0.3, 'physics': 0.15, 'chemistry': 0.1,
                'biology': 0.05, 'computer': 0.35, 'english': 0.05
            },
            "Information Science Engineering": {
                'math': 0.25, 'physics': 0.15, 'chemistry': 0.1,
                'biology': 0.05, 'computer': 0.35, 'english': 0.1
            },
            "Electronics & Communication": {
                'math': 0.25, 'physics': 0.35, 'chemistry': 0.15,
                'biology': 0.05, 'computer': 0.15, 'english': 0.05
            },
            "Mechanical Engineering": {
                'math': 0.25, 'physics': 0.35, 'chemistry': 0.15,
                'biology': 0.05, 'computer': 0.1, 'english': 0.1
            },
            "Civil Engineering": {
                'math': 0.25, 'physics': 0.3, 'chemistry': 0.15,
                'biology': 0.05, 'computer': 0.1, 'english': 0.15
            },
            "Electrical Engineering": {
                'math': 0.25, 'physics': 0.35, 'chemistry': 0.15,
                'biology': 0.05, 'computer': 0.12, 'english': 0.08
            },
            "Chemical Engineering": {
                'math': 0.2, 'physics': 0.2, 'chemistry': 0.4,
                'biology': 0.1, 'computer': 0.05, 'english': 0.05
            }
        }
        
        weights = branch_weights.get(branch, {k: 1/6 for k in marks_data.keys()})
        
        # Calculate weighted score
        score = sum(marks_data[subject] * weights.get(subject, 0) for subject in marks_data.keys())
        
        return score / 100  # Normalize to 0-1
    
    def get_branch_details(self, branch_name):
        """Get detailed information about a branch"""
        return self.branch_info.get(branch_name, {})
    
    def compare_strengths(self, marks_data):
        """Analyze student's subject strengths"""
        subjects = ['math', 'physics', 'chemistry', 'biology', 'computer', 'english']
        strengths = {subject: marks_data[subject] for subject in subjects}
        
        # Sort by marks
        sorted_strengths = sorted(strengths.items(), key=lambda x: x[1], reverse=True)
        
        analysis = {
            'strongest': sorted_strengths[0],
            'weakest': sorted_strengths[-1],
            'average': np.mean(list(strengths.values())),
            'all_subjects': sorted_strengths
        }
        
        return analysis


if __name__ == "__main__":
    # Test the recommender
    recommender = SkillRecommender()
    
    # Train model
    print("Training model...")
    accuracy = recommender.train_model()
    print(f"Model trained with accuracy: {accuracy:.4f}")
    
    # Test recommendation
    test_marks = {
        'math': 85,
        'physics': 75,
        'chemistry': 70,
        'biology': 55,
        'computer': 90,
        'english': 75
    }
    
    print("\nTest Marks:")
    for subject, marks in test_marks.items():
        print(f"{subject.capitalize()}: {marks}")
    
    print("\nRecommendations:")
    recommendations = recommender.recommend_branch(test_marks)
    for i, (branch, score, desc) in enumerate(recommendations[:3], 1):
        print(f"\n{i}. {branch}")
        print(f"   Match Score: {score:.1f}%")
        print(f"   Description: {desc}")