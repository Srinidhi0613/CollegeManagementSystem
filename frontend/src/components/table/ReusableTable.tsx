interface Props {
    data: any[];
    config: any;
}

const ReusableTable = ({ data, config }: Props) => {

    return (

        <div>

            <h2>{config.title}</h2>

            <table
                border={1}
                cellPadding={10}
                style={{
                    width: "100%",
                    background: "white"
                }}
            >

                <thead>

                    <tr>

                        {config.columns.map((column: any) => (

                            <th key={column.key}>

                                {column.label}

                            </th>
                        ))}

                        <th>
                            Actions
                        </th>

                    </tr>

                </thead>

                <tbody>

                    <tbody>

    {data.length > 0 ? (

        data.map((row: any) => (

            <tr key={row.id}>

                <td>{row.registration_number}</td>

                <td>{row.first_name}</td>

                <td>{row.department}</td>

                <td>{row.year}</td>

                <td>

                    View Edit Delete

                </td>

            </tr>
        ))

    ) : (

        <tr>

            <td colSpan={5}>

                No Data Found

            </td>

        </tr>
    )}

</tbody>

                </tbody>

            </table>

        </div>
    );
};

export default ReusableTable;