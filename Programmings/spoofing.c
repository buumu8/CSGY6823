//Spoofing IP Packet
void send_raw_ip_packet(struct ipheader* ip)
{
    struct sockaddr_in dest_info;
    int enable = 1;

    //Create a raw socket
    int sock = socket(AF_INET, SOCK_RAW, IPPROTO_RAW);

    setsockopt(sock, IPPROTO_IP, IP_HDRINCL, &enable, sizeof(enable));

    //Destination info
    dest_info.sin_family = AF_INET;
    dest_info.sin_addr = ip->iph_destip;

    //Send the packet out
    printf("Sending spoofed IP packet...\n");
    if(sendto(sock, ip, ntohs(ip->iph_len),0, (struct sockaddr *)&dest_info, sizeof(dest_info)) < 0){
        perror("PACKET NOT SENT\n");
        return;
    }
    close(sock);
}