---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 269
  human_in_the_loop: 9
  name: Instaclustr Agentic Access
  operation_count: 539
  slug: instaclustr-agentic-access
  summary_line: 539 operations · 269 acting · 9 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: The Account Cluster List V2 API from Instaclustr — 1 operation(s) for account cluster list v2.
  name: Instaclustr Account Cluster List V2 API
  phrasing_intents:
  - id: listActiveClustersV2
    intent: List active cluster IDs
    question: Which of my clusters are currently active?
  phrasing_ops: 1
  slug: instaclustr-account-cluster-list-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: The Apache Cassandra Provisioning V2 API from Instaclustr — 10 operation(s) for apache cassandra provisioning v2.
  name: Instaclustr Apache Cassandra Provisioning V2 API
  phrasing_intents:
  - id: listCassandraClusterBackupsV2
    intent: List recent backup and restore events for a cluster
    question: Which nodes in my cluster have had backups or restores in the last 7 days?
  - id: getClusterManagementV2DataSourcesApplicationsCassandraClustersV2ByClusterIdPrivateServiceConnectRackInfoV2
    intent: Get Private Service Connect rack info for a cluster
    question: How do I find the Private Service Connect rack information for a GCP cluster?
  - id: getClusterManagementV2DataSourcesApplicationsCassandraCompatibleNodeSizesV2
    intent: List node sizes compatible with a Cassandra version
    question: Which node sizes work with a given Cassandra version?
  - id: getClusterManagementV2DataSourcesApplicationsCassandraCompatibleVersionsV2ByVersion
    intent: List versions compatible with a Cassandra version
    question: Which addon versions are compatible with a specific Cassandra version?
  - id: getClusterManagementV2DataSourcesApplicationsCassandraVersionsV2
    intent: List available Cassandra versions
    question: What versions of Cassandra can I provision?
  - id: getClusterManagementV2OperationsApplicationsCassandraClustersV2ByClusterIdCertificateV2
    intent: Download a cluster's X.509 CA certificates
    question: Where do I get the X.509 certificate authority certificates for a cluster?
  - id: postClusterManagementV2OperationsApplicationsCassandraClustersV2ByClusterIdTriggerBackupV2
    intent: Trigger a manual backup of a cluster
    question: How do I kick off a backup of my Cassandra cluster on demand?
  - id: postClusterManagementV2OperationsApplicationsCassandraRestoreV2
    intent: Restore a Cassandra cluster from a backup
    question: How do I restore a Cassandra cluster to a point in time?
  phrasing_ops: 12
  slug: instaclustr-apache-cassandra-provisioning-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: The Apache Kafka ACL V2 API from Instaclustr — 4 operation(s) for apache kafka acl v2.
  name: Instaclustr Apache Kafka ACL V2 API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesKafkaClusterByClusterIdAclsV2
    intent: List all ACLs in a Kafka cluster
    question: What ACLs are set on my Kafka cluster?
  - id: getClusterManagementV2DataSourcesKafkaClusterByClusterIdAclsV2Search
    intent: Search ACLs in a Kafka cluster
    question: Which users can read a particular topic in my Kafka cluster?
  - id: postClusterManagementV2ResourcesApplicationsKafkaAclsV2
    intent: Create Kafka ACLs for a principal
    question: How do I grant a user read access to a topic in Instaclustr Kafka?
  - id: getClusterManagementV2ResourcesApplicationsKafkaAclsV2ByKafkaAclId
    intent: Get a principal's Kafka ACLs
    question: What ACLs does a specific principal have?
  - id: putClusterManagementV2ResourcesApplicationsKafkaAclsV2ByKafkaAclId
    intent: Update a principal's Kafka ACLs
    question: How do I change the ACLs for a user in Instaclustr Kafka?
  - id: deleteClusterManagementV2ResourcesApplicationsKafkaAclsV2ByKafkaAclId
    intent: Delete a principal's Kafka ACLs
    question: How do I revoke all access for a user in Kafka?
  phrasing_ops: 6
  slug: instaclustr-apache-kafka-acl-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: The Apache Kafka ACL V3 API from Instaclustr — 2 operation(s) for apache kafka acl v3.
  name: Instaclustr Apache Kafka ACL V3 API
  phrasing_intents:
  - id: postClusterManagementV2ResourcesApplicationsKafkaAclsV3
    intent: Create a Kafka ACL list for a principal
    question: How do I grant a principal access to topics and groups on a Kafka cluster?
  - id: getClusterManagementV2ResourcesApplicationsKafkaAclsV3ByKafkaAclId
    intent: Get a Kafka ACL list for a principal
    question: What ACLs are granted to a principal on my Kafka cluster?
  - id: putClusterManagementV2ResourcesApplicationsKafkaAclsV3ByKafkaAclId
    intent: Update a Kafka ACL list for a principal
    question: How do I change the ACLs granted to a principal?
  - id: deleteClusterManagementV2ResourcesApplicationsKafkaAclsV3ByKafkaAclId
    intent: Delete a Kafka ACL list for a principal
    question: How do I revoke all ACLs granted to a principal?
  phrasing_ops: 4
  slug: instaclustr-apache-kafka-acl-v3-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to Apache Kafka Connect Mirror.
  name: Instaclustr Apache Kafka Connect Mirror V2 API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesKafkaConnectClusterByClusterIdMirrorsV2
    intent: List Kafka Connect mirrors
    question: Which Kafka Connect mirrors are running on my cluster?
  - id: postClusterManagementV2ResourcesApplicationsKafkaConnectMirrorsV2
    intent: Create a Kafka Connect mirror
    question: How do I mirror topics from one Kafka cluster into a Kafka Connect cluster?
  - id: getClusterManagementV2ResourcesApplicationsKafkaConnectMirrorsV2ByMirrorId
    intent: Get a Kafka Connect mirror
    question: What topics and status does a specific Kafka Connect mirror have?
  - id: putClusterManagementV2ResourcesApplicationsKafkaConnectMirrorsV2ByMirrorId
    intent: Update a Kafka Connect mirror
    question: How do I change the out-of-sync latency threshold on a mirror?
  - id: deleteClusterManagementV2ResourcesApplicationsKafkaConnectMirrorsV2ByMirrorId
    intent: Delete a Kafka Connect mirror
    question: How do I remove a Kafka Connect mirror?
  phrasing_ops: 5
  slug: instaclustr-apache-kafka-connect-mirror-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: The Apache Kafka Connect Provisioning V2 API from Instaclustr — 6 operation(s) for apache kafka connect provisioning v2.
  name: Instaclustr Apache Kafka Connect Provisioning V2 API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesApplicationsKafkaConnectCompatibleNodeSizesV2
    intent: List node sizes compatible with Kafka Connect
    question: Which node sizes can I use for a Kafka Connect cluster?
  - id: getClusterManagementV2DataSourcesApplicationsKafkaConnectVersionsV2
    intent: List Kafka Connect versions
    question: Which versions of Kafka Connect are available?
  - id: getClusterManagementV2OperationsApplicationsKafkaConnectClustersV2ByClusterIdCertificateV2
    intent: Download Kafka Connect cluster certificates
    question: How do I download the X.509 certificate authority for a Kafka Connect cluster?
  - id: putClusterManagementV2OperationsApplicationsKafkaConnectClustersV2ByClusterIdSyncCustomKafkaConnectorsV2
    intent: Sync custom connectors on a Kafka Connect cluster
    question: How do I reload the custom connectors on a Kafka Connect cluster?
  - id: postClusterManagementV2ResourcesApplicationsKafkaConnectClustersV2
    intent: Create a Kafka Connect cluster
    question: How do I create a Kafka Connect cluster to read from a target Kafka cluster?
  - id: getClusterManagementV2ResourcesApplicationsKafkaConnectClustersV2ByClusterId
    intent: Get a Kafka Connect cluster
    question: What are the details of my Kafka Connect cluster?
  - id: putClusterManagementV2ResourcesApplicationsKafkaConnectClustersV2ByClusterId
    intent: Update a Kafka Connect cluster
    question: How do I change the description or custom connectors of a Kafka Connect cluster?
  - id: deleteClusterManagementV2ResourcesApplicationsKafkaConnectClustersV2ByClusterId
    intent: Delete a Kafka Connect cluster
    question: How do I delete a Kafka Connect cluster?
  phrasing_ops: 8
  slug: instaclustr-apache-kafka-connect-provisioning-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: The Apache Kafka Provisioning V2 API from Instaclustr — 6 operation(s) for apache kafka provisioning v2.
  name: Instaclustr Apache Kafka Provisioning V2 API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesApplicationsKafkaCompatibleNodeSizesV2
    intent: List node sizes compatible with Kafka
    question: Which cluster sizes can I provision for a Kafka cluster?
  - id: getClusterManagementV2DataSourcesApplicationsKafkaCompatibleVersionsV2ByVersion
    intent: List versions compatible with a Kafka version
    question: Which Karapace and Schema Registry versions work with Kafka 3.9.2?
  - id: getClusterManagementV2DataSourcesApplicationsKafkaVersionsV2
    intent: List Kafka versions available for clusters
    question: Which Kafka versions can I provision a cluster with?
  - id: getClusterManagementV2OperationsApplicationsKafkaClustersV2ByClusterIdCertificateV2
    intent: Download a Kafka cluster's CA certificates
    question: How do I download the X.509 CA certificates for a Kafka cluster?
  - id: postClusterManagementV2ResourcesApplicationsKafkaClustersV2
    intent: Create a Kafka cluster
    question: How do I create a Kafka cluster with Schema Registry and a default replication factor?
  - id: getClusterManagementV2ResourcesApplicationsKafkaClustersV2ByClusterId
    intent: Get Kafka cluster details
    question: What are the details of a Kafka cluster I provisioned?
  - id: putClusterManagementV2ResourcesApplicationsKafkaClustersV2ByClusterId
    intent: Update a Kafka cluster
    question: How do I change the data centres or replication factor of an existing Kafka cluster?
  - id: deleteClusterManagementV2ResourcesApplicationsKafkaClustersV2ByClusterId
    intent: Delete a Kafka cluster
    question: How do I delete an active Kafka cluster?
  phrasing_ops: 8
  slug: instaclustr-apache-kafka-provisioning-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations relating to the Apache Kafka Rest Proxy user.
  name: Instaclustr Apache Kafka Provisioning V3 API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesKafkaClusterByClusterIdClientTelemetrySubscriptions
    intent: List client telemetry subscriptions on a Kafka cluster
    question: Which Kafka clients have telemetry subscriptions on my cluster?
  - id: postClusterManagementV2ResourcesApplicationsKafkaClientTelemetrySubscriptions
    intent: Subscribe Kafka clients to telemetry
    question: How do I collect telemetry from specific Kafka clients?
  - id: getClusterManagementV2ResourcesApplicationsKafkaClientTelemetrySubscriptionsByKafkaClientTelemetrySubscriptionId
    intent: Get a Kafka client telemetry subscription
    question: What clients and metrics does a Kafka telemetry subscription cover?
  - id: putClusterManagementV2ResourcesApplicationsKafkaClientTelemetrySubscriptionsByKafkaClientTelemetrySubscriptionId
    intent: Update a Kafka client telemetry subscription
    question: Can I change the clients or metrics covered by an existing telemetry subscription?
  - id: deleteClusterManagementV2ResourcesApplicationsKafkaClientTelemetrySubscriptionsByKafkaClientTelemetrySubscriptionId
    intent: Delete a Kafka client telemetry subscription
    question: How do I stop telemetry collection for a Kafka client?
  - id: postClusterManagementV2ResourcesApplicationsKafkaClustersV3
    intent: Create a Kafka cluster
    question: How do I provision a new Kafka cluster with a given version?
  - id: getKafkaClusterV3
    intent: Get a Kafka cluster's details
    question: What are the details of a Kafka cluster I provisioned?
  - id: putClusterManagementV2ResourcesApplicationsKafkaClustersV3ByClusterId
    intent: Update a Kafka cluster
    question: Can I change the data centres or replication factor of an existing Kafka cluster?
  phrasing_ops: 9
  slug: instaclustr-apache-kafka-provisioning-v3-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations relating to the Apache Kafka Rest Proxy user.
  name: Instaclustr Apache Kafka Rest Proxy User API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesKafkaRestProxyClusterByClusterIdKafkaRestProxyUsersV2
    intent: List Kafka Rest Proxy users
    question: Who are the Kafka Rest Proxy users on my cluster?
  - id: putClusterManagementV2OperationsApplicationsKafkaRestProxyClustersV2ByClusterIdUsersV2ByUserNameChangePasswordV2
    intent: Change a Kafka Rest Proxy user's password
    question: How do I reset a Kafka Rest Proxy user's password?
  phrasing_ops: 2
  slug: instaclustr-apache-kafka-rest-proxy-user-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations relating to the Apache Schema Registry user.
  name: Instaclustr Apache Kafka Schema Registry User API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesKafkaSchemaRegistryClusterByClusterIdKafkaSchemaRegistryUsersV2
    intent: List Kafka Schema Registry users
    question: Who are the users of a Kafka Schema Registry cluster?
  - id: putClusterManagementV2OperationsApplicationsKafkaSchemaRegistryClustersV2ByClusterIdUsersV2ByUserNameChangePasswordV2
    intent: Change a Kafka Schema Registry user's password
    question: How do I reset a Kafka Schema Registry user's password?
  phrasing_ops: 2
  slug: instaclustr-apache-kafka-schema-registry-user-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: The Apache Kafka Tiered Storage API from Instaclustr — 4 operation(s) for apache kafka tiered storage.
  name: Instaclustr Apache Kafka Tiered Storage API
  phrasing_intents:
  - id: getClusterManagementV2OperationsApplicationsKafkaTieredStorageValidateClusterConfigurationByClusterId
    intent: Validate a cluster's tiered storage configuration
    question: Is my Kafka cluster's tiered storage configuration valid?
  - id: getClusterManagementV2OperationsApplicationsKafkaTieredStorageValidateRemoteStorageConfigurationByClusterId
    intent: Validate remote storage for tiered storage
    question: Is my remote storage setup valid for tiered storage?
  - id: postClusterManagementV2OperationsApplicationsKafkaTieredStorageValidateTopicsConfigurationByClusterId
    intent: Validate topics for tiered storage
    question: Which topics are valid for tiered storage?
  - id: postClusterManagementV2OperationsApplicationsKafkaTieredStorageValidateByClusterId
    intent: Validate tiered storage across a cluster
    question: Can I validate tiered storage for every topic on a cluster at once?
  phrasing_ops: 4
  slug: instaclustr-apache-kafka-tiered-storage-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: The Apache Kafka Topic V2 API from Instaclustr — 4 operation(s) for apache kafka topic v2.
  name: Instaclustr Apache Kafka Topic V2 API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesKafkaClusterByClusterIdTopicsV2
    intent: List Kafka topics in a cluster
    question: Which Kafka topics exist on my cluster?
  - id: putClusterManagementV2OperationsApplicationsKafkaTopicsV2ByKafkaTopicIdModifyConfigsV2
    intent: Modify Kafka topic configs via the v2 operation
    question: Can I change a topic's retention or cleanup policy through the v2 operation?
  - id: postClusterManagementV2ResourcesApplicationsKafkaTopicsV2
    intent: Create a Kafka topic
    question: How do I create a new Kafka topic on my cluster?
  - id: getClusterManagementV2ResourcesApplicationsKafkaTopicsV2ByKafkaTopicId
    intent: Get Kafka topic details
    question: What are the current configs of a Kafka topic?
  - id: putClusterManagementV2ResourcesApplicationsKafkaTopicsV2ByKafkaTopicId
    intent: Update Kafka topic configs
    question: Can I change a topic's retention or cleanup policy?
  - id: deleteClusterManagementV2ResourcesApplicationsKafkaTopicsV2ByKafkaTopicId
    intent: Delete a Kafka topic
    question: How do I delete a Kafka topic?
  phrasing_ops: 6
  slug: instaclustr-apache-kafka-topic-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: The Apache Kafka Topic V3 API from Instaclustr — 2 operation(s) for apache kafka topic v3.
  name: Instaclustr Apache Kafka Topic V3 API
  phrasing_intents:
  - id: postClusterManagementV2ResourcesApplicationsKafkaTopicsV3
    intent: Create a Kafka topic
    question: How do I create a new topic on a Kafka cluster?
  - id: getClusterManagementV2ResourcesApplicationsKafkaTopicsV3ByKafkaTopicId
    intent: Get a Kafka topic's details
    question: What are the configs of a Kafka topic?
  - id: putClusterManagementV2ResourcesApplicationsKafkaTopicsV3ByKafkaTopicId
    intent: Update a Kafka topic's configs
    question: How do I change the retention or cleanup settings of an existing topic?
  - id: deleteClusterManagementV2ResourcesApplicationsKafkaTopicsV3ByKafkaTopicId
    intent: Delete a Kafka topic (v3)
    question: How do I delete a Kafka topic via the v3 API?
  phrasing_ops: 4
  slug: instaclustr-apache-kafka-topic-v3-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: The Apache Kafka User API from Instaclustr — 14 operation(s) for apache kafka user.
  name: Instaclustr Apache Kafka User API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesKafkaClusterByClusterIdUsersV2
    intent: List Kafka users on a cluster
    question: Which Kafka users exist on my cluster?
  - id: getClusterManagementV2DataSourcesKafkaUsersByKafkaUserIdCertificatesV2
    intent: List a Kafka user's client certificates
    question: What client certificates does a Kafka user have?
  - id: postClusterManagementV2OperationsApplicationsKafkaUserCertificatesRenewV2
    intent: Renew a Kafka user's client certificate
    question: Can I renew a Kafka user's expired client certificate?
  - id: getClusterManagementV2OperationsApplicationsKafkaUserCertificatesByCertificateIdDownloadV2
    intent: Download a Kafka user's client certificate
    question: Can I download the client certificate a Kafka user holds?
  - id: postClusterManagementV2ResourcesApplicationsKafkaUserCertificatesV2
    intent: Create a Kafka user's client certificate
    question: How do I issue a client certificate for a Kafka user?
  - id: getClusterManagementV2ResourcesApplicationsKafkaUserCertificatesV2ByCertificateId
    intent: Get a Kafka user certificate
    question: What are the details of a Kafka user's client certificate?
  - id: deleteClusterManagementV2ResourcesApplicationsKafkaUserCertificatesV2ByCertificateId
    intent: Delete a Kafka user's client certificate
    question: Can I revoke a Kafka user's client certificate?
  - id: postClusterManagementV2ResourcesApplicationsKafkaUsersV5
    intent: Create a Kafka user (v5)
    question: How do I create a Kafka user with a password and SASL mechanism?
  phrasing_ops: 23
  slug: instaclustr-apache-kafka-user-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: The Apache Zookeeper Provisioning V2 API from Instaclustr — 5 operation(s) for apache zookeeper provisioning v2.
  name: Instaclustr Apache Zookeeper Provisioning V2 API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesApplicationsZookeeperCompatibleNodeSizesV2
    intent: List Zookeeper node sizes
    question: Which node sizes are compatible with my Zookeeper cluster?
  - id: getClusterManagementV2DataSourcesApplicationsZookeeperVersionsV2
    intent: List Zookeeper versions
    question: Which Apache Zookeeper versions are available?
  - id: getClusterManagementV2OperationsApplicationsZookeeperClustersV2ByClusterIdCertificateV2
    intent: Download a Zookeeper cluster certificate
    question: How do I download the X.509 CA certificate for my Zookeeper cluster?
  - id: postClusterManagementV2ResourcesApplicationsZookeeperClustersV2
    intent: Create a Zookeeper cluster
    question: How do I provision a Zookeeper cluster?
  - id: getClusterManagementV2ResourcesApplicationsZookeeperClustersV2ByClusterId
    intent: Get a Zookeeper cluster
    question: What are the details of my Zookeeper cluster?
  - id: deleteClusterManagementV2ResourcesApplicationsZookeeperClustersV2ByClusterId
    intent: Delete a Zookeeper cluster
    question: How do I delete a Zookeeper cluster?
  phrasing_ops: 6
  slug: instaclustr-apache-zookeeper-provisioning-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: The AWS Encryption Key V2 API from Instaclustr — 4 operation(s) for aws encryption key v2.
  name: Instaclustr AWS Encryption Key V2 API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesProvidersAwsEncryptionKeysV2
    intent: List AWS KMS encryption keys
    question: Which AWS KMS keys are available for encryption?
  - id: getClusterManagementV2OperationsProvidersAwsEncryptionKeysV2ByEncryptionKeyIdValidateV2
    intent: Validate an AWS encryption key
    question: Is a given AWS KMS key valid?
  - id: postClusterManagementV2ResourcesProvidersAwsEncryptionKeysV2
    intent: Add an AWS KMS encryption key
    question: How do I add an AWS KMS key for encryption?
  - id: getClusterManagementV2ResourcesProvidersAwsEncryptionKeysV2ByEncryptionKeyId
    intent: Get an AWS encryption key
    question: What are the details of one AWS KMS key?
  - id: deleteClusterManagementV2ResourcesProvidersAwsEncryptionKeysV2ByEncryptionKeyId
    intent: Delete an AWS encryption key
    question: How do I remove an AWS KMS key?
  phrasing_ops: 5
  slug: instaclustr-aws-encryption-key-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to AWS endpoint dns names.
  name: Instaclustr AWS Endpoint DNS Names V2 API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesClusterDataCenterByClusterDataCenterIdAwsEndpointDnsNamesV2
    intent: List AWS endpoint DNS names for a data center
    question: Which AWS endpoint DNS names are configured for a cluster data center?
  - id: postClusterManagementV2ResourcesAwsEndpointDnsNamesV2
    intent: Update AWS endpoint DNS names for a data center
    question: How do I change the AWS endpoint DNS names a cluster data center uses?
  - id: getClusterManagementV2ResourcesAwsEndpointDnsNamesV2ByClusterDataCenterId
    intent: Get AWS endpoint DNS names for a data center
    question: What endpoint DNS names does a cluster data center currently use?
  - id: deleteClusterManagementV2ResourcesAwsEndpointDnsNamesV2ByClusterDataCenterId
    intent: Delete AWS endpoint DNS names for a data center
    question: How do I remove the AWS endpoint DNS names from a cluster data center?
  phrasing_ops: 4
  slug: instaclustr-aws-endpoint-dns-names-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to AWS endpoint service names.
  name: Instaclustr AWS Endpoint Service Names V2 API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesClusterDataCenterByClusterDataCenterIdAwsEndpointServiceNamesV2
    intent: List AWS endpoint service names for a data center
    question: Which AWS endpoint service names are available in a cluster data center?
  phrasing_ops: 1
  slug: instaclustr-aws-endpoint-service-names-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to AWS endpoint service principals.
  name: Instaclustr AWS Endpoint Service Principals API
  phrasing_intents:
  - id: getEndpointServicePrincipals
    intent: List principals allowed on an AWS endpoint service
    question: Which AWS accounts, IAM users or roles can connect to my endpoint service?
  - id: updateEndpointServicePrincipals
    intent: Replace the principals on an AWS endpoint service
    question: How do I replace the full list of principals allowed on an endpoint service?
  - id: modifyEndpointServicePrincipals
    intent: Add or remove principals on an AWS endpoint service
    question: Can I add a single AWS account to an endpoint service without replacing the others?
  phrasing_ops: 3
  slug: instaclustr-aws-endpoint-service-principals-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to AWS endpoint service principals.
  name: Instaclustr AWS Endpoint Service Principals V2 API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesClusterDataCenterByClusterDataCenterIdAwsEndpointServicePrincipalsV2
    intent: List allowed principals for an endpoint service
    question: Which AWS accounts, users or roles are allowed to connect to my endpoint service?
  - id: postClusterManagementV2ResourcesAwsEndpointServicePrincipalsV2
    intent: Add an IAM principal to an endpoint service
    question: How do I allow a new AWS account to connect to my endpoint service?
  - id: getClusterManagementV2ResourcesAwsEndpointServicePrincipalsV2ByPrincipalId
    intent: Get one IAM principal on an endpoint service
    question: What are the details of a single principal ARN on my endpoint service?
  - id: deleteClusterManagementV2ResourcesAwsEndpointServicePrincipalsV2ByPrincipalId
    intent: Remove an IAM principal from an endpoint service
    question: How do I revoke an AWS account's access to my endpoint service?
  phrasing_ops: 4
  slug: instaclustr-aws-endpoint-service-principals-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to AWS FSx ONTAP file system provisioning
  name: Instaclustr AWS FSx ONTAP File Systems API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesProvidersAwsListFsxnsV2
    intent: List FSx ONTAP file systems
    question: Which FSx ONTAP file systems are available to my Instaclustr cluster?
  - id: postClusterManagementV2ResourcesProvidersAwsFsxnV2
    intent: Create an FSx ONTAP file system
    question: How do I provision a new FSx ONTAP file system in AWS?
  - id: getClusterManagementV2ResourcesProvidersAwsFsxnV2ById
    intent: Get an FSx ONTAP file system
    question: What are the details of one FSx ONTAP file system?
  - id: deleteClusterManagementV2ResourcesProvidersAwsFsxnV2ById
    intent: Delete an FSx ONTAP file system
    question: How do I delete an FSx ONTAP file system?
  phrasing_ops: 4
  slug: instaclustr-aws-fsx-ontap-file-systems-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to BYO AWS FSx ONTAP filesystem credentials
  name: Instaclustr AWS FSx ONTAP Filesystem Credentials V2 API
  phrasing_intents:
  - id: getClusterManagementV2ResourcesProvidersAwsFsxnCredentialsV2
    intent: List BYO FSx ONTAP filesystem registrations
    question: Which FSx ONTAP filesystems have I registered to Instaclustr?
  - id: postClusterManagementV2ResourcesProvidersAwsFsxnCredentialsV2
    intent: Register a BYO FSx ONTAP filesystem
    question: How do I register an existing FSx ONTAP filesystem so Instaclustr can manage it?
  - id: getClusterManagementV2ResourcesProvidersAwsFsxnCredentialsV2ByFilesystemId
    intent: Get a BYO FSx ONTAP filesystem registration
    question: What registration details are stored for one BYO ONTAP filesystem?
  - id: deleteClusterManagementV2ResourcesProvidersAwsFsxnCredentialsV2ByFilesystemId
    intent: De-register a BYO FSx ONTAP filesystem
    question: How do I stop Instaclustr from managing an ONTAP filesystem I registered?
  phrasing_ops: 4
  slug: instaclustr-aws-fsx-ontap-filesystem-credentials-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to AWS prefix list firewall rule
  name: Instaclustr AWS Prefix List Firewall Rule V1 API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesProvidersAwsAwsClusterDataCentreByClusterDataCentreIdPrefixListFirewallRulesV1
    intent: List prefix list firewall rules for a data centre
    question: Which AWS prefix list firewall rules are configured for my cluster data centre?
  - id: postClusterManagementV2ResourcesProvidersAwsPrefixListFirewallRulesV1
    intent: Add an AWS prefix list firewall rule
    question: How do I allow an AWS prefix list into my cluster?
  - id: getClusterManagementV2ResourcesProvidersAwsPrefixListFirewallRulesV1ByFirewallRuleId
    intent: Get an AWS prefix list firewall rule
    question: What are the details of one AWS prefix list rule?
  - id: deleteClusterManagementV2ResourcesProvidersAwsPrefixListFirewallRulesV1ByFirewallRuleId
    intent: Delete an AWS prefix list firewall rule
    question: How do I remove an AWS prefix list rule from my cluster?
  phrasing_ops: 4
  slug: instaclustr-aws-prefix-list-firewall-rule-v1-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to bulk AWS prefix list firewall rule operations for a cluster data centre
  name: Instaclustr AWS Prefix List Firewall Rules V1 API
  phrasing_intents:
  - id: postClusterManagementV2ResourcesProvidersAwsClusterDataCentrePrefixListFirewallRulesV1
    intent: Add AWS prefix list firewall rules to a data centre
    question: How do I add a list of AWS prefix list firewall rules to a cluster data centre?
  - id: getClusterManagementV2ResourcesProvidersAwsClusterDataCentrePrefixListFirewallRulesV1ByClusterDataCentreId
    intent: Get AWS prefix list firewall rules for a data centre
    question: What AWS prefix list firewall rules are configured for a cluster data centre?
  - id: putClusterManagementV2ResourcesProvidersAwsClusterDataCentrePrefixListFirewallRulesV1ByClusterDataCentreId
    intent: Update AWS prefix list firewall rules in a data centre
    question: How do I replace the AWS prefix list firewall rules in a cluster data centre?
  - id: deleteClusterManagementV2ResourcesProvidersAwsClusterDataCentrePrefixListFirewallRulesV1ByClusterDataCentreId
    intent: Delete AWS prefix list firewall rules from a data centre
    question: How do I remove the AWS prefix list firewall rules from a cluster data centre?
  phrasing_ops: 4
  slug: instaclustr-aws-prefix-list-firewall-rules-v1-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to AWS security group firewall rule
  name: Instaclustr AWS Security Group Firewall Rule V2 API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesProvidersAwsAwsClusterByClusterIdSecurityGroupFirewallRulesV2
    intent: List AWS security group firewall rules
    question: What firewall rules are set on an AWS security group for my cluster?
  - id: postClusterManagementV2ResourcesProvidersAwsSecurityGroupFirewallRulesV2
    intent: Add an AWS security group firewall rule
    question: How do I allow traffic into a security group on my cluster?
  - id: getClusterManagementV2ResourcesProvidersAwsSecurityGroupFirewallRulesV2ByFirewallRuleId
    intent: Get an AWS security group firewall rule
    question: What are the details of one security group rule?
  - id: deleteClusterManagementV2ResourcesProvidersAwsSecurityGroupFirewallRulesV2ByFirewallRuleId
    intent: Delete an AWS security group firewall rule
    question: How do I remove a firewall rule from a security group?
  phrasing_ops: 4
  slug: instaclustr-aws-security-group-firewall-rule-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to perform bulk operation on Cluster AWS security group firewall rules
  name: Instaclustr AWS Security Group Firewall Rules V2 API
  phrasing_intents:
  - id: postClusterManagementV2ResourcesProvidersAwsClusterSecurityGroupFirewallRulesV2
    intent: Add firewall rules to a cluster's security group
    question: How do I open ports on the security group of an Instaclustr cluster?
  - id: getClusterManagementV2ResourcesProvidersAwsClusterSecurityGroupFirewallRulesV2ByClusterId
    intent: Get a cluster's security group firewall rules
    question: What firewall rules are set on a cluster's security group?
  - id: putClusterManagementV2ResourcesProvidersAwsClusterSecurityGroupFirewallRulesV2ByClusterId
    intent: Update a cluster's security group firewall rules
    question: Can I change the firewall rules on a cluster's security group?
  - id: deleteClusterManagementV2ResourcesProvidersAwsClusterSecurityGroupFirewallRulesV2ByClusterId
    intent: Delete a cluster's security group firewall rules
    question: How do I remove the firewall rules from a cluster's security group?
  phrasing_ops: 4
  slug: instaclustr-aws-security-group-firewall-rules-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to AWS VPC Peering with Cluster Data Centers.
  name: Instaclustr AWS VPC Peer V2 API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesProvidersAwsVpcPeersV2
    intent: List AWS VPC peering requests
    question: Which AWS VPC peering connections are pending or active?
  - id: postClusterManagementV2ResourcesProvidersAwsVpcPeersV2
    intent: Request a VPC peering connection
    question: How do I peer my Instaclustr cluster VPC with a customer VPC?
  - id: getClusterManagementV2ResourcesProvidersAwsVpcPeersV2ByVpcPeerId
    intent: Get an AWS VPC peering connection
    question: What are the status and subnets of one VPC peering connection?
  - id: putClusterManagementV2ResourcesProvidersAwsVpcPeersV2ByVpcPeerId
    intent: Update a VPC peering connection's subnets
    question: How do I change which subnets a VPC peering connection uses?
  - id: deleteClusterManagementV2ResourcesProvidersAwsVpcPeersV2ByVpcPeerId
    intent: Delete a VPC peering connection
    question: How do I delete a VPC peering connection?
  phrasing_ops: 5
  slug: instaclustr-aws-vpc-peer-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Azure Private Link Service allowed subscriptions
  name: Instaclustr Azure Private Link Service Subscriptions API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesAzurePrivateLinkServiceSubscriptionsV2ByClusterDataCentreId
    intent: List allowed Azure subscriptions for a cluster DC
    question: Which Azure subscriptions are allowed to access the private link service for a cluster data centre?
  - id: postClusterManagementV2ResourcesAzurePrivateLinkServiceSubscriptionsV2
    intent: Add an Azure subscription to a cluster DC's allowed list
    question: How do I allow an Azure subscription to access a cluster data centre's private link service?
  - id: getClusterManagementV2ResourcesAzurePrivateLinkServiceSubscriptionsV2ById
    intent: Get an allowed subscription for a cluster DC
    question: What status does a specific allowed subscription for a cluster DC have?
  - id: deleteClusterManagementV2ResourcesAzurePrivateLinkServiceSubscriptionsV2ById
    intent: Remove an Azure subscription from the allowed list
    question: How do I block a specific Azure subscription from accessing my Instaclustr cluster?
  phrasing_ops: 4
  slug: instaclustr-azure-private-link-service-subscriptions-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to Azure Vnet Peering with Cluster Data Centers.
  name: Instaclustr Azure Vnet Peer V2 API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesProvidersAzureVnetPeersV2
    intent: List Azure VNet peering requests
    question: Which Azure VNet peering requests have been made?
  - id: postClusterManagementV2ResourcesProvidersAzureVnetPeersV2
    intent: Request Azure VNet peering
    question: How do I peer my cluster's VNet with another VNet?
  - id: getClusterManagementV2ResourcesProvidersAzureVnetPeersV2ByVpcPeerId
    intent: Get an Azure VNet peering connection
    question: What are the details of one VNet peering connection?
  - id: deleteClusterManagementV2ResourcesProvidersAzureVnetPeersV2ByVpcPeerId
    intent: Delete an Azure VNet peering connection
    question: How do I remove a VNet peering connection?
  phrasing_ops: 4
  slug: instaclustr-azure-vnet-peer-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to retrieving information on bundles.
  name: Instaclustr Bundle Information API
  phrasing_intents:
  - id: getCompatibility
    intent: List all compatible bundles
    question: Which bundle types are compatible with my account?
  - id: getVersionCompatibility
    intent: Check compatibility for a bundle version
    question: Which versions of a bundle are compatible with my account?
  - id: getNodeSizeCompatibility
    intent: List node sizes for a bundle combination
    question: What node sizes are compatible with a given bundle combination?
  - id: getOptions
    intent: List provisioning options
    question: What provisioning options are available for a cloud region?
  phrasing_ops: 4
  slug: instaclustr-bundle-information-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to users in a bundle.
  name: Instaclustr Bundle User API
  phrasing_intents:
  - id: listUsers
    intent: List bundle users on a cluster
    question: Which bundle users are enabled on my cluster?
  - id: createUser
    intent: Add a bundle user
    question: How do I create a new user for a bundle with read-write access?
  - id: deleteUser
    intent: Delete a bundle user
    question: How do I remove a user from a bundle?
  - id: resetPasswordForUser
    intent: Reset a bundle user's password
    question: How do I change a bundle user's password?
  phrasing_ops: 4
  slug: instaclustr-bundle-user-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to Bring-Your-Own-Cloud (BYOC) AWS CloudFormation template.
  name: Instaclustr BYOC AWS CloudFormation API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesByocSetupsAwsTemplateV1
    intent: Get the raw BYOC AWS CloudFormation template
    question: Can I get the raw AWS CloudFormation template for a Bring-Your-Own-Cloud setup?
  - id: getClusterManagementV2DataSourcesByocSetupsTemplateAwsDownloadJson
    intent: Download the BYOC AWS CloudFormation template as JSON
    question: How do I download the BYOC AWS CloudFormation template as a JSON file?
  - id: getClusterManagementV2DataSourcesByocSetupsTemplateAwsDownloadTerraform
    intent: Download AWS BYOC Terraform templates as ZIP
    question: Can I download the raw Terraform templates for an AWS Bring-Your-Own-Cloud setup?
  phrasing_ops: 3
  slug: instaclustr-byoc-aws-cloudformation-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to BYOC provider account setup records.
  name: Instaclustr BYOC AWS Provider Account Setup V1 API
  phrasing_intents:
  - id: getClusterManagementV2ResourcesByocSetupsAwsV1
    intent: List BYOC provider account setups
    question: Which AWS provider account setups have I started?
  - id: postClusterManagementV2ResourcesByocSetupsAwsV1
    intent: Start a BYOC provider account setup
    question: How do I start setting up a BYOC provider account?
  - id: getClusterManagementV2ResourcesByocSetupsAwsV1ById
    intent: Get a BYOC provider account setup
    question: What are the details of one BYOC provider account setup?
  - id: putClusterManagementV2ResourcesByocSetupsAwsV1ById
    intent: Update a BYOC provider account setup
    question: Can I change the backup buckets on a BYOC setup?
  - id: postClusterManagementV2ResourcesByocSetupsAwsV1ById
    intent: Validate a BYOC provider account setup
    question: How do I validate a BYOC provider account setup?
  - id: deleteClusterManagementV2ResourcesByocSetupsAwsV1ById
    intent: Delete a BYOC provider account setup
    question: Can I delete a BYOC provider account setup I no longer need?
  - id: getClusterManagementV2ResourcesByocSetupsAwsV1ByIdPendingDataCentreBackupBuckets
    intent: List pending BYOC backup buckets
    question: Which AWS data centre backup buckets are still pending for a BYOC setup?
  - id: putClusterManagementV2ResourcesByocSetupsAwsV1ByIdPendingDataCentreBackupBucketsByDataCentre
    intent: Add a pending BYOC backup bucket
    question: How do I add a backup bucket for a data centre that isn't set up yet?
  phrasing_ops: 10
  slug: instaclustr-byoc-aws-provider-account-setup-v1-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to Cadence per-frontend-instance domain request-rate limits.
  name: Instaclustr Cadence Domain Rate Limits V2 API
  phrasing_intents:
  - id: postClusterManagementV2ResourcesApplicationsCadenceDomainRateLimitsV2
    intent: Create Cadence domain request rate limits
    question: How do I cap how many requests per second each Cadence domain can get?
  - id: getClusterManagementV2ResourcesApplicationsCadenceDomainRateLimitsV2ById
    intent: Get Cadence domain request rate limits
    question: What Cadence domain rate limits are currently applied to a cluster?
  - id: putClusterManagementV2ResourcesApplicationsCadenceDomainRateLimitsV2ById
    intent: Create or replace Cadence domain rate limits
    question: How do I replace the Cadence domain rate limits on a cluster?
  - id: deleteClusterManagementV2ResourcesApplicationsCadenceDomainRateLimitsV2ById
    intent: Delete Cadence domain rate limits
    question: How do I remove all Cadence domain request rate limits from a cluster?
  phrasing_ops: 4
  slug: instaclustr-cadence-domain-rate-limits-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to Cadence cluster-wide domain request-rate limits.
  name: Instaclustr Cadence Global Domain Rate Limits V2 API
  phrasing_intents:
  - id: postClusterManagementV2ResourcesApplicationsCadenceGlobalDomainRateLimitsV2
    intent: Create Cadence global domain rate limits
    question: How do I set a cluster-wide request rate limit for all Cadence domains?
  - id: getClusterManagementV2ResourcesApplicationsCadenceGlobalDomainRateLimitsV2ById
    intent: Get Cadence global domain rate limits
    question: What global domain rate limits are currently active on my cluster?
  - id: putClusterManagementV2ResourcesApplicationsCadenceGlobalDomainRateLimitsV2ById
    intent: Create or replace Cadence global domain rate limits
    question: How do I replace the existing Cadence global domain rate limits on a cluster?
  - id: deleteClusterManagementV2ResourcesApplicationsCadenceGlobalDomainRateLimitsV2ById
    intent: Delete Cadence global domain rate limits
    question: How do I remove all Cadence global domain rate limits from a cluster?
  phrasing_ops: 4
  slug: instaclustr-cadence-global-domain-rate-limits-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: The Cadence Provisioning V2 API from Instaclustr — 5 operation(s) for cadence provisioning v2.
  name: Instaclustr Cadence Provisioning V2 API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesApplicationsCadenceCompatibleNodeSizesV2
    intent: List node sizes compatible with Cadence
    question: Which node sizes can I use when provisioning a Cadence cluster?
  - id: getClusterManagementV2DataSourcesApplicationsCadenceVersionsV2
    intent: List Cadence versions
    question: Which Cadence versions are available for provisioning?
  - id: getClusterManagementV2OperationsApplicationsCadenceClustersV2ByClusterIdCertificateV2
    intent: Download a Cadence cluster's CA certificates
    question: Where do I download the X.509 certificate authority certificates for a Cadence cluster?
  - id: postClusterManagementV2ResourcesApplicationsCadenceClustersV2
    intent: Create a Cadence cluster
    question: How do I provision a new Cadence cluster?
  - id: getCadenceClusterV2
    intent: Get a Cadence cluster's details
    question: What are the details of a Cadence cluster I provisioned?
  - id: putClusterManagementV2ResourcesApplicationsCadenceClustersV2ByClusterId
    intent: Update a Cadence cluster
    question: Can I change the data centres or resize settings of an existing Cadence cluster?
  - id: deleteClusterManagementV2ResourcesApplicationsCadenceClustersV2ByClusterId
    intent: Delete a Cadence cluster
    question: How do I delete a Cadence cluster I provisioned?
  phrasing_ops: 7
  slug: instaclustr-cadence-provisioning-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to ClickHouse configuration properties.
  name: Instaclustr ClickHouse Configurations API
  phrasing_intents:
  - id: postClusterManagementV2ResourcesApplicationsClickhouseConfigurationsV2
    intent: Create a ClickHouse configuration override
    question: How do I override ClickHouse settings for a cluster?
  - id: getClusterManagementV2ResourcesApplicationsClickhouseConfigurationsV2ById
    intent: List ClickHouse configuration overrides on a cluster
    question: What ClickHouse settings are overridden on my cluster?
  - id: putClusterManagementV2ResourcesApplicationsClickhouseConfigurationsV2ById
    intent: Update a ClickHouse configuration override
    question: How do I change existing ClickHouse overrides?
  - id: deleteClusterManagementV2ResourcesApplicationsClickhouseConfigurationsV2ById
    intent: Reset a ClickHouse configuration to defaults
    question: How do I restore ClickHouse settings to their defaults?
  phrasing_ops: 4
  slug: instaclustr-clickhouse-configurations-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to ClickHouse integrations.
  name: Instaclustr ClickHouse Integrations API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesApplicationsClickhouseClustersV2ByClusterIdIntegrationsListS3FsxnsV2
    intent: List S3 FSxN integrations on a cluster
    question: Which S3 FSxN integrations are configured on my ClickHouse cluster?
  - id: getClusterManagementV2DataSourcesApplicationsClickhouseFsxnIntegrationsV2
    intent: List S3 FSxN integrations across all clusters
    question: What S3 FSxN integrations exist across every cluster in my account?
  - id: getClusterManagementV2DataSourcesApplicationsClickhouseByClusterIdIntegrationsListKafkaV2
    intent: List Kafka integrations on a cluster
    question: Which Kafka clusters is my ClickHouse cluster integrated with?
  - id: postClusterManagementV2ResourcesApplicationsClickhouseIntegrationsDomainV2
    intent: Add a ClickHouse domain integration
    question: How do I integrate a domain with my ClickHouse cluster?
  - id: getClusterManagementV2ResourcesApplicationsClickhouseIntegrationsDomainV2ById
    intent: Get a ClickHouse domain integration
    question: What domains does a particular ClickHouse domain integration cover?
  - id: putClusterManagementV2ResourcesApplicationsClickhouseIntegrationsDomainV2ById
    intent: Update a ClickHouse domain integration
    question: Can I change the domains on an existing ClickHouse domain integration?
  - id: deleteClusterManagementV2ResourcesApplicationsClickhouseIntegrationsDomainV2ById
    intent: Remove a ClickHouse domain integration
    question: How do I disconnect a ClickHouse domain integration?
  - id: postClusterManagementV2ResourcesApplicationsClickhouseIntegrationsKafkaV2
    intent: Add a ClickHouse Kafka integration
    question: How do I connect a Kafka cluster to my ClickHouse cluster?
  phrasing_ops: 21
  slug: instaclustr-clickhouse-integrations-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to ClickHouse provisioning.
  name: Instaclustr ClickHouse Provisioning API
  phrasing_intents:
  - id: listClickHouseClusterBackupsV2
    intent: List recent ClickHouse backup events
    question: What backup and restore events happened on my ClickHouse cluster in the last 7 days?
  - id: getClusterManagementV2DataSourcesApplicationsClickhouseCompatibleNodeSizesV2
    intent: List node sizes compatible with ClickHouse
    question: Which node sizes can I use when provisioning a ClickHouse cluster?
  - id: getClusterManagementV2DataSourcesApplicationsClickhouseVersionsV2
    intent: List available ClickHouse versions
    question: Which ClickHouse versions can I provision a cluster on?
  - id: postClusterManagementV2OperationsApplicationsClickhouseClustersV2ByClusterIdTriggerBackupV2
    intent: Trigger a manual backup of a ClickHouse cluster
    question: How do I take a manual backup of a ClickHouse cluster?
  - id: postClusterManagementV2OperationsApplicationsClickhouseRestoreV2
    intent: Restore a ClickHouse cluster from a backup
    question: How do I restore a ClickHouse cluster from a backup?
  - id: postClusterManagementV2ResourcesApplicationsClickhouseClustersV2
    intent: Create a ClickHouse cluster
    question: How do I spin up a managed ClickHouse cluster?
  - id: getClickHouseClusterV2
    intent: Get a ClickHouse cluster's details
    question: What are the details of a ClickHouse cluster, like its status and nodes?
  - id: putClusterManagementV2ResourcesApplicationsClickhouseClustersV2ByClusterId
    intent: Update a ClickHouse cluster
    question: How do I change the data centres or description of an existing ClickHouse cluster?
  phrasing_ops: 9
  slug: instaclustr-clickhouse-provisioning-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Cloud provider information.
  name: Instaclustr Cloud Provider Details V2 API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesCloudProviderDetailsV2
    intent: List cloud provider details
    question: Which cloud providers and regions can I create clusters in?
  phrasing_ops: 1
  slug: instaclustr-cloud-provider-details-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to configurations of a cluster.
  name: Instaclustr Cluster Config API
  phrasing_intents:
  - id: listConfigs
    intent: List a cluster's configurations
    question: What configurations are applied to my cluster?
  - id: updateConfig
    intent: Update a cluster's configuration
    question: How do I change a configuration parameter on a cluster?
  - id: deleteConfig
    intent: Reset a cluster config parameter to default
    question: How do I restore a config parameter to its default value?
  phrasing_ops: 3
  slug: instaclustr-cluster-config-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Cluster exclusion window
  name: Instaclustr Cluster Exclusion Window V2 API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesClusterByClusterIdExclusionWindowsV2
    intent: List a cluster's maintenance exclusion windows
    question: When are maintenance events blocked on my cluster?
  - id: postClusterManagementV2ResourcesExclusionWindowsV2
    intent: Create a maintenance exclusion window
    question: How do I block maintenance on a cluster during a busy week?
  - id: getClusterManagementV2ResourcesExclusionWindowsV2ByWindowId
    intent: Get a cluster exclusion window
    question: What day and time does a specific exclusion window cover?
  - id: deleteClusterManagementV2ResourcesExclusionWindowsV2ByWindowId
    intent: Remove a cluster exclusion window
    question: How do I lift a maintenance exclusion window?
  phrasing_ops: 4
  slug: instaclustr-cluster-exclusion-window-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to cluster maintenance events
  name: Instaclustr Cluster Maintenance Events V2 API
  phrasing_intents:
  - id: listInProgressMaintenanceEventsV2
    intent: List maintenance events in progress
    question: Which maintenance events are currently running on my cluster?
  - id: listPastMaintenanceEventsV2
    intent: List past maintenance events
    question: What maintenance events has my cluster completed?
  - id: listUpcomingMaintenanceEventsV2
    intent: List upcoming maintenance events
    question: When are the next maintenance events scheduled for my cluster?
  - id: putClusterManagementV2OperationsMaintenanceEventsByMaintenanceEventIdV2RescheduleMaintenanceEventV2
    intent: Reschedule a maintenance event
    question: How do I move a maintenance event to a later time?
  phrasing_ops: 4
  slug: instaclustr-cluster-maintenance-events-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to cluster network firewall rule, not supported for on-premises clusters
  name: Instaclustr Cluster Network Firewall Rule V2 API
  phrasing_intents:
  - id: listNetworkFirewallRulesV2
    intent: List a cluster's network firewall rules
    question: Which firewall rules are applied to my cluster's network?
  - id: postClusterManagementV2ResourcesNetworkFirewallRulesV2
    intent: Add a network firewall rule to a cluster
    question: How do I allow traffic from a specific network to my cluster?
  - id: getClusterManagementV2ResourcesNetworkFirewallRulesV2ByFirewallRuleId
    intent: Get a network firewall rule
    question: What network and status does a specific firewall rule have?
  - id: deleteClusterManagementV2ResourcesNetworkFirewallRulesV2ByFirewallRuleId
    intent: Delete a network firewall rule
    question: How do I remove a firewall rule from a cluster?
  phrasing_ops: 4
  slug: instaclustr-cluster-network-firewall-rule-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to perform bulk operation on Cluster network firewall rules, not supported for on-premises clusters
  name: Instaclustr Cluster Network Firewall Rules V2 API
  phrasing_intents:
  - id: postClusterManagementV2ResourcesClusterNetworkFirewallRulesV2
    intent: Add firewall rules to a cluster
    question: How do I add a batch of network firewall rules to a cluster?
  - id: getClusterManagementV2ResourcesClusterNetworkFirewallRulesV2ByClusterId
    intent: Get a cluster's firewall rules
    question: What firewall rules are configured on my cluster?
  - id: putClusterManagementV2ResourcesClusterNetworkFirewallRulesV2ByClusterId
    intent: Update a cluster's firewall rules
    question: How do I replace the firewall rules on a cluster?
  - id: deleteClusterManagementV2ResourcesClusterNetworkFirewallRulesV2ByClusterId
    intent: Delete a cluster's firewall rules
    question: How do I remove all firewall rules from a cluster?
  phrasing_ops: 4
  slug: instaclustr-cluster-network-firewall-rules-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Cluster non-recurring exclusion window
  name: Instaclustr Cluster Non Recurring Exclusion Window V2 API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesClusterByClusterIdNonRecurringExclusionWindowsV2
    intent: List a cluster's non-recurring exclusion windows
    question: When are maintenance events blocked on a cluster for a single period?
  phrasing_ops: 1
  slug: instaclustr-cluster-non-recurring-exclusion-window-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to provisioning clusters.
  name: Instaclustr Cluster Resource API
  phrasing_intents:
  - id: extendedProvisionRequestHandler
    intent: Provision a new cluster
    question: How do I provision a new Apache Cassandra or Kafka cluster?
  - id: listAllUserClusters
    intent: List active clusters
    question: Which clusters are active in my account?
  - id: clusterDetailsHandler
    intent: Get a cluster's status
    question: Is my cluster up and running?
  - id: modifyCluster
    intent: Update a cluster's settings
    question: How do I change the settings of an existing cluster?
  - id: deleteClusterHandler
    intent: Delete a cluster
    question: How do I delete a cluster I no longer need?
  - id: clusterDetailsTerraformHandler
    intent: Get a cluster for Terraform import
    question: How do I get a cluster's status in a format Terraform can import?
  - id: downloadCertificate
    intent: Download a cluster's CA certificate
    question: Where do I get the X.509 CA certificate for a cluster?
  - id: syncKafkaConnect
    intent: Sync custom Kafka Connect connectors
    question: How do I update a Kafka Connect cluster to use custom connectors?
  phrasing_ops: 9
  slug: instaclustr-cluster-resource-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: The Cluster Settings V2 API from Instaclustr — 1 operation(s) for cluster settings v2.
  name: Instaclustr Cluster Settings V2 API
  phrasing_intents:
  - id: putClusterManagementV2OperationsClustersV2ByClusterIdChangeSettingsV2
    intent: Update a cluster's general settings
    question: How do I change a cluster's general settings without touching its applications?
  phrasing_ops: 1
  slug: instaclustr-cluster-settings-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to suspending and resuming clusters.
  name: Instaclustr Cluster Suspend Resume V2 API
  phrasing_intents:
  - id: putClusterManagementV2OperationsClustersV2ByClusterIdResumeV2
    intent: Resume a suspended cluster
    question: How do I wake up a cluster I suspended?
  - id: putClusterManagementV2OperationsClustersV2ByClusterIdSuspendV2
    intent: Suspend a running cluster
    question: How do I hibernate a running cluster?
  phrasing_ops: 2
  slug: instaclustr-cluster-suspend-resume-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to managing custom tags
  name: Instaclustr Custom Tags V2 API
  phrasing_intents:
  - id: patchClusterManagementV2OperationsClustersV2ByClusterIdTagsV2
    intent: Manage custom tags across all data centres
    question: How do I add custom tags to every data centre in a cluster?
  phrasing_ops: 1
  slug: instaclustr-custom-tags-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to firewall rules of a cluster.
  name: Instaclustr Firewall Rule API
  phrasing_intents:
  - id: listAllFirewallRules
    intent: List a cluster's firewall rules
    question: Which IP addresses are allowed through my cluster's firewall?
  - id: updateFirewallRule
    intent: Change a cluster's firewall rule ports
    question: How do I open a new port range on my cluster's firewall?
  - id: createFirewallRule
    intent: Add an IP to a cluster's firewall
    question: How do I allow a new IP address through my cluster's firewall?
  - id: deleteFirewallRule
    intent: Remove an IP from a cluster's firewall
    question: How do I block an IP address from my cluster's firewall?
  phrasing_ops: 4
  slug: instaclustr-firewall-rule-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to GCP PSC Service Attachments Accept List
  name: Instaclustr GCP PSC Service Attachments Accept List V2 API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesClusterDataCenterByCdcIdGcpServiceAttachmentsAcceptListV2
    intent: List GCP service attachment accept lists for a CDC
    question: Which projects are allowed to connect to a cluster's GCP service attachments?
  - id: postClusterManagementV2ResourcesGcpServiceAttachmentsAcceptListV2
    intent: Add projects to a GCP service attachment accept list
    question: How do I allow a new project to connect to my GCP service attachments?
  - id: getClusterManagementV2ResourcesGcpServiceAttachmentsAcceptListV2ByAcceptListId
    intent: Get a GCP service attachment accept list
    question: What projects are on a specific service attachment accept list?
  - id: putClusterManagementV2ResourcesGcpServiceAttachmentsAcceptListV2ByAcceptListId
    intent: Replace a GCP service attachment accept list
    question: How do I replace the entire list of projects allowed on service attachments?
  - id: deleteClusterManagementV2ResourcesGcpServiceAttachmentsAcceptListV2ByAcceptListId
    intent: Delete a GCP service attachment accept list item
    question: How do I remove an accepted service attachment from my GCP PSC accept list?
  phrasing_ops: 5
  slug: instaclustr-gcp-psc-service-attachments-accept-list-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to GCP VPC Peering with Cluster Data Centers.
  name: Instaclustr GCP VPC Peer V2 API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesProvidersGcpVpcPeersV2
    intent: List GCP VPC peering requests
    question: Which Google Cloud VPC peering requests have been made?
  - id: postClusterManagementV2ResourcesProvidersGcpVpcPeersV2
    intent: Request a GCP VPC peering connection
    question: How do I peer my Instaclustr cluster's VPC with a Google Cloud VPC?
  - id: getClusterManagementV2ResourcesProvidersGcpVpcPeersV2ByVpcPeerId
    intent: Get a GCP VPC peering connection
    question: What are the details of one VPC peering connection?
  - id: deleteClusterManagementV2ResourcesProvidersGcpVpcPeersV2ByVpcPeerId
    intent: Delete a GCP VPC peering connection
    question: How do I delete a VPC peering connection?
  phrasing_ops: 4
  slug: instaclustr-gcp-vpc-peer-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to horizontal scaling of Cluster Data Centres.
  name: Instaclustr Horizontal Scaling Operations API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesClusterDataCentresV2ByClusterDataCentreIdHorizontalScalingOperations
    intent: List horizontal scaling operations for a cluster data centre
    question: What horizontal scaling operations are in progress for a cluster data centre?
  phrasing_ops: 1
  slug: instaclustr-horizontal-scaling-operations-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to Kafka Access Control Lists.
  name: Instaclustr Kafka ACL API
  phrasing_intents:
  - id: listAllAcls
    intent: List Kafka ACLs on a cluster
    question: Which Kafka ACLs are currently set on my cluster?
  - id: createAcl
    intent: Create a Kafka ACL
    question: How do I allow a user to read a topic on my Kafka cluster?
  - id: deleteAcl
    intent: Delete Kafka ACLs matching a filter
    question: How do I remove all ACLs that allow a principal to write to a topic?
  - id: searchAcls
    intent: Search Kafka ACLs on a cluster
    question: Which ACLs allow a principal to read a topic?
  phrasing_ops: 4
  slug: instaclustr-kafka-acl-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to managing mirroring setups between Kafka and Kafka Connect clusters.
  name: Instaclustr Kafka Mirroring API
  phrasing_intents:
  - id: getAllMirrors
    intent: List Kafka Connect mirroring configurations
    question: Which Kafka Connect mirrors are configured on my cluster?
  - id: createMirror
    intent: Create a Kafka Connect mirroring configuration
    question: How do I set up a new Kafka Connect mirror on a cluster?
  - id: getSpecificMirror
    intent: Get a Kafka Connect mirroring configuration
    question: What are the details of one Kafka Connect mirror?
  - id: deleteSpecificMirror
    intent: Delete a Kafka Connect mirroring configuration
    question: How do I remove a Kafka Connect mirror from a cluster?
  - id: updateTargetLatency
    intent: Change a Kafka Connect mirror's target latency
    question: How do I change how far out of sync a Kafka Connect mirror can drift?
  phrasing_ops: 5
  slug: instaclustr-kafka-mirroring-api-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to Kafka topics.
  name: Instaclustr Kafka Topic API
  phrasing_intents:
  - id: listTopics
    intent: List Kafka topics in a cluster
    question: Which Kafka topics exist in my cluster?
  - id: createTopic
    intent: Create a Kafka topic
    question: How do I create a new topic in a Kafka cluster?
  - id: describeTopic
    intent: Get a Kafka topic's partitions and replication
    question: How many partitions and what replication factor does my topic have?
  - id: deleteTopic
    intent: Delete a Kafka topic
    question: How do I delete a topic from a Kafka cluster?
  - id: describeTopicConfig
    intent: Get a Kafka topic's configuration
    question: What configuration settings does my topic currently have?
  - id: modifyTopicConfig
    intent: Change a Kafka topic's configuration
    question: How do I change the retention period of an existing topic?
  phrasing_ops: 6
  slug: instaclustr-kafka-topic-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations relating to the Karapace Rest Proxy user.
  name: Instaclustr Karapace Rest Proxy User API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesKarapaceRestProxyClusterByClusterIdKarapaceRestProxyUsersV2
    intent: List Karapace REST proxy users
    question: Which users have access to the Karapace REST proxy on my cluster?
  - id: putClusterManagementV2OperationsApplicationsKarapaceRestProxyClustersV2ByClusterIdUsersV2ByUserNameChangePasswordV2
    intent: Change a Karapace REST proxy user's password
    question: How do I reset a Karapace REST proxy user's password?
  phrasing_ops: 2
  slug: instaclustr-karapace-rest-proxy-user-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations relating to the Karapace Schema Registry user.
  name: Instaclustr Karapace Schema Registry User API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesKarapaceSchemaRegistryClusterByClusterIdKarapaceSchemaRegistryUsersV2
    intent: List Karapace Schema Registry users
    question: Which Karapace Schema Registry users exist on my cluster?
  - id: putClusterManagementV2OperationsApplicationsKarapaceSchemaRegistryClustersV2ByClusterIdUsersV2ByUserNameChangePasswordV2
    intent: Change a Karapace Schema Registry user's password
    question: How do I reset a Karapace Schema Registry user's password?
  phrasing_ops: 2
  slug: instaclustr-karapace-schema-registry-user-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to managing maintenance events on Instaclustr clusters.
  name: Instaclustr Maintenance Events API
  phrasing_intents:
  - id: getUpcomingMaintenanceEventsForCluster
    intent: List upcoming maintenance events
    question: What maintenance events are scheduled for my cluster?
  - id: getInProgressMaintenanceEventsForCluster
    intent: List in-progress maintenance events
    question: Which maintenance events are currently in progress?
  - id: getPastMaintenanceEventsForCluster
    intent: List past maintenance events
    question: What maintenance events have already happened on my cluster?
  - id: modifyMaintenanceEventSchedule
    intent: Reschedule a maintenance event
    question: Can I move a maintenance event to a different start time?
  - id: getExclusionWindowsForCluster
    intent: List maintenance exclusion windows
    question: When are maintenance events blocked on my cluster?
  - id: createExclusionWindow
    intent: Create a maintenance exclusion window
    question: Can I block maintenance events on a particular day?
  - id: deleteExclusionWindow
    intent: Delete a maintenance exclusion window
    question: Can I remove an exclusion window?
  phrasing_ops: 7
  slug: instaclustr-maintenance-events-api-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Account Management Units Usage Information
  name: Instaclustr Management Units Usage API
  phrasing_intents:
  - id: getClusterManagementV2OperationsAccountsByAccountIdContractsV1
    intent: Get a contract's details
    question: What does a contract for an account cover?
  - id: getClusterManagementV2OperationsAccountsByAccountIdMuUsageV1
    intent: Get management unit usage
    question: How many management units has an account used?
  phrasing_ops: 2
  slug: instaclustr-management-units-usage-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to MCP Gateway backends.
  name: Instaclustr MCP Gateway Backend V1 API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesMcpGatewayClusterByClusterIdBackendsCassandraV1
    intent: List Cassandra backends in an MCP Gateway cluster
    question: Which Cassandra clusters does my MCP Gateway cluster connect to?
  - id: getClusterManagementV2DataSourcesMcpGatewayClusterByClusterIdBackendsHttpServerV1
    intent: List HTTP Server backends in an MCP Gateway cluster
    question: Which HTTP servers does my MCP Gateway cluster route to?
  - id: getClusterManagementV2DataSourcesMcpGatewayClusterByClusterIdBackendsInstaclustrApiV1
    intent: List Instaclustr API backends in an MCP Gateway cluster
    question: Which Instaclustr API backends does my MCP Gateway cluster expose?
  - id: getClusterManagementV2DataSourcesMcpGatewayClusterByClusterIdBackendsKafkaV1
    intent: List Kafka backends in an MCP Gateway cluster
    question: Which Kafka clusters does my MCP Gateway cluster connect to?
  - id: getClusterManagementV2DataSourcesMcpGatewayClusterByClusterIdBackendsOpensearchV1
    intent: List OpenSearch backends in an MCP Gateway cluster
    question: Which OpenSearch clusters does my MCP Gateway cluster connect to?
  - id: postClusterManagementV2ResourcesApplicationsMcpGatewayBackendsCassandraV1
    intent: Create an MCP Gateway Cassandra backend
    question: How do I connect an MCP Gateway cluster to a Cassandra cluster?
  - id: getClusterManagementV2ResourcesApplicationsMcpGatewayBackendsCassandraV1ByBackendId
    intent: Get an MCP Gateway Cassandra backend
    question: What Cassandra cluster and data centre does a given MCP Gateway Cassandra backend point to?
  - id: putClusterManagementV2ResourcesApplicationsMcpGatewayBackendsCassandraV1ByBackendId
    intent: Update an MCP Gateway Cassandra backend
    question: Can I change the Cassandra cluster or data centre an MCP Gateway Cassandra backend points to?
  phrasing_ops: 25
  slug: instaclustr-mcp-gateway-backend-v1-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to MCP Gateway persona access control.
  name: Instaclustr MCP Gateway Persona Access Control V1 API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesMcpGatewayClusterByClusterIdPersonaAccessControlsV1
    intent: List persona access controls in an MCP Gateway cluster
    question: Which personas are allowed or denied access to tools in my MCP Gateway cluster?
  - id: postClusterManagementV2ResourcesApplicationsMcpGatewayPersonaAccessControlsV1
    intent: Create a persona access control for MCP Gateway
    question: How do I restrict a persona role to certain tools in an MCP Gateway cluster?
  - id: getClusterManagementV2ResourcesApplicationsMcpGatewayPersonaAccessControlsV1ByPersonaAccessControlId
    intent: Get an MCP Gateway persona access control
    question: What tools and persona role does a specific persona access control cover?
  - id: putClusterManagementV2ResourcesApplicationsMcpGatewayPersonaAccessControlsV1ByPersonaAccessControlId
    intent: Update an MCP Gateway persona access control
    question: Can I change which tools a persona access control applies to?
  - id: deleteClusterManagementV2ResourcesApplicationsMcpGatewayPersonaAccessControlsV1ByPersonaAccessControlId
    intent: Delete an MCP Gateway persona access control
    question: How do I remove a persona access control from an MCP Gateway cluster?
  phrasing_ops: 5
  slug: instaclustr-mcp-gateway-persona-access-control-v1-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to MCP Gateway provisioning
  name: Instaclustr MCP Gateway Provisioning V1 API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesApplicationsMcpGatewayCompatibleNodeSizesV1
    intent: List MCP Gateway node sizes
    question: Which node sizes are compatible with MCP Gateway?
  - id: getClusterManagementV2DataSourcesApplicationsMcpGatewayVersionsV1
    intent: List MCP Gateway versions
    question: What MCP Gateway versions are available?
  - id: postClusterManagementV2OperationsApplicationsMcpGatewayRestoreV1
    intent: Restore an MCP Gateway cluster
    question: How do I restore an MCP Gateway cluster to a point in time?
  - id: postClusterManagementV2ResourcesApplicationsMcpGatewayClustersV1
    intent: Create an MCP Gateway cluster
    question: How do I create an MCP Gateway cluster?
  - id: getMcpGatewayClusterV1
    intent: Get an MCP Gateway cluster
    question: What are the details of my MCP Gateway cluster?
  - id: putClusterManagementV2ResourcesApplicationsMcpGatewayClustersV1ByClusterId
    intent: Update an MCP Gateway cluster
    question: How do I rename or resize an existing MCP Gateway cluster?
  - id: deleteClusterManagementV2ResourcesApplicationsMcpGatewayClustersV1ByClusterId
    intent: Delete an MCP Gateway cluster
    question: How do I delete an active MCP Gateway cluster?
  phrasing_ops: 7
  slug: instaclustr-mcp-gateway-provisioning-v1-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to MCP Gateway tools
  name: Instaclustr MCP Gateway Tool V1 API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesMcpGatewayClusterByClusterIdToolsCassandraQueryV1
    intent: List Cassandra Query tools on an MCP Gateway cluster
    question: Which Cassandra Query tools are available on my MCP Gateway cluster?
  - id: getClusterManagementV2DataSourcesMcpGatewayClusterByClusterIdToolsHttpServerOperationV1
    intent: List HTTP Server Operation tools on an MCP Gateway cluster
    question: Which HTTP Server Operation tools exist on my MCP Gateway cluster?
  - id: getClusterManagementV2DataSourcesMcpGatewayClusterByClusterIdToolsKafkaConsumeRecentV1
    intent: List Kafka Consume Recent tools on an MCP Gateway cluster
    question: Which Kafka Consume Recent tools are defined on my MCP Gateway cluster?
  - id: getClusterManagementV2DataSourcesMcpGatewayClusterByClusterIdToolsKafkaPublishMessageV1
    intent: List Kafka Publish Message tools on an MCP Gateway cluster
    question: Which Kafka Publish Message tools exist on my MCP Gateway cluster?
  - id: getClusterManagementV2DataSourcesMcpGatewayClusterByClusterIdToolsOpensearchDocumentSearchV1
    intent: List OpenSearch Query tools on an MCP Gateway cluster
    question: Which OpenSearch Query tools are available on my MCP Gateway cluster?
  - id: getClusterManagementV2DataSourcesMcpGatewayClusterByClusterIdToolsOpensearchIndexDocumentV1
    intent: List OpenSearch tools on a gateway cluster
    question: What OpenSearch index tools are available on my MCP Gateway cluster?
  - id: postClusterManagementV2ResourcesApplicationsMcpGatewayToolsCassandraQueryV1
    intent: Create a Cassandra Query tool on an MCP Gateway cluster
    question: How do I add a new CQL query tool to an MCP Gateway cluster?
  - id: getClusterManagementV2ResourcesApplicationsMcpGatewayToolsCassandraQueryV1ByToolId
    intent: Get an MCP Gateway Cassandra Query tool
    question: What CQL does a specific MCP Gateway Cassandra Query tool run?
  phrasing_ops: 30
  slug: instaclustr-mcp-gateway-tool-v1-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to MCP Gateway virtual servers.
  name: Instaclustr MCP Gateway Virtual Server V1 API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesMcpGatewayClusterByClusterIdVirtualServersV1
    intent: List MCP Gateway virtual servers
    question: Which MCP Gateway virtual servers exist in my cluster?
  - id: postClusterManagementV2ResourcesApplicationsMcpGatewayVirtualServersV1
    intent: Create an MCP Gateway virtual server
    question: How do I expose a new endpoint through an MCP Gateway cluster?
  - id: getClusterManagementV2ResourcesApplicationsMcpGatewayVirtualServersV1ByVirtualServerId
    intent: Get an MCP Gateway virtual server
    question: What endpoint and authentication does one MCP Gateway virtual server have?
  - id: putClusterManagementV2ResourcesApplicationsMcpGatewayVirtualServersV1ByVirtualServerId
    intent: Update an MCP Gateway virtual server
    question: Can I change the endpoint of an existing MCP Gateway virtual server?
  - id: deleteClusterManagementV2ResourcesApplicationsMcpGatewayVirtualServersV1ByVirtualServerId
    intent: Delete an MCP Gateway virtual server
    question: How do I remove an MCP Gateway virtual server from a cluster?
  phrasing_ops: 5
  slug: instaclustr-mcp-gateway-virtual-server-v1-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operation to retrieve metric definitions.
  name: Instaclustr Monitoring API
  phrasing_intents:
  - id: getClusterMetricDefinitions
    intent: List metrics compatible with a cluster
    question: Which metric types can I monitor on a given cluster?
  phrasing_ops: 1
  slug: instaclustr-monitoring-api-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to monitoring provisioned clusters
  name: Instaclustr Monitoring API - Cluster API
  phrasing_intents:
  - id: getClusterMetrics
    intent: Get monitoring metrics for a cluster
    question: What CPU and memory metrics are available for my cluster?
  - id: getCadenceDomainList
    intent: List Cadence domains on a cluster
    question: Which Cadence domains exist on my cluster?
  - id: getCadenceTagList
    intent: List Cadence tags on a cluster
    question: What Cadence tags are used on my cluster?
  - id: getCFList
    intent: List monitored Cassandra column families
    question: Which Cassandra column families are being monitored on my cluster?
  - id: getElasticsearchIndexNames
    intent: List Elasticsearch indices (legacy)
    question: Which Elasticsearch indices are monitored on my cluster?
  - id: getIndicator
    intent: Get cluster health indicators
    question: Is my cluster healthy overall?
  - id: getKafkaClientMetrics
    intent: Get Kafka consumer group client metrics
    question: How much lag does each Kafka consumer client have?
  - id: getKafkaGroupMetrics
    intent: Get Kafka consumer group lag and client counts
    question: What is the consumer group lag for a topic on my Kafka cluster?
  phrasing_ops: 18
  slug: instaclustr-monitoring-api-cluster-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to monitoring data centres of provisioned clusters
  name: Instaclustr Monitoring API - Data Centre API
  phrasing_intents:
  - id: getDataCentreMetrics
    intent: Get monitoring metrics for a data centre
    question: What CPU and memory metrics are available for my cluster's data centre?
  - id: getCadenceDomainList_1
    intent: List Cadence domains in a data centre
    question: Which Cadence domains exist on my cluster's data centre?
  - id: getCadenceTagList_1
    intent: List Cadence tags in a data centre
    question: What Cadence tags are set on my cluster's data centre?
  - id: getCFList_1
    intent: List monitored tables in a data centre
    question: Which Cassandra tables are being monitored in my cluster's data centre?
  - id: getElasticsearchIndexNames_1
    intent: List Elasticsearch indices (legacy)
    question: What Elasticsearch indices are monitored on my cluster's data centre?
  - id: getIndicator_1
    intent: Get cluster health indicators for a data centre
    question: How healthy is my cluster's data centre according to the health indicators?
  - id: getOpenSearchIndexNames_1
    intent: List OpenSearch indices in a data centre
    question: Which OpenSearch indices are monitored in my cluster's data centre?
  - id: getPagedUserDefinedMetricsSet_1
    intent: Get paged monitoring metrics for a data centre
    question: Can I page through monitoring metrics for a data centre?
  phrasing_ops: 10
  slug: instaclustr-monitoring-api-data-centre-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to monitoring nodes of provisioned clusters
  name: Instaclustr Monitoring API - Node API
  phrasing_intents:
  - id: getNodeMetrics
    intent: Get monitoring metrics for a node
    question: How do I pull CPU and memory metrics for one node?
  - id: getCadenceDomainList_2
    intent: List Cadence domains on a node
    question: Which Cadence domains exist on a cluster node?
  - id: getCadenceTagList_2
    intent: List Cadence tags on a node
    question: What Cadence tags are defined on a cluster node?
  - id: getCFList_2
    intent: List monitored tables on a node
    question: Which Cassandra tables are being monitored on a node?
  - id: getElasticsearchIndexNames_2
    intent: List Elasticsearch indices (legacy)
    question: What Elasticsearch indices are monitored on a node, using the legacy endpoint?
  - id: getIndicator_2
    intent: Get cluster health indicators for a node
    question: How healthy is a single node in my cluster?
  - id: getOpenSearchIndexNames_2
    intent: List OpenSearch indices on a node
    question: Which OpenSearch indices are monitored on a node?
  - id: getPagedUserDefinedMetricsSet_2
    intent: Get paged monitoring metrics for a node
    question: Can I page through monitoring metrics for a node?
  phrasing_ops: 10
  slug: instaclustr-monitoring-api-node-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operation related to reloading nodes.
  name: Instaclustr Node Reload API
  phrasing_intents:
  - id: getLatestReloadOperationForCluster
    intent: Get the latest reload on each node
    question: When was each node in my cluster last reloaded?
  - id: getLatestNodeReloadOperation
    intent: Get the latest reload on one node
    question: What was the last reload operation on a single node?
  - id: generateNodeReloadOperation
    intent: Reload a node to pick up config changes
    question: How do I reload a node so config changes take effect without a full restart?
  phrasing_ops: 3
  slug: instaclustr-node-reload-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: The OpenSearch Egress Rules V2 API from Instaclustr — 3 operation(s) for opensearch egress rules v2.
  name: Instaclustr OpenSearch Egress Rules V2 API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesOpensearchClusterByClusterIdEgressRulesV2
    intent: List OpenSearch egress rules
    question: Which egress rules are applied to my OpenSearch cluster?
  - id: postClusterManagementV2ResourcesApplicationsOpensearchEgressRulesV2
    intent: Allow a webhook to egress from OpenSearch
    question: How do I let an alerting webhook reach its destination from OpenSearch?
  - id: getClusterManagementV2ResourcesApplicationsOpensearchEgressRulesV2ByEgressRuleId
    intent: Get an OpenSearch egress rule
    question: What host and source does a specific OpenSearch egress rule use?
  - id: deleteClusterManagementV2ResourcesApplicationsOpensearchEgressRulesV2ByEgressRuleId
    intent: Remove an OpenSearch egress rule
    question: How do I block a webhook from egressing from OpenSearch?
  phrasing_ops: 4
  slug: instaclustr-opensearch-egress-rules-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to managing external S3 buckets with read-only access for OpenSearch clusters.
  name: Instaclustr OpenSearch External S3 Bucket V2 API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesOpensearchClusterByClusterIdExternalS3BucketsV2
    intent: List external S3 buckets on an OpenSearch cluster
    question: Which external S3 buckets have read-only access to my OpenSearch cluster?
  - id: postClusterManagementV2ResourcesApplicationsOpensearchExternalS3BucketsV2
    intent: Attach an external S3 bucket to an OpenSearch cluster
    question: How do I let my OpenSearch cluster read from an external S3 bucket?
  - id: getClusterManagementV2ResourcesApplicationsOpensearchExternalS3BucketsV2ByExternalS3BucketId
    intent: Get an external S3 bucket configuration
    question: What are the settings of a particular external S3 bucket on my OpenSearch cluster?
  - id: deleteClusterManagementV2ResourcesApplicationsOpensearchExternalS3BucketsV2ByExternalS3BucketId
    intent: Remove an external S3 bucket from an OpenSearch cluster
    question: How do I stop an OpenSearch cluster from reading an external S3 bucket?
  phrasing_ops: 4
  slug: instaclustr-opensearch-external-s3-bucket-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: The OpenSearch Provisioning V2 API from Instaclustr — 10 operation(s) for opensearch provisioning v2.
  name: Instaclustr OpenSearch Provisioning V2 API
  phrasing_intents:
  - id: listOpenSearchClusterBackupsV2
    intent: List recent OpenSearch backup events
    question: Which nodes in my OpenSearch cluster backed up or restored recently?
  - id: getClusterManagementV2DataSourcesApplicationsOpensearchCompatibleNodeSizesV2
    intent: List OpenSearch node sizes
    question: What node sizes can I use when provisioning an OpenSearch cluster?
  - id: getClusterManagementV2DataSourcesApplicationsOpensearchCompatibleVersionsV2ByVersion
    intent: List versions compatible with an OpenSearch version
    question: Which OpenSearch versions can I restore to from a given OpenSearch version?
  - id: getClusterManagementV2DataSourcesApplicationsOpensearchVectorIndexBuilderCompatibleNodeSizesV2
    intent: List node sizes for the vector index builder
    question: What node sizes can I use for the OpenSearch vector index builder?
  - id: getClusterManagementV2DataSourcesApplicationsOpensearchVersionsV2
    intent: List OpenSearch versions
    question: Which OpenSearch versions are available for provisioning?
  - id: getClusterManagementV2OperationsApplicationsOpensearchClustersV2ByClusterIdCertificateV2
    intent: Download an OpenSearch cluster certificate
    question: How do I download the X.509 certificate authority for my OpenSearch cluster?
  - id: postClusterManagementV2OperationsApplicationsOpensearchClustersV2ByClusterIdTriggerBackupV2
    intent: Trigger a manual OpenSearch backup
    question: Can I trigger a backup of my OpenSearch cluster on demand?
  - id: postClusterManagementV2OperationsApplicationsOpensearchRestoreV2
    intent: Restore an OpenSearch cluster
    question: How do I restore an OpenSearch cluster from a backup?
  phrasing_ops: 12
  slug: instaclustr-opensearch-provisioning-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to Organization Management.<br><br>These endpoints require an Organization Management API key. Organization API keys can be retrieved any time from the <a href='https://console2.ins
  name: Instaclustr Organization Management API
  phrasing_intents:
  - id: getOrganisationsV2ByOrganisationIdContracts
    intent: Get an organization's contract details
    question: What contract does an organization have with Instaclustr?
  - id: getOrganisationsV2ByOrganisationIdMuUsage
    intent: Get management unit usage for an organization
    question: How many management units has an organization used?
  - id: getLinkedAccounts
    intent: List accounts linked to an organization
    question: Which accounts are linked to an organization?
  - id: createAccount
    intent: Create an account under an organization
    question: How do I add a new account to an organization?
  - id: removeAccount
    intent: Unlink an account from an organization
    question: How do I unlink an account from an organization?
  - id: listUserActions
    intent: List user actions across an organization and its accounts
    question: Who created or deleted clusters in my organization?
  phrasing_ops: 6
  slug: instaclustr-organization-management-api-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to PostgreSQL configuration properties.
  name: Instaclustr PostgreSQL Configuration V2 API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesPostgresqlClusterByClusterIdConfigurations
    intent: List PostgreSQL cluster configurations
    question: Which PostgreSQL configuration properties are applied to my cluster?
  - id: postClusterManagementV2ResourcesApplicationsPostgresqlConfigurationsV2
    intent: Create a PostgreSQL cluster configuration
    question: How do I add a new PostgreSQL configuration property to a cluster?
  - id: getClusterManagementV2ResourcesApplicationsPostgresqlConfigurationsV2ByConfigurationId
    intent: Get a PostgreSQL cluster configuration
    question: What value is a specific PostgreSQL configuration property set to?
  - id: putClusterManagementV2ResourcesApplicationsPostgresqlConfigurationsV2ByConfigurationId
    intent: Update a PostgreSQL cluster configuration
    question: How do I change the value of an existing PostgreSQL configuration property?
  - id: deleteClusterManagementV2ResourcesApplicationsPostgresqlConfigurationsV2ByConfigurationId
    intent: Reset a PostgreSQL cluster configuration to default
    question: How do I restore a PostgreSQL configuration property to its default value?
  phrasing_ops: 5
  slug: instaclustr-postgresql-configuration-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to PostgreSQL.
  name: Instaclustr PostgreSQL Operations API
  phrasing_intents:
  - id: getClusterManagementV2OperationsApplicationsPostgresqlClustersV2ByClusterIdReload
    intent: Get the latest reload on each node
    question: What did each node in my cluster reload most recently?
  - id: putClusterManagementV2OperationsApplicationsPostgresqlClustersV2ByClusterIdUpdateDefaultUserPassword
    intent: Reset the default PostgreSQL user password
    question: How do I rotate the default postgres user password on a cluster?
  - id: getClusterManagementV2OperationsApplicationsPostgresqlClustersByClusterIdCertificateV3
    intent: Download PostgreSQL cluster CA certificates
    question: Where do I get the X.509 CA certificates for a PostgreSQL cluster?
  - id: postClusterManagementV2OperationsApplicationsPostgresqlClustersByClusterIdExtensionsCreateByExtensionNameV1
    intent: Instantiate a PostgreSQL extension on databases
    question: How do I enable a PostgreSQL extension on specific databases?
  - id: postClusterManagementV2OperationsApplicationsPostgresqlClustersByClusterIdExtensionsDropByExtensionNameV1
    intent: Drop a PostgreSQL extension from databases
    question: How do I remove a PostgreSQL extension from some databases?
  - id: deleteClusterManagementV2OperationsApplicationsPostgresqlClustersByClusterIdSnapshotsByClusterSnapshotIdV1
    intent: Delete an ad-hoc PostgreSQL snapshot
    question: How do I delete an ad-hoc FSxN snapshot of a PostgreSQL cluster?
  - id: postClusterManagementV2OperationsApplicationsPostgresqlClustersByClusterIdTriggerBackupV3
    intent: Trigger a manual cluster backup
    question: How do I force a backup of my PostgreSQL cluster right now?
  - id: getClusterManagementV2OperationsApplicationsPostgresqlNodesV2ByNodeIdReload
    intent: Get a PostgreSQL node reload operation
    question: What is the result of the reload operation on a PostgreSQL node?
  phrasing_ops: 10
  slug: instaclustr-postgresql-operations-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to managing a Postgresql cluster
  name: Instaclustr PostgreSQL Provisioning V2 API
  phrasing_intents:
  - id: listPostgreSQLClusterBackupsV2
    intent: List recent PostgreSQL backup events
    question: Which backups and restores have happened on my PostgreSQL cluster in the last 7 days?
  - id: getClusterManagementV2DataSourcesApplicationsPostgresqlCompatibleNodeSizesV2
    intent: List node sizes compatible with PostgreSQL
    question: What node sizes can I use for a PostgreSQL cluster with PgBouncer?
  - id: getClusterManagementV2DataSourcesApplicationsPostgresqlCompatibleVersionsV2ByVersion
    intent: List applications compatible with a PostgreSQL version
    question: Which application versions work with a specific PostgreSQL version?
  - id: getClusterManagementV2DataSourcesApplicationsPostgresqlVersionsV2
    intent: List PostgreSQL versions available
    question: Which PostgreSQL versions can I provision?
  - id: postClusterManagementV2ResourcesApplicationsPostgresqlClustersV2
    intent: Create a PostgreSQL cluster
    question: How do I provision a new PostgreSQL cluster?
  - id: getPostgreSQLClusterV2
    intent: Get a PostgreSQL cluster's details
    question: What are the details of my PostgreSQL cluster?
  - id: putClusterManagementV2ResourcesApplicationsPostgresqlClustersV2ByClusterId
    intent: Update a PostgreSQL cluster
    question: How do I change the backup retention on an existing PostgreSQL cluster?
  - id: deleteClusterManagementV2ResourcesApplicationsPostgresqlClustersV2ByClusterId
    intent: Delete a PostgreSQL cluster
    question: How do I delete an active PostgreSQL cluster?
  phrasing_ops: 8
  slug: instaclustr-postgresql-provisioning-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operation to fetch pricing information. These endpoints do not require any API keys to access. These are publicly available information.
  name: Instaclustr Pricing information - Node sizes API
  phrasing_intents:
  - id: getEnabledNodesPricing
    intent: List node size pricing
    question: What does each node size cost?
  phrasing_ops: 1
  slug: instaclustr-pricing-information-node-sizes-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to Private Link / Private Service Connect Endpoint addresses
  name: Instaclustr Private Link Private Service Connect Endpoint Addresses V2 API
  phrasing_intents:
  - id: getClusterManagementV2ResourcesPrivateLinkPrivateServiceConnectEndpointAddressesV2ByClusterDataCenterId
    intent: Get Private Link endpoint addresses for a data center
    question: What Private Link endpoint addresses are set on a cluster data center?
  - id: postClusterManagementV2ResourcesPrivateLinkPrivateServiceConnectEndpointAddressesV2ByClusterDataCenterId
    intent: Set Private Link endpoint addresses for a data center
    question: How do I set Private Link endpoint addresses on a cluster data center?
  phrasing_ops: 2
  slug: instaclustr-private-link-private-service-connect-endpoint-addresses-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: The Redis Provisioning V2 API from Instaclustr — 8 operation(s) for redis provisioning v2.
  name: Instaclustr Redis Provisioning V2 API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesApplicationsRedisClustersV2ByClusterIdListBackupsV2
    intent: List recent Redis cluster backup events
    question: What backup events have happened on my Redis cluster recently?
  - id: getClusterManagementV2DataSourcesApplicationsRedisCompatibleNodeSizesV2
    intent: List node sizes compatible with Redis
    question: Which node sizes can I use for a Redis cluster?
  - id: getClusterManagementV2DataSourcesApplicationsRedisVersionsV2
    intent: List Redis versions available
    question: Which Redis versions can I provision?
  - id: getClusterManagementV2OperationsApplicationsRedisClustersV2ByClusterIdCertificateV2
    intent: Download a Redis cluster's CA certificates
    question: How do I download the X.509 certificate authority certificates for a Redis cluster?
  - id: postClusterManagementV2OperationsApplicationsRedisClustersV2ByClusterIdTriggerBackupV2
    intent: Trigger a manual backup of a Redis cluster
    question: Can I force a backup of my Redis cluster on demand?
  - id: postClusterManagementV2OperationsApplicationsRedisRestoreV2
    intent: Restore a Redis cluster from a backup
    question: How do I restore a Redis cluster to a point in time?
  - id: postClusterManagementV2ResourcesApplicationsRedisClustersV2
    intent: Create a Redis cluster
    question: How do I provision a new Redis cluster?
  - id: getClusterManagementV2ResourcesApplicationsRedisClustersV2ByClusterId
    intent: Get a Redis cluster's details
    question: What are the details of my Redis cluster?
  phrasing_ops: 10
  slug: instaclustr-redis-provisioning-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: The Redis User V2 API from Instaclustr — 3 operation(s) for redis user v2.
  name: Instaclustr Redis User V2 API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesRedisClusterByClusterIdUsersV2
    intent: List Redis users on a cluster
    question: Which Redis users exist on my Redis cluster?
  - id: postClusterManagementV2ResourcesApplicationsRedisUsersV2
    intent: Create a Redis user
    question: How do I create a Redis user with a password and permissions?
  - id: getClusterManagementV2ResourcesApplicationsRedisUsersV2ByRedisUserId
    intent: Get a Redis user
    question: What permissions does a particular Redis user have?
  - id: putClusterManagementV2ResourcesApplicationsRedisUsersV2ByRedisUserId
    intent: Change a Redis user's password
    question: How do I rotate the password for an existing Redis user?
  - id: deleteClusterManagementV2ResourcesApplicationsRedisUsersV2ByRedisUserId
    intent: Delete a Redis user
    question: How do I remove a Redis user from a cluster?
  phrasing_ops: 5
  slug: instaclustr-redis-user-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations and information related to resizing clusters.
  name: Instaclustr Resize Operations V2 API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesClusterDataCentresV2ByClusterDataCentreIdResizeCompatibleNodeSizesV2
    intent: List node sizes compatible with a resize
    question: Which node sizes can I resize a cluster data centre to?
  - id: listResizeOperationsV2
    intent: List resize operations on a cluster data centre
    question: What resize operations are running on a cluster data centre?
  - id: deleteClusterManagementV2OperationsResizeOperationsV2ByOperationIdCancelV2
    intent: Cancel a cluster data centre resize
    question: How do I cancel a resize in progress on a cluster data centre?
  phrasing_ops: 3
  slug: instaclustr-resize-operations-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to scaling a cluster. Includes adding a new data centre and resizing a cluster.
  name: Instaclustr Scale Cluster API
  phrasing_intents:
  - id: addClusterDataCentre
    intent: Add a data centre to a cluster
    question: How do I add a new data centre to an existing Instaclustr cluster?
  - id: getResizeOps
    intent: List resize operations for a data centre
    question: What resize operations are running on a cluster data centre?
  - id: resizeDataCentre
    intent: Resize nodes in a data centre
    question: How do I scale up the CPU and memory of nodes in a cluster data centre?
  - id: getNodeSizeForResize
    intent: List node sizes valid for resizing
    question: Which node sizes can I resize a data centre's nodes to?
  - id: getResizeOperationDetails
    intent: Get a resize operation's details
    question: What is the status of a specific resize operation on a data centre?
  - id: cancelResizeCDCOperation
    intent: Cancel a resize operation
    question: How do I stop a resize operation on a cluster data centre?
  phrasing_ops: 6
  slug: instaclustr-scale-cluster-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: 'Operations related to service user management.<br>Service Users are API-only users. Service Users are created in, and have access to, a single account. This account is the account associated with the '
  name: Instaclustr Service User Management API
  phrasing_intents:
  - id: getServiceUsers
    intent: List service users
    question: Which service users exist in my account?
  - id: createServiceUser
    intent: Create a service user
    question: How do I create a service user with an email and role?
  - id: getServiceUser
    intent: Get a service user
    question: What role and administrators does a service user have?
  - id: updateServiceUser
    intent: Update a service user
    question: How do I change a service user's role or administrators?
  - id: deactivateServiceUser
    intent: Deactivate a service user
    question: How do I deactivate a service user account?
  - id: generateApiKey
    intent: Generate a service user's API key
    question: How do I generate an API key for a service user?
  - id: revokeApiKey
    intent: Revoke a service user's API key
    question: How do I revoke a service user's API key?
  - id: updateIpRestrictions
    intent: Restrict a service user's API key to IP ranges
    question: How do I limit a service user's API key to certain IP ranges?
  phrasing_ops: 9
  slug: instaclustr-service-user-management-api-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: The Terraform Import V2 API from Instaclustr — 1 operation(s) for terraform import v2.
  name: Instaclustr Terraform Import V2 API
  phrasing_intents:
  - id: getClusterManagementV2OperationsGenerateTerraformCodeV2
    intent: Download Terraform config for provisioned resources
    question: Can I download Terraform configuration files for resources I've provisioned?
  phrasing_ops: 1
  slug: instaclustr-terraform-import-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to the user actions
  name: Instaclustr User Actions V3 API
  phrasing_intents:
  - id: getClusterManagementV2OperationsUserActionsV3
    intent: List user actions on clusters
    question: What actions have users taken on my clusters?
  phrasing_ops: 1
  slug: instaclustr-user-actions-v3-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to user management. Several operations implement the <a href='http://www.simplecloud.info/#Specification' target='_blank'>SCIM 2.0 protocol</a>.<br><br>
  name: Instaclustr User Management and SCIM 2.0 API
  phrasing_intents:
  - id: getGroups
    intent: List SCIM groups
    question: Which Instaclustr accounts and organizations can my API key see?
  - id: getGroup
    intent: Get a SCIM group
    question: How do I look up one Instaclustr account by its ID?
  - id: updateGroup
    intent: Add or remove users from a group
    question: How do I provision a SCIM user into an account?
  - id: getUsers
    intent: List SCIM users
    question: Which users has my API key provisioned?
  - id: createUser_1
    intent: Provision a SCIM user
    question: How do I add a new user to Instaclustr through SCIM?
  - id: getUser
    intent: Get a SCIM user
    question: How do I look up a provisioned user by username?
  - id: updateUser
    intent: Replace a SCIM user's details
    question: How do I fully overwrite a provisioned SCIM user's details?
  - id: patchUser
    intent: Deactivate or patch a SCIM user
    question: How do I deactivate a provisioned user and unlink them from groups?
  phrasing_ops: 11
  slug: instaclustr-user-management-and-scim-2-0-api-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: The Valkey Provisioning V2 API from Instaclustr — 8 operation(s) for valkey provisioning v2.
  name: Instaclustr Valkey Provisioning V2 API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesApplicationsValkeyClustersV2ByClusterIdListBackupsV2
    intent: List recent Valkey backup events
    question: What backup events have happened on my Valkey cluster recently?
  - id: getClusterManagementV2DataSourcesApplicationsValkeyCompatibleNodeSizesV2
    intent: List node sizes compatible with Valkey
    question: Which node sizes can I use for a Valkey cluster?
  - id: getClusterManagementV2DataSourcesApplicationsValkeyVersionsV2
    intent: List available Valkey versions
    question: Which Valkey versions are available to deploy?
  - id: getClusterManagementV2OperationsApplicationsValkeyClustersV2ByClusterIdCertificateV2
    intent: Download a Valkey cluster's CA certificates
    question: Where do I get the X.509 certificate authority certificates for a Valkey cluster?
  - id: postClusterManagementV2OperationsApplicationsValkeyClustersV2ByClusterIdTriggerBackupV2
    intent: Manually trigger a Valkey backup
    question: How do I force a backup of my Valkey cluster right now?
  - id: postClusterManagementV2OperationsApplicationsValkeyRestoreV2
    intent: Restore a Valkey cluster from a backup
    question: How do I restore a Valkey cluster from a backup?
  - id: postClusterManagementV2ResourcesApplicationsValkeyClustersV2
    intent: Create a Valkey cluster
    question: How do I create a new Valkey cluster?
  - id: getClusterManagementV2ResourcesApplicationsValkeyClustersV2ByClusterId
    intent: Get a Valkey cluster's details
    question: What are the details of my Valkey cluster?
  phrasing_ops: 10
  slug: instaclustr-valkey-provisioning-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: The Valkey User V2 API from Instaclustr — 3 operation(s) for valkey user v2.
  name: Instaclustr Valkey User V2 API
  phrasing_intents:
  - id: getClusterManagementV2DataSourcesValkeyClusterByClusterIdUsersV2
    intent: List Valkey users on a cluster
    question: Which Valkey users exist on my cluster?
  - id: postClusterManagementV2ResourcesApplicationsValkeyUsersV2
    intent: Create a Valkey user
    question: How do I create a Redis user on a Valkey cluster?
  - id: getClusterManagementV2ResourcesApplicationsValkeyUsersV2ByValkeyUserId
    intent: Get a Valkey user's details
    question: What permissions does a specific Valkey user have?
  - id: putClusterManagementV2ResourcesApplicationsValkeyUsersV2ByValkeyUserId
    intent: Change a Valkey user's password
    question: How do I rotate the password of a Redis user?
  - id: deleteClusterManagementV2ResourcesApplicationsValkeyUsersV2ByValkeyUserId
    intent: Delete a Valkey user
    question: How do I remove a Redis user from a Valkey cluster?
  phrasing_ops: 5
  slug: instaclustr-valkey-user-v2-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to VPC Peering.
  name: Instaclustr VPC Peering API
  phrasing_intents:
  - id: getVpcPeeringConnectionsInfo
    intent: List VPC peering connections
    question: Which VPC peering connections exist for my cluster data centre?
  - id: createVpcPeeringConnection
    intent: Request a VPC peering connection
    question: How do I peer my cluster's VPC with another VPC?
  - id: getVpcPeeringConnectionInfo
    intent: Get a VPC peering connection
    question: What are the details of one VPC peering connection?
  - id: updateVpcPeeringConnection
    intent: Update a VPC peering connection's networks
    question: How do I change the subnets used by an existing VPC peering connection?
  - id: deleteVpcPeeringConnection
    intent: Delete a VPC peering connection
    question: How do I delete a VPC peering request or connection?
  phrasing_ops: 5
  slug: instaclustr-vpc-peering-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to backing up and restoring a cluster
  name: Instaclustr Backup And Restore API
  phrasing_intents:
  - id: listClusterEvents
    intent: List backup and restore events for a cluster
    question: Which backups and restores have run on my cluster in the last 7 days?
  - id: triggerBackup
    intent: Trigger a cluster-wide backup
    question: How do I take a full backup of every node in my cluster at once?
  - id: triggerRestore
    intent: Restore a cluster from a backup
    question: How do I restore a cluster from a backup?
  phrasing_ops: 3
  slug: instaclustr-backup-and-restore-api
