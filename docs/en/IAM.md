# Read-only API permissions

**English** · [한국어](../IAM.md)

The app never creates policies. The operator provides an existing API-signing profile and an authorized compartment/region. `read` includes inspect; "read-only account" must actually have each required permission. No instance metadata or userdata are persisted.

| API | Resource type / verb |
| --- | --- |
| GetTenancy | TENANCY_INSPECT for the tenancy name only |
| GetCompartment | inspect compartments (COMPARTMENT_INSPECT); selected compartment name only |
| ListVcns | inspect vcns |
| ListSubnets | inspect subnets |
| ListRouteTables | inspect route-tables |
| ListNetworkSecurityGroups | inspect network-security-groups |
| ListNatGateways | inspect nat-gateways |
| ListInternetGateways | inspect internet-gateways |
| ListServiceGateways | inspect service-gateways |
| ListDrgs | inspect drg-object (DRG_READ); inspect drgs includes it |
| ListDrgAttachments (attachment_type=ALL) | inspect drg-attachments (DRG_ATTACHMENT_READ); inspect drgs includes it |
| ListLocalPeeringGateways | inspect local-peering-gateways (LOCAL_PEERING_GATEWAY_READ) |
| ListRemotePeeringConnections | inspect remote-peering-connections (REMOTE_PEERING_CONNECTION_READ) |
| ListCpes | inspect cpes (CPE_READ) |
| ListIPSecConnections | inspect ipsec (IPSEC_CONNECTION_READ) |
| ListIPSecConnectionTunnels | inspect ipsec (IPSEC_CONNECTION_READ), selected connection only |
| ListVirtualCircuits | inspect virtual-circuits (VIRTUAL_CIRCUIT_READ) |
| ListCrossConnectGroups | inspect cross-connect-groups (CROSS_CONNECT_GROUP_READ) |
| ListCrossConnects | inspect cross-connects (CROSS_CONNECT_READ) |
| ListDbSystems | inspect db-systems (DB_SYSTEM_INSPECT) |
| ListDbNodes | inspect db-nodes (DB_NODE_INSPECT), with selected DB System filter |
| ListInstances | read instances (INSTANCE_READ), not only inspect |
| ListVnicAttachments | read vnic-attachments plus inspect instances |
| GetVnic | read vnics |
| ListPrivateIps | inspect private-ips |
| ListLoadBalancers | inspect load-balancers |
| GetLoadBalancer | read load-balancers; allowlisted listener protocol/port/default backend set only |
| ListBackendSets, ListBackends | read load-balancers for backend details |
| SearchResources | visibility follows permissions of the searched resource types; results are not a completeness guarantee |

404 can mean not found or hidden by authorization; coverage labels it `not_found_or_not_authorized`, not success with zero records. The source region/compartment/service/API is recorded for every call; raw error messages are discarded.

Authoritative references (verify against tenancy policies before use):
- https://docs.oracle.com/en-us/iaas/Content/Identity/Reference/corepolicyreference.htm
- https://docs.oracle.com/en-us/iaas/Content/Identity/Reference/lbpolicyreference.htm
- https://docs.oracle.com/en-us/iaas/Content/Identity/Reference/iampolicyreference.htm
- https://docs.oracle.com/en-us/iaas/Content/Identity/policyreference/iampolicyreference.htm
- https://docs.oracle.com/en-us/iaas/Content/Search/Concepts/queryoverview.htm
- https://docs.oracle.com/en/cloud/paas/base-database/guide/policy-details.html
- https://docs.oracle.com/en/engineered-systems/exadata-database-exascale/exdxs/exadb-xs-policy-details.html (shared ListDbNodes permission table)

Base DB network addresses reuse GetVnic/ListPrivateIps permissions above. The
collector never connects to a database or reads passwords, wallets, SSH keys or
connection strings. IAM policies are not created or modified.

