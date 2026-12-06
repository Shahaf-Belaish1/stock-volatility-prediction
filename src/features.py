from sklearn.base import BaseEstimator, TransformerMixin


class StockFeatureEngineer(BaseEstimator, TransformerMixin):

    def fit(self, X, y=None):
        return self

    def transform(self, X):
        X = X.copy()
        X = X.sort_values(["symbol", "date"])

        for window in [5, 20, 60]:
            X[f"historical_vol_{window}d"] = (
                X.groupby("symbol")["daily_return"]
                 .transform(
                     lambda x: x.rolling(window)
                                .std(ddof=0)
                 )
            )

        return X