- baseURL: https://api.instaclustr.com
  baseurl_source: declared
  description: Operations related to encryption keys.
  name: Instaclustr Encryptionkey API
  phrasing_intents:
  - id: listAllKeys
    intent: List encryption keys
    question: Which AWS KMS keys have I added to Instaclustr?
  - id: provisionRequestHandler
    intent: Add an AWS KMS key
    question: How do I add an AWS KMS key to my Instaclustr account?
  - id: deleteEncryptionKey
    intent: Delete an encryption key
    question: How do I remove an encryption key from my account?
  - id: validateKeyHandler
    intent: Validate an encryption key
    question: Is a given KMS key still valid?
  phrasing_ops: 4
  slug: instaclustr-encryptionkey-api
artifact_total: 175
common:
- group: other
  href: https://artifacts.apis.io/instaclustr/capabilities/instaclustr-capability-edges.yml
  title: Instaclustr Business Capability Map
  type: CapabilityMap
  url: capabilities/instaclustr-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/instaclustr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/instaclustr/agentic-access/instaclustr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/instaclustr-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/instaclustr/rate-limits/instaclustr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/instaclustr-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/instaclustr/rules/instaclustr-rules.yml
  title: ''
  type: Spectral
  url: rules/instaclustr-rules.yml
- group: design
  href: https://artifacts.apis.io/instaclustr/json-ld/instaclustr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/instaclustr-context.jsonld
