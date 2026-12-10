# from abc import ABC, abstractmethod
#
#
# # 1. Abstract class Model
# class Model(ABC):
#
#     @abstractmethod
#     def train(self, data):
#         pass
#
#     @abstractmethod
#     def predict(self, data):
#         pass
#
#
# # 2. LinearRegressionModel
# class LinearRegressionModel(Model):
#
#     def train(self, data):
#         print("Training Linear Regression Model")
#
#     def predict(self, data):
#         print("Linear Regression prediction")
#         return 100
#
#
# # 3. DecisionTreeModel
# class DecisionTreeModel(Model):
#
#     def train(self, data):
#         print("Training Decision Tree Model")
#
#     def predict(self, data):
#         print("Decision Tree prediction")
#         return "Class A"
#
#
# # 4. Transformation class
# class Transformation:
#
#     def apply(self, data):
#         print("Transforming data")
#         return data
#
#
# # 5. Pipeline class
# class Pipeline:
#     def __init__(self, model):
#         self.__model = model
#         self.__steps = [Transformation()]
#
#     def train(self, data):
#         transformed_data = self.__transform(data)
#         self.__model.train(transformed_data)
#
#     def __transform(self, data):
#         for step in self.__steps:
#             data = step.apply(data)
#         return data
#
#     def __call__(self, data):
#         transformed_data = self.__transform(data)
#         return self.__model.predict(transformed_data)
#
#
# # 6. Demonstration
# data = [10, 20, 30]
#
# model1 = LinearRegressionModel()
# pipeline1 = Pipeline(model1)
# #
# pipeline1.train(data)
# print("Result:", pipeline1(data))
# #
# # print()
# #
# # model2 = DecisionTreeModel()
# # pipeline2 = Pipeline(model2)
# #
# # pipeline2.train(data)
# # print("Result:", pipeline2(data))























from abc import ABC, abstractmethod


# 1. Abstract class
class StatementFormatter(ABC):

    @abstractmethod
    def format(self, statement):
        pass

    def __call__(self, statement):
        return self.format(statement)

    def __repr__(self):
        return f"{self.__class__.__name__}()"


# 2. PDF Formatter
class PDFFormatter(StatementFormatter):

    def format(self, statement):
        return f"PDF Statement: {statement}"


# 3. JSON Formatter
class JSONFormatter(StatementFormatter):

    def format(self, statement):
        return {"statement": statement}


# 4. Text Formatter
class TextFormatter(StatementFormatter):

    def format(self, statement):
        return f"TEXT Statement: {statement}"


# 5. Reporting Pipeline
class ReportingPipeline:

    def __init__(self, formatter):
        self.formatter = formatter

    def generate_report(self, statement):
        return self.formatter(statement)


# 6. Demonstration
statement = "Account Balance: ₹5000"

formatters = [
    PDFFormatter(),
    JSONFormatter(),
    TextFormatter()
]

for formatter in formatters:
    pipeline = ReportingPipeline(formatter)

    print("Formatter:", repr(formatter))
    print("Report:", pipeline.generate_report(statement))
    print()