
#kMod.c
#include <linux/module.h>
#include <linux/kernel.h>
#include <linux/init.h>

static int kmodule_init(void){
    printk(KERN_INFO "Initializing this module\n");
    return 0;
}

static void kmodule_exit(void){
    printk(KERN_INFO "Module cleanup\n");
}

module_init(kmodule_init);
module_exit(kmodule_exit);

MODULE_LICENSE("GPL")

// Compilation (Makefile)

obj - m += kMod.o
               all : make -
           C / lib / modules / $(shell uname - r) / build M = $(PWD) modules
                                                                  clean : make -
                                                                          C / lib / modules / $(shell uname - r) / build M = $(PWD) clean

// Insert the kernel module into the running kernel

                                                                                                                                 sudo insmod kMod.ko

// List kernel modules

                                                                                                                                     lsmod |
                                                                                                                             grep kMod

// Remove the specified module from the kernel

                                                                                                                                 sudo rmmod kMod

// Check the Results

                                                                                                                                     dmesg

// Minifirewall code
// Hooking filter code to Netfilter hooks
static struct nf_hook_ops telnetFilterHook;

unsigned int telnetFilter(void *priv, struct sk_buff *skb, const struct nf_hook_state *state);

int setUpFilter(void){
    printk(KERN_INFO "Registering a Telnet filter.\n");
    telnetFilterHook.hook = telnetFilter;
    telnetFilterHook.pf = PF_INET;
    telnetFilterHook.hooknum = NF_INET_POST_ROUTING;
    telnetFilterHook.priority = NF_IP_PRI_FIRST;

    //Register the hook
    nf_register_hook(&telnetFilterHook);
    return 0;
}

void removeFilter(void){
    printk(KERN_INFO "Telnet filter is being removed.\n");
    nf_unregister_hook(&telnetFilterHook);
}

module_init(setUpFilter)
module_exit(removeFilter)

MODULE_LICENSE("GPL")


// Filtering Packets

unsigned int tlenetFilter(void *priv, struct sk_buff *skb, const struct nf_hook_state *state)
{
    struct iphdr *iph;
    struct tcphdr *tcph;

    iph = ip_hdr(skb);
    tcph = (void *)iph + iph->ihl * 4;

    if (iph->protocol == IPPROTO_TCP && tcph->dest == htons(23)){
        printk(KERN_INFO "Dropping telnet packet to %d.%d.%d.%d\n",
               ((unsigned char *)&iph->daadr)[0],
               ((unsigned char *)&iph->daadr)[1],
               ((unsigned char *)&iph->daadr)[2],
               ((unsigned char *)&iph->daadr)[3]);
        return NF_DROP;
    }else {
        return NF_ACCEPT;
    }
}

// Ingress Filtering

int setUpFilter(void){
    printk(KERN_INFO "Registering a Telnet filter.\n");
    telnetFilterHook.hook = telnetFilter;
    // telnetFilterHook.hooknum = NF_INET_POST_ROUTING;
    telnetFilterHook.hooknum = NF_INET_LOCAL_IN;
    telentFilterHook.pf = PF_INET;
    telentFilterHook.priority = NF_IP_PRI_FIRST;

    // Register the hook.
    nf_register_hook(&telnetFilterHook);
    return 0
}