- group: design
  href: https://artifacts.apis.io/instaclustr/vocabulary/instaclustr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/instaclustr-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/instaclustr/data-model/instaclustr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/instaclustr-data-model.yml
- group: design
  href: https://artifacts.apis.io/instaclustr/conventions/instaclustr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/instaclustr-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://instaclustr.redoc.ly/Deprecated/
- group: design
  href: https://artifacts.apis.io/instaclustr/lifecycle/instaclustr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/instaclustr-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/instaclustr/errors/instaclustr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/instaclustr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/instaclustr/conformance/instaclustr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/instaclustr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/instaclustr/llms/instaclustr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/instaclustr-llms.txt
- group: auth
  href: https://artifacts.apis.io/instaclustr/well-known/instaclustr-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/instaclustr-status-security.txt
- group: agent
  href: https://artifacts.apis.io/instaclustr/well-known/instaclustr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/instaclustr-well-known.yml
- group: other
  href: https://artifacts.apis.io/instaclustr/hosts/instaclustr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/instaclustr-hosts.yml
- group: build
  href: https://artifacts.apis.io/instaclustr/integrations/instaclustr-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/instaclustr-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/instaclustr/vendors/instaclustr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/instaclustr-vendors.yml
- group: build
  href: https://artifacts.apis.io/instaclustr/packages/instaclustr-packages.yml
  title: ''
  type: SDKs
  url: packages/instaclustr-packages.yml
