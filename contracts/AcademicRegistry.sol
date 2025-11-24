// SPDX-License-Identifier: MIT
pragma solidity ^0.8.17;
import "@openzeppelin/contracts/access/Ownable.sol";

contract AcademicRegistry is Ownable {
    struct Record { bytes32 dataHash; uint256 timestamp; string meta; address issuer; }

    mapping(bytes32 => Record) public records; // recordId => Record
    event RecordAdded(bytes32 indexed recordId, address indexed issuer, string meta);

    // Add an academic record (e.g., grade hash, research artifact)
    function addRecord(bytes32 recordId, bytes32 dataHash, string calldata meta) external {
        require(records[recordId].timestamp == 0, "exists");
        records[recordId] = Record({ dataHash: dataHash, timestamp: block.timestamp, meta: meta, issuer: msg.sender });
        emit RecordAdded(recordId, msg.sender, meta);
    }

    // Verify: off-chain compute hash(data) and compare to stored dataHash
    function getRecord(bytes32 recordId) external view returns (Record memory) {
        return records[recordId];
    }
}
