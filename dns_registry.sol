pragma solidity ^0.8.0;

contract BlockchainDNS {
    struct Record {
        string ip;
        address owner;
    }

    mapping(string => Record) private registry;

    function register(string memory domain, string memory ip) public {
        require(registry[domain].owner == address(0), "Domain exists");
        registry[domain] = Record(ip, msg.sender);
    }

    function resolve(string memory domain) public view returns (string memory) {
        require(registry[domain].owner != address(0), "Not found");
        return registry[domain].ip;
    }

    function update(string memory domain, string memory newIp) public {
        require(registry[domain].owner == msg.sender, "Unauthorized");
        registry[domain].ip = newIp;
    }
}