- group: build
  href: https://artifacts.apis.io/instaclustr/packages/instaclustr-packages.yml
  title: ''
  type: Packages
  url: packages/instaclustr-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.instaclustr.com/
- group: auth
  href: https://artifacts.apis.io/instaclustr/authentication/instaclustr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/instaclustr-authentication.yml
- group: auth
  href: https://artifacts.apis.io/instaclustr/security/instaclustr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/instaclustr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.instaclustr.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.instaclustr.com/support/documentation/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.api.instaclustr.com/
- group: company
  title: ''
  type: Blog
  url: https://www.instaclustr.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/instaclustr
- group: start
  title: ''
  type: Login
  url: https://console2.instaclustr.com/login
- group: start
  title: ''
  type: SignUp
  url: https://console2.instaclustr.com/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://www.instaclustr.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.instaclustr.com/policies/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.instaclustr.com/policies/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://support.instaclustr.com/hc/en-us
- group: other
  href: https://artifacts.apis.io/instaclustr/eligibility/instaclustr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/instaclustr-eligibility.yml
created: '2026-10-13'
description: NetApp Instaclustr is a managed platform for open source data infrastructure, running and supporting Apache Kafka, Kafka Connect, Apache Cassandra, PostgreSQL, OpenSearch, ClickHouse, Valkey and Cadence clusters in its own cloud accounts or in a customer's cloud (Bring Your Own Cloud). Its public Instaclustr API at api.instaclustr.com provides cluster management (provisioning, firewall rules, peering, users, backups, maintenance events), monitoring metrics, user/organization management with SCIM 2.0, and an MCP Gateway product for AI agents. Instaclustr is part of NetApp.
finops:
- has_sources: true
  method: derived
  name: Instaclustr Finops
  primary_unit: ''
  service_category: ''
  slug: instaclustr-finops
  template: true
