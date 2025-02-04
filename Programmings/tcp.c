//TCP Client Program

#include <stdio.h>
#include <string.h>
#include <sys/socket.h>
#include <netinet/ip.h>

int main(){
    //Create Socket:
    int sockfd = socket(AF_INET, SOCK_STREAM, 0); //SOCK_STREAM means TCP

    //Set the destination information
    struct sockaddr_in dest;
    memset(&dest, 0, sizeof(struct sockaddr_in));
    dest.sin_family = AF_INET;
    dest.sin_addr.s_addr = inet_addr("10.0.2.17"); // destination address
    dest.sin_port = htons(9000); // destination port

    //Connect to the server
    connect(sockfd, (struct sockaddr *)&dest, sizeof(struct sockaddr_in));

    // Write data
    char *buffer1 = "Hello Server!\n";
    char *buffer2 = "Hello Again!\n";
    write(sockfd, buffer1, strlen(buffer1));
    write(sockfd, buffer2, strlen(buffer2));

    return 0;
}

//TCP Server Program
#include <stdio.h>
#include <string.h>
#include <sys/socket.h>
#include <netinet/ip.h>

int main(){
    int sockfd, newsockfd;
    struct sockaddr_in my_addr, client_addr;
    char buffer[100];

    //Create socket
    sockfd = socket(AF_INET, SOCK_STREAM, 0);

    //Set the destination information
    memeset(&my_addr, 0, sizeof(struct sockaddr_in));
    my_addr.sin_family = AF_INET;
    my_addr.sin_port = htons(9090);

    //Bind the socket to a port number
    bind(sockfd, (struct sockaddr *)&my_addr, sizeof(struct sockaddr_in));

    //Listen for connections
    listen(sockfd, 5); // how many can be put in the queue? 
    int client_len = sizeof(client_addr);
    newsockfd = accept(sockfd, (struct sockaddr *)&client_addr, &client_len);

    //Read data
    memset(buffer, 0, sizeof(buffer));
    int len = read(newsockfd, buffer, 100);
    printf("Received %d bytes: %s", len, buffer);

    return 0;
}