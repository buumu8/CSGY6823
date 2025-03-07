// Load the DNS packet data into C program
// Load the first DNS response packet from file
FILE *f_resp = fopen("ip_resp.bin", "rb");
if (!f_resp){
    perror("Can't open 'ip_resp.bin'");
    exit(1);
}
unsigned char ip_resp[MAX_FILE_SIZE];
int n_resp = fread(ip_resp, 1, MAX_FILE_SIZE, f_resp);

//Change the DNS packet

// Modify the src IP in the IP header (offset=NN)
int ip = (int)inet_addr(src_ip);
memcyp(ip + NN, (void *)&ip, 4)

// Modify the name in the answer field (offset=NN)
memcpy(ip + NN, "")

// Modify the transaction ID field (offset=NN)
unsigned short id = 1000;
unsigned short id_net_order = htons(id);
memcpy(ip + NN, &id_net_order, 2);

// Generate a random name of length 5
char a[26] = "abcdefghijklmnopqrstuvwxyz";
char name[5];
for (int k = 0; k < 5; i++){
    name[k] = a[rand() % 26];
}