image: https://www.instaclustr.com/wp-content/uploads/Insta_Website_Social-Share-Thumbnail_rebrand.png
json_schemas:
- name: AccountAwsEncryptionKeysV2
  property_count: 2
  slug: instaclustr-account-aws-encryption-keys-v2
- name: AccountAwsVpcPeersV2
  property_count: 2
  slug: instaclustr-account-aws-vpc-peers-v2
- name: AccountAzureVnetPeersV2
  property_count: 2
  slug: instaclustr-account-azure-vnet-peers-v2
- name: AccountClustersV2
  property_count: 2
  slug: instaclustr-account-clusters-v2
- name: ApacheZookeeperClusterV2
  property_count: 10
  slug: instaclustr-apache-zookeeper-cluster-v2
- name: ApplicationVersionListV2
  property_count: 1
  slug: instaclustr-application-version-list-v2
- name: AwsByocTemplateListV1
  property_count: 2
  slug: instaclustr-aws-byoc-template-list-v1
- name: AwsEncryptionKeyV2
  property_count: 6
  slug: instaclustr-aws-encryption-key-v2
- name: AwsEndpointDnsNamesV2
  property_count: 2
  slug: instaclustr-aws-endpoint-dns-names-v2
- name: AwsEndpointServiceNamesV2
  property_count: 2
  slug: instaclustr-aws-endpoint-service-names-v2
- name: AwsEndpointServicePrincipalsRequest
  property_count: 2
  slug: instaclustr-aws-endpoint-service-principals-request
- name: AwsEndpointServicePrincipalsResponse
  property_count: 1
  slug: instaclustr-aws-endpoint-service-principals-response
- name: AwsFsxOntapFileSystemV2
  property_count: 6
  slug: instaclustr-aws-fsx-ontap-file-system-v2
- name: AwsFsxOntapFilesystemCredentialsRequestV2
  property_count: 3
  slug: instaclustr-aws-fsx-ontap-filesystem-credentials-request-v2
- name: AwsFsxOntapFilesystemRegistrationV2
  property_count: 2
  slug: instaclustr-aws-fsx-ontap-filesystem-registration-v2
- name: AwsPrefixListFirewallRuleV1
  property_count: 6
  slug: instaclustr-aws-prefix-list-firewall-rule-v1
- name: AwsPrefixListFirewallRulesV1
  property_count: 2
  slug: instaclustr-aws-prefix-list-firewall-rules-v1
- name: AwsSecurityGroupFirewallRuleV2
  property_count: 6
  slug: instaclustr-aws-security-group-firewall-rule-v2
- name: AwsSecurityGroupFirewallRulesV2
  property_count: 2
  slug: instaclustr-aws-security-group-firewall-rules-v2
