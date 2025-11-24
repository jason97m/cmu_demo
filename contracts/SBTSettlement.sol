// SPDX-License-Identifier: MIT
pragma solidity ^0.8.17;

import "@openzeppelin/contracts/access/Ownable.sol";
interface ICMUToken { function transfer(address to, uint256 amount) external returns (bool); }

contract SBTSettlement is Ownable {
    ICMUToken public token;
    mapping(address => uint256) public vendorBalances;

    event SaleRecorded(address indexed vendor, uint256 amount, string sku);
    event VendorPaid(address indexed vendor, uint256 amount);

    constructor(address tokenAddress) {
        token = ICMUToken(tokenAddress);
    }

    // Called by POS gateway (or server) when sale happens
    function recordSale(address vendor, uint256 amount, string calldata sku) external {
        vendorBalances[vendor] += amount;
        emit SaleRecorded(vendor, amount, sku);
    }

    // Admin triggers payout (batchable)
    function payVendor(address vendor) external onlyOwner {
        uint256 amt = vendorBalances[vendor];
        require(amt > 0, "No balance");
        vendorBalances[vendor] = 0;
        require(token.transfer(vendor, amt), "transfer failed");
        emit VendorPaid(vendor, amt);
    }
}
