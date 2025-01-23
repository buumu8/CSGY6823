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