- name: AwsVpcPeerUpdateV2
  property_count: 1
  slug: instaclustr-aws-vpc-peer-update-v2
- name: AwsVpcPeerV2
  property_count: 9
  slug: instaclustr-aws-vpc-peer-v2
- name: AzurePrivateLinkServiceSubscription
  property_count: 5
  slug: instaclustr-azure-private-link-service-subscription
- name: Root Type for AzureVnetPeerV2
  property_count: 13
  slug: instaclustr-azure-vnet-peer-v2
- name: BundleCompatibilityResponseSchema
  property_count: 17
  slug: instaclustr-bundle-compatibility-response-schema
- name: BundleUserCreateRequest
  property_count: 4
  slug: instaclustr-bundle-user-create-request
- name: BundleUserDeleteRequest
  property_count: 1
  slug: instaclustr-bundle-user-delete-request
- name: BundleUserResetPasswordRequest
  property_count: 3
  slug: instaclustr-bundle-user-reset-password-request
- name: ByocAwsProviderAccountSetupV1
  property_count: 11
  slug: instaclustr-byoc-aws-provider-account-setup-v1
- name: CadenceClusterV2
  property_count: 19
  slug: instaclustr-cadence-cluster-v2
- name: CassandraClusterV2
  property_count: 16
  slug: instaclustr-cassandra-cluster-v2
