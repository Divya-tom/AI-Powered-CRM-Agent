import { useEffect, useState } from "react";
import API from "../services/api";

function Dashboard() {

    const [insights, setInsights] = useState(null);

    useEffect(() => {
        API.get("/insights")
            .then((response) => {
                setInsights(response.data);
            })
            .catch((error) => {
                console.log(error);
            });
    }, []);

    return (
        <div>
            <h1>AI CRM Dashboard</h1>

            {insights ? (
                <div>

                    <h3>Total HCPs</h3>
                    <p>{insights.total_hcps}</p>

                    <h3>Total Interactions</h3>
                    <p>{insights.total_interactions}</p>

                    <h3>Follow-ups Available</h3>
                    <p>{insights.followups_available}</p>

                    <h3>Specializations</h3>
                    <p>
                        {Object.keys(insights.specializations).join(", ")}
                    </p>

                </div>
            ) : (
                <p>Loading AI Insights...</p>
            )}

        </div>
    );
}

export default Dashboard;