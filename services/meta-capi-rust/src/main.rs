use serde::Serialize;

#[derive(Serialize)]
struct CapiEvent<'a> {
    event_name: &'a str,
    event_time: u64,
    channel: &'a str,
    user_hash: &'a str,
}

fn main() {
    let payload = CapiEvent {
        event_name: "Purchase",
        event_time: 1_715_678_200,
        channel: "meta",
        user_hash: "sha256:demo-user-hash",
    };

    println!("{}", serde_json::to_string_pretty(&payload).unwrap());
}