IPSec collection deliberately does not call GetIPSecConnectionTunnelSharedSecret,
GetIPSecConnectionDeviceConfig or any CPE/device template/configuration API.
`inspect cpes` covers ListCpes; `inspect ipsec` covers the connection and
tunnel List operations;
`read ipsec` additionally grants device-config/secret access and is
not required by this feature. No tunnel BGP authentication fields are retained.
See the [Oracle core verb/resource permission table](https://docs.oracle.com/en-us/iaas/Content/Identity/policyreference/corepolicyreference_topic-Details_for_Verb__ResourceType_Combinations.htm).

FastConnect metadata uses only the three List APIs above. No LOA, device config,
MACsec secret or BGP-key API is called. ListVirtualCircuits can include a
CrossConnectMapping.bgp_md5_auth_key: the collector explicitly excludes it and
never serializes raw SDK objects. Provider keys/account IDs, customer-reference
fields, tags and MACsec properties are also omitted. State metadata does not
verify BGP route exchange or application reachability. Permissions follow the
[Oracle core policy table](https://docs.oracle.com/en-us/iaas/Content/Identity/policyreference/corepolicyreference_topic-Details_for_Verb__ResourceType_Combinations.htm).

<a name="확장-db-서비스-권한"></a>
## Extended database service permissions

Use the existing region/compartment filters and a read-only profile. A denied database listing leaves other collection calls available. Coverage distinguishes empty results, 403, 404 and other failures. `coverage.request_scope` preserves the DB System, cluster and infrastructure request filter as applicable. `GetPrivateIp` is limited to observed network references. Existing VNIC and private-IP permissions apply to network details. Collection excludes SQL access, wallets, SSH credentials, connection strings, MySQL Channels and device configuration.

| API | Required permission or scope |
| --- | --- |
| MySQL ListDbSystems | MYSQL_INSTANCE_INSPECT |
| MySQL GetDbSystem | MYSQL_INSTANCE_READ; retain the listed system if detail fails. Subnet and NSG remain unresolved |
| ListAutonomousDatabases | AUTONOMOUS_DATABASE_INSPECT |
| ListAutonomousContainerDatabases | AUTONOMOUS_CONTAINER_DATABASE_INSPECT |
| ListAutonomousExadataInfrastructures | AUTONOMOUS_EXADATA_INFRASTRUCTURE_INSPECT |
| ListAutonomousVmClusters | AUTONOMOUS_VM_CLUSTER_INSPECT |
| ListCloudAutonomousVmClusters | CLOUD_AUTONOMOUS_VM_CLUSTER_INSPECT |
| ListExadataInfrastructures, ListVmClusterNetworks | EXADATA_INFRASTRUCTURE_INSPECT; network inherits the parent infrastructure permission |
| ListVmClusters | VM_CLUSTER_INSPECT |
| ListCloudExadataInfrastructures | CLOUD_EXADATA_INFRASTRUCTURE_INSPECT |
| ListCloudVmClusters | CLOUD_VM_CLUSTER_INSPECT |
| ListExascaleDbStorageVaults | EXASCALE_DB_STORAGE_VAULT_INSPECT |
| ListExadbVmClusters | EXADB_VM_CLUSTER_INSPECT |
| ListDbNodes | DB_NODE_INSPECT; selected system or VM cluster ID filter |
| GetPrivateIp | PRIVATE_IP_READ; observed SCAN Private IP ID only |

- [Reference](https://docs.oracle.com/en-us/iaas/mysql-database/doc/api-operations.html)
- [Autonomous Dedicated IAM](https://docs.oracle.com/en/cloud/paas/autonomous-database/dedicated/adbaa/iam-policies-for-autonomous-ai-database-on-dedicated-exadata.html)
- [ExaCC policy](https://docs.oracle.com/en-us/iaas/exadata/doc/ecc-policy-details.html)
- [ExaCI policy](https://docs.oracle.com/en/engineered-systems/exadata-cloud-service/ecscm/ecs-policy-details.html)
- [Exascale policy](https://docs.oracle.com/en-us/iaas/exadb-xs/doc/exadb-xs-policy-details.html)

## Network Load Balancer

NLB and backend requests are scoped to selected compartments and already identified resources. OCID-only registrations can use the read-only lookups below, with returned identity, compartment and subnet checks. Registrations with an IP use the normal backend rules. The collector omits health, credential and write APIs and leaves the user's IAM policies intact.

| API | Required permission | IAM verb/resource |
| --- | --- | --- |
| ListNetworkLoadBalancers | NETWORK_LOAD_BALANCER_INSPECT | inspect network-load-balancers |
| ListListeners, ListBackendSets, ListBackends | NETWORK_LOAD_BALANCER_READ | read network-load-balancers |

- [Oracle NLB IAM permissions](https://docs.oracle.com/en-us/iaas/Content/Identity/Reference/nlbpolicyreference.htm)

## Regional WAF

The selected `ListWebAppFirewalls` summaries supply the protected LB ID. `GetWebAppFirewall`, policy rules and log permissions are unnecessary for this collector. Regional WAF and Edge WAAS have separate permissions.

| API | Required permission | IAM verb/resource |
| --- | --- | --- |
| ListWebAppFirewalls | WEB_APP_FIREWALL_INSPECT | inspect web-app-firewall |

- [Oracle WAF IAM permissions](https://docs.oracle.com/en-us/iaas/Content/Identity/Reference/wafpolicyreference_topic-Details_for_WAF_Policies.htm)

## Edge WAF / WAAS

Detail reads use the WAAS policy IDs returned by the scoped listing. `DELETED` list entries skip detail retrieval. The collector retains the selected origin metadata and omits policy bodies, credentials, headers, logs, certificate and rule-specific APIs.

| API | Required permission | IAM verb/resource |
| --- | --- | --- |
| ListWaasPolicies | WAAS_POLICY_INSPECT | inspect waas-policy |
| GetWaasPolicy | WAAS_POLICY_READ | read waas-policy |

- [Oracle Edge policy IAM](https://docs.oracle.com/en-us/iaas/Content/Identity/Reference/wafpolicyreference_topic-Details_for_Edge_Policies.htm)

<a name="oci-cache--oci-database-with-postgresql--search-with-opensearch"></a>
## OCI Cache, PostgreSQL and OpenSearch

The OpenSearch policy reference may show historical Elasticsearch operation names. The collector calls the current OpenSearch SDK methods, records denials and uses the existing read-only network permissions for network metadata. User/token, SQL, index/document and write access are outside scope. Connection responses are reduced to observed addresses.

| SDK API | Required permission | IAM verb/resource |
| --- | --- | --- |
| ListRedisClusters | REDIS_CLUSTER_INSPECT | inspect redis-clusters |
| GetRedisCluster | REDIS_CLUSTER_READ | read redis-clusters |
| PostgreSQL ListDbSystems | POSTGRES_DB_SYSTEM_INSPECT | inspect postgres-db-systems |
| PostgreSQL GetDbSystem, GetConnectionDetails | POSTGRES_DB_SYSTEM_READ | read postgres-db-systems |
| ListOpensearchClusters, GetOpensearchCluster | OPENSEARCH_CLUSTER_INSPECT (the Oracle public table uses the List/GetElasticsearchCluster names) | inspect opensearch-clusters |

- [OCI Cache IAM](https://docs.oracle.com/en-us/iaas/Content/ocicache/permissions.htm)
- [PostgreSQL IAM](https://docs.oracle.com/en-us/iaas/Content/postgresql/policies.htm)
- [OpenSearch IAM](https://docs.oracle.com/en-us/iaas/Content/search-opensearch/Concepts/ocisearchpermissions.htm)

## Oracle NoSQL Database Cloud Service

The collector takes table identity, name, compartment and lifecycle from `ListTables`. Table detail, rows, queries, usage, replication and index calls are outside scope. There is no need for a `nosql-rows` grant.

| API | Required permission | IAM verb/resource |
| --- | --- | --- |
| ListTables | NOSQL_TABLE_INSPECT | inspect nosql-tables |

- [Oracle NoSQL policy reference](https://docs.oracle.com/en/cloud/paas/nosql-cloud/odsql/)

<a name="object-storage--container-registry--devops-metadata"></a>
## Object Storage, Container Registry and DevOps metadata

The authenticated caller's namespace supports scoped bucket listings. `GetBucket` only adds the observed bucket OCID. Failing it preserves the listing identity. Collection stores repository and DevOps project membership metadata. It excludes object contents, images, code, pipeline variables, execution records and logs.

| Service / API | Minimum permission | Resource verb |
| --- | --- | --- |
| Object Storage GetNamespace | No additional IAM permission for caller namespace | Authenticated caller; no compartment_id parameter |
| Object Storage ListBuckets | BUCKET_INSPECT | inspect buckets in selected compartment |
| Object Storage GetBucket (OCID only) | BUCKET_READ | read buckets in selected compartment |
| Registry ListContainerRepositories | REPOSITORY_INSPECT | inspect repos in selected compartment |
| DevOps ListProjects | DEVOPS_PROJECT_INSPECT | inspect devops-project |
| DevOps ListRepositories | DEVOPS_REPOSITORY_INSPECT | inspect devops-repository |
| DevOps ListBuildPipelines | DEVOPS_BUILD_PIPELINE_INSPECT | inspect devops-build-pipeline |
| DevOps ListDeployPipelines | DEVOPS_DEPLOY_PIPELINE_INSPECT | inspect devops-deploy-pipeline |
| DevOps ListDeployEnvironments | DEVOPS_DEPLOY_ENVIRONMENT_INSPECT | inspect devops-deploy-environment |

- [Object Storage IAM](https://docs.oracle.com/en-us/iaas/Content/Identity/Reference/objectstoragepolicyreference.htm)
- [Registry IAM](https://docs.oracle.com/en-us/iaas/Content/Identity/policyreference/registrypolicyreference.htm)
- [DevOps IAM](https://docs.oracle.com/en-us/iaas/Content/devops/using/devops_iampolicies.htm)

## OCI GoldenGate (OCIGG)

List and detail access is confined to the selected compartment and observed deployment IDs. The collector retains observed endpoint/subnet and allowlisted metadata. Detail failure leaves the listing data intact. Replication internals, connections, credentials and data are outside scope.

| API | Minimum permission | Resource verb |
| --- | --- | --- |
| ListDeployments | GOLDENGATE_DEPLOYMENT_INSPECT | inspect goldengate-deployments in selected compartment |
| GetDeployment | GOLDENGATE_DEPLOYMENT_READ | read goldengate-deployments in selected compartment |

- [Oracle GoldenGate IAM](https://docs.oracle.com/en/cloud/paas/goldengate-service/ocigg/oracle-cloud-infrastructure-goldengate-policies.html)
- [DeploymentSummary fields](https://docs.oracle.com/en-us/iaas/tools/python/latest/api/golden_gate/models/oci.golden_gate.models.DeploymentSummary.html)

<a name="file-storage--api-gateway--oci-functions"></a>
## File Storage, API Gateway and OCI Functions

Read file systems and mount targets by availability domain, then their observed IP and IPv6 endpoint references. Exports are metadata and are listed independently. Functions are listed under observed applications. Gateway and deployment reads use scoped listed IDs. HTTP targets are reduced to host and port. File data, export paths/options, function or application secrets and HTTP credentials, paths, headers or policies are known exclusions.

| API | Minimum permission | IAM verb/resource |
| --- | --- | --- |
| ListAvailabilityDomains | COMPARTMENT_INSPECT | inspect compartments (selected compartment request scope) |
| ListFileSystems | FILE_SYSTEM_INSPECT | inspect file-systems |
| ListMountTargets | MOUNT_TARGET_INSPECT | inspect mount-targets |
| ListExports | EXPORT_SET_READ | read export-sets |
| GetPrivateIp (only Mount Target references) | PRIVATE_IP_READ | inspect private-ips |
| GetIpv6 (only Mount Target references) | IPV6_READ | read ipv6s |
| ListApplications | FN_APP_LIST | inspect fn-app |
| ListFunctions (application_id scoped) | FN_FUNCTION_LIST | inspect fn-function |
| ListGateways | API_GATEWAY_LIST | inspect api-gateways |
| GetGateway | API_GATEWAY_READ | read api-gateways |
| ListDeployments | API_DEPLOYMENT_LIST | inspect api-deployments |
| GetDeployment | API_DEPLOYMENT_READ and API_GATEWAY_READ | read api-deployments AND read api-gateways |

- [File Storage IAM](https://docs.oracle.com/en-us/iaas/Content/Identity/policyreference/filestoragepolicyreference.htm)
- [Functions IAM](https://docs.oracle.com/en-us/iaas/Content/Identity/policyreference/functionspolicyreference.htm)
- [API Gateway IAM](https://docs.oracle.com/en-us/iaas/Content/Identity/Reference/apigatewaypolicyreference.htm)
- [Networking verbs](https://docs.oracle.com/en-us/iaas/Content/Identity/policyreference/corepolicyreference_topic-Details_for_Verb__ResourceType_Combinations.htm)
- [IAM discovery permissions](https://docs.oracle.com/en-us/iaas/Content/Identity/policyreference/iampolicyreference.htm)

<a name="nlb-백엔드-보완-조회"></a>
### Additional NLB backend lookups

The additional lookups apply to exact registered OCIDs without a provided IP. `ListVnicAttachments` uses compartment and exact VNIC scope. A 404 remains `not_found_or_not_authorized`. Supplemental API failures do not block independently evidenced IP matching. Backend health is not queried.

| API | IAM verb/resource | Purpose |
| --- | --- | --- |
| GetPrivateIp | inspect private-ips (PRIVATE_IP_READ) | observed Private IP referenced by Backend.target_id |
| GetVnic | read vnics | confirmed PrivateIp.vnic_id only |
| ListVnicAttachments | same read access to vnic-attachments and instances as normal collection | selected compartment_id and exact vnic_id filter |
| GetInstance | read instances (INSTANCE_READ) | explicit Instance OCID or confirmed Attachment.instance_id only |

- [Core API permissions](https://docs.oracle.com/en-us/iaas/Content/Identity/policyreference/corepolicyreference_topic-Permissions_Required_for_Each_API_Operation.htm)

<a name="kubernetes-engineoke-네트워크"></a>
## Kubernetes Engine (OKE) networking

Cluster and Node Pool List/Get operations follow selected compartment and known cluster IDs. Coverage distinguishes authorization failure, zero results, failed detail and API scope conflicts. Bounded retry allows up to three attempts or 30 seconds. Existing VCN/subnet/Compute read permissions still apply. Exclude kubeconfig creation, Kubernetes API calls, credentials, OIDC details, SSH configuration and write actions.

| API | Minimum IAM permission | verb/resource |
| --- | --- | --- |
| ListClusters | CLUSTER_INSPECT | inspect clusters |
| GetCluster | CLUSTER_READ | read clusters |
| ListNodePools | CLUSTER_NODE_POOL_INSPECT | inspect cluster-node-pools |
| GetNodePool | CLUSTER_NODE_POOL_READ | read cluster-node-pools |

- [Oracle OKE IAM](https://docs.oracle.com/en-us/iaas/Content/Identity/Reference/contengpolicyreference.htm)
- [Cluster API](https://docs.oracle.com/en-us/iaas/tools/python/latest/api/container_engine/models/oci.container_engine.models.Cluster.html)
- [Reference](https://docs.oracle.com/en-us/iaas/tools/python/latest/api/container_engine/models/oci.container_engine.models.OciVcnIpNativeNodePoolPodNetworkOptionDetails.html)

<a name="복수-리전-실행"></a>
## Multi-region collection

Repeat `--region` to collect the explicitly selected region and compartment combinations with the same read-only List/Get permissions. Coverage preserves region, compartment, service and API for each result. No new IAM write permission is required.
