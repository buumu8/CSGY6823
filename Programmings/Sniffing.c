//Packet Sending
#include <stdio.h>
#include <string.h>
#include <sys/socket.h>
#include <netinet/ip.h>

void main(){
    struct sockaddr_in dest_info;
    char *data = "Hello Server.\n";

    //Create a network socket.
    int sock = socket(AF_INET, SOCK_DGRAM, IPPROTO_UDP);

    //Provide needed information about destination.
    memset((char *)&dest_info, 0, sizeof(dest_info));
    dest_info.sin_family = AF_INET;
    dest_info.sin_addr.s_addr = inet_addr("10.0.2.5");
    dest_info.sin_port = htons(9090);

    //Send the packet out.
    sendto(sock, data, strlen(data), 0, (struct sockaddr *)&dest_info, sizeof(dest_info));
    close(sock);
}

//Receiving Packets
#include <stdio.h>
#include <string.h>
#include <sys/socket.h>
#include <netinet/ip.h>

void main(){
    struct sockaddr_in server;
    struct sockaddr_in client;
    int clientlen;
    char buf[1500];

    int sock = socket(AF_INET, SOCK_DGRAM, IPPROTO_UDP);

    memset((char *)&server, 0, sizeof(server));
    server.sin_family = AF_INET;
    server.sin_addr.s_addr = htonl(INADDR_ANY);
    server.sin_port = htons(9090);

    if (bind(sock, (struct sockaddr *) &server, sizeof(server)) < 0)
        error("ERROR on binding");
    
    while(1){
        bzero(buf, 1500);
        recvfrom(scok, buf, 1500 - 1, 0, (struct sockaddr *)&client, &clientlen);
        printf("%s\n", buf);
    }
    close(sock);
}

//Packet Capturing Using Raw Socket
int main() {
    int PACKET_LEN = 512;
    char buffer[PACKET_LEN];
    struct sockaddr saddr;
    struct packet_mreq mr;

    //Create the raw socket
    int sock = socket(AF_PACKET, SOCK_RAW, htons(ETH_P_ALL));

    //Turn on the promiscuous mode
    mr.mr_type = PACKET_MR_PROMISC;
    setsockopt(sock, SOL_PACKET, PACKET_ADD_MEMBERSHIP, &mr, sizeof(mr));

    //Getting captured packets
    while(1){
        int data_size = recvfrom(sock, buffer, PACKET_LEN, 0, &saddr, (socklen_t *)sizeof(saddr));
        if(data_size)
            printf("Got one packet\n");
    }
    close(sock);
    return 0;
}

// Set up the packet-capturing logic
int main()
{
    pcap_t *handle;
    char errbuf[PCAP_ERRBUF_SIZE];
    struct bpf_program fp;
    char filter_exp[] = "udp or icmp";
    bpf_u_int32 net;

    //Step1: Open live pcap session on NIC with interface name
    handle = pcap_open_live("enp0s3", 8192, 1, 1000, errbuf); //interface, length, 1=promiscuous mode, 1 second, error)

    //Step2: Compile filter_exp into BPF psuedo-code
    pcap_compile(handle, &fp, filter_exp, 0, net);
    if (pcap_setfilter(handle, &fp) !=0){
        pcap_perror(handle, "Error: ");
        exit(EXIT_FAILURE);
    }

    //Step3: Capture packets
    pcap_loop(handle, -1, got_packet, NULL); //-1 = do this forever

    pcap_close(handle); //Close the handle
    return 0;
}

//Get a packet and process it
void got_packet(u_char *args, const struct pcap_pkthdr *header, const u_char *packet){
    printf("Got a packet\n");
    struct ethheader *eth = (struct ethheader *)packet;
    
    if(ntohs(eth->ether_type) == 0x800){
        struct ipheader *ip = (struct ipheader *)(packet + sizeof(struct ethheader));
        printf("    From: %s\n", inet_ntoa(ip->iph_sourceip));
        printf("    To: %s\n", inet_ntoa(ip->iph_destip));

        switch(ip->iph_protocol){
            case IPPROTO_TCP:
                printf("        Protocol: TCP\n");
            case IPPROTO_UDP:
                printf("        Protocol: UDP\n");
            case IPPROTO_ICMP:
                printf("        Protocol: ICMP\n");
            default:
                printf("        Protocol: Others\n");
                break;
        }
    }
}