- name: ClickHouseIntegrationS3Fsxn
  property_count: 5
  slug: instaclustr-click-house-integration-s3-fsxn
- name: CloudProviderNodeSizesListV2
  property_count: 1
  slug: instaclustr-cloud-provider-node-sizes-list-v2
- name: ClusterAllAwsSecurityGroupFirewallRulesV2
  property_count: 4
  slug: instaclustr-cluster-all-aws-security-group-firewall-rules-v2
- name: ClusterDataCentreAllAwsPrefixListFirewallRulesV1
  property_count: 4
  slug: instaclustr-cluster-data-centre-all-aws-prefix-list-firewall-rules-v1
- name: ClusterDetailsResponseForTerraformImport
  property_count: 17
  slug: instaclustr-cluster-details-response-for-terraform-import
- name: ClusterProvisioningRequest
  property_count: 18
  slug: instaclustr-cluster-provisioning-request
- name: DataCentreRequest
  property_count: 8
  slug: instaclustr-data-centre-request
- name: Type for EncryptionKeyValidationResponse
  property_count: 3
  slug: instaclustr-encryption-key-validation-response-v2
- name: FsxnAdminCredentialResponseV2
  property_count: 3
  slug: instaclustr-fsxn-admin-credential-response-v2
- name: GenericResponse
  property_count: 1
  slug: instaclustr-generic-response
- name: IamPrincipalArnV2
  property_count: 4
  slug: instaclustr-iam-principal-arn-v2
- name: IamPrincipalArnsV2
  property_count: 2
  slug: instaclustr-iam-principal-arns-v2
- name: KafkaAclListV2
  property_count: 4
  slug: instaclustr-kafka-acl-list-v2
- name: KafkaAclListV3
  property_count: 5
  slug: instaclustr-kafka-acl-list-v3
- name: KafkaAclListsV2
  property_count: 2
  slug: instaclustr-kafka-acl-lists-v2
- name: KafkaClusterV2
  property_count: 30
  slug: instaclustr-kafka-cluster-v2
- name: KafkaClusterV3
  property_count: 30
  slug: instaclustr-kafka-cluster-v3
- name: KafkaConnectClusterUpdateV2
  property_count: 4
  slug: instaclustr-kafka-connect-cluster-update-v2
- name: KafkaConnectClusterV2
  property_count: 12
  slug: instaclustr-kafka-connect-cluster-v2
- name: KafkaConnectMirrorSummariesV2
  property_count: 2
  slug: instaclustr-kafka-connect-mirror-summaries-v2
- name: KafkaConnectMirrorUpdateV2
  property_count: 1
  slug: instaclustr-kafka-connect-mirror-update-v2
- name: KafkaConnectMirrorV2
  property_count: 11
  slug: instaclustr-kafka-connect-mirror-v2
- name: KafkaRestProxyUserPasswordV2
  property_count: 1
  slug: instaclustr-kafka-rest-proxy-user-password-v2
- name: KafkaRestProxyUserSummariesV2
  property_count: 2
  slug: instaclustr-kafka-rest-proxy-user-summaries-v2
- name: KafkaSchemaRegistryUserPasswordV2
  property_count: 1
  slug: instaclustr-kafka-schema-registry-user-password-v2
- name: KafkaSchemaRegistryUserSummariesV2
  property_count: 2
  slug: instaclustr-kafka-schema-registry-user-summaries-v2
- name: KafkaTieredStorageClusterLevelValidationResponse
  property_count: 1
  slug: instaclustr-kafka-tiered-storage-cluster-level-validation-response
- name: KafkaTieredStorageStatus
  property_count: 3
  slug: instaclustr-kafka-tiered-storage-status
- name: KafkaTieredStorageTopicNames
  property_count: 1
  slug: instaclustr-kafka-tiered-storage-topic-names
- name: KafkaTieredStorageTopicValidationResponse
  property_count: 2
  slug: instaclustr-kafka-tiered-storage-topic-validation-response
- name: KafkaTopicUpdateV3
  property_count: 2
  slug: instaclustr-kafka-topic-update-v3
- name: KafkaTopicV2
  property_count: 6
  slug: instaclustr-kafka-topic-v2
- name: KafkaTopicV3
  property_count: 7
  slug: instaclustr-kafka-topic-v3
- name: KafkaUserUpdateV2
  property_count: 6
  slug: instaclustr-kafka-user-update-v2
- name: KafkaUserUpdateV3
  property_count: 7
  slug: instaclustr-kafka-user-update-v3
- name: KafkaUserUpdateV4
  property_count: 7
  slug: instaclustr-kafka-user-update-v4
- name: KafkaUserV2
  property_count: 7
  slug: instaclustr-kafka-user-v2
- name: KafkaUserV3
  property_count: 8
  slug: instaclustr-kafka-user-v3
- name: KafkaUserV4
  property_count: 7
  slug: instaclustr-kafka-user-v4
- name: ModifyAwsEndpointServicePrincipalsRequest
  property_count: 3
  slug: instaclustr-modify-aws-endpoint-service-principals-request
- name: OpenSearchClusterV2
  property_count: 47
  slug: instaclustr-open-search-cluster-v2
- name: PostgresqlClusterV2
  property_count: 16
  slug: instaclustr-postgresql-cluster-v2
jsonld:
- class_count: 120
  name: Instaclustr Context
  property_count: 277
  slug: instaclustr-context
layout: provider
modified: '2026-10-13'
name: Instaclustr
nav: Providers
network: true
overview: 'Instaclustr publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 93 APIs, including Account Cluster List V2 API, Apache Cassandra Provisioning V2 API, Apache Kafka ACL V2 API, and 90 more. Tagged areas include Company, Apache Kafka, Apache Cassandra, PostgreSQL, and OpenSearch.


  The Instaclustr catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Instaclustr''s developer surface includes authentication, documentation, API reference, engineering blog, signup flow, pricing, support, and 29 more developer resources.'
plans:
- name: Instaclustr Plans Pricing
  plan_count: 0
  slug: instaclustr-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 3
  name: Instaclustr Rate Limits
  slug: instaclustr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Instaclustr API Rules
  rule_count: 11
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 4
  slug: instaclustr-rules
score:
  band: strong
  composite: 54.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 51.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.73
  coverage:
    artifact_dirs: 35
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 70.5
    developer_ergonomics: 36.6
    discoverability: 83.9
    operational_transparency: 64.3
  previous_composite: 54.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 93
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/instaclustr/instaclustr-2026-11-03T133845.png
security:
- kind: authentication
  name: Instaclustr Authentication
  slug: instaclustr-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Instaclustr Domain Security
  slug: instaclustr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: instaclustr-kafka-health-check
  slug: instaclustr-kafka-health-check
  url: https://artifacts.apis.io/instaclustr/skills/instaclustr-kafka-health-check.md
- name: instaclustr-service-user-keys
  slug: instaclustr-service-user-keys
  url: https://artifacts.apis.io/instaclustr/skills/instaclustr-service-user-keys.md
slug: instaclustr
tags:
- Company
- Apache Kafka
- Apache Cassandra
- PostgreSQL
- OpenSearch
- ClickHouse
- Managed Database
- Data Streaming
- MCP
website: https://www.instaclustr.com
---
