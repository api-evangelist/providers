---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: ScyllaDB Agentic Access
  operation_count: 41
  slug: scylladb-agentic-access
  summary_line: 41 operations · 20 acting
api_count: 1
apis:
- description: Node-level administrative REST API exposing endpoints to check and update configuration, retrieve cluster-level and node-level information, and execute administrative operations. Exposed locally on po
  name: ScyllaDB Admin REST API
  slug: admin-rest-api
- baseURL: https://api.cloud.scylladb.com
  baseurl_source: declared
  description: The Account API from ScyllaDB — 5 operation(s) for account.
  name: ScyllaDB Account API
  slug: scylladb-account-api
- baseURL: https://api.cloud.scylladb.com
  baseurl_source: declared
  description: The Account Cluster Network API from ScyllaDB — 4 operation(s) for account cluster network.
  name: ScyllaDB Account Cluster Network API
  phrasing_intents:
  - id: createFirewallAllowedRule
    intent: Allow an IP address on a cluster's firewall
    question: How do I let a specific IP address connect to my cluster?
  - id: getFirewallAllowedRules
    intent: List a cluster's firewall allowed rules
    question: Which IP addresses are allowed to reach my cluster's firewall?
  - id: deleteFirewallAllowedRule
    intent: Remove a firewall allowed rule
    question: Can I block an IP address that's already allowed on my cluster?
  - id: getVPCPeeringList
    intent: List VPC peering connections for a cluster
    question: Which VPCs is my cluster peered with?
  - id: createVPCPeering
    intent: Create VPC peering to a cluster
    question: How do I peer my VPC with a ScyllaDB Cloud cluster?
  - id: getVPCPeeringInfo
    intent: Get a VPC peering connection
    question: What are the details of one VPC peering connection?
  - id: updateVPCPeering
    intent: Update a VPC peering connection
    question: Can I change the CIDR block of an existing VPC peering?
  - id: deleteVPCPeering
    intent: Delete a VPC peering connection
    question: Can I remove a VPC peering connection from my cluster?
  phrasing_ops: 8
  slug: scylladb-account-cluster-network-api
- baseURL: https://api.cloud.scylladb.com
  baseurl_source: declared
  description: The Account network cluster connection API from ScyllaDB — 2 operation(s) for account network cluster connection.
  name: ScyllaDB Account network cluster connection API
  phrasing_intents:
  - id: getConnections
    intent: List VPC connections to a cluster
    question: Which VPC connections exist between my cluster and my VPC?
  - id: createConnection
    intent: Create a VPC connection to a cluster
    question: How do I connect my VPC to a ScyllaDB cluster?
  - id: getConnection
    intent: Get a VPC connection
    question: What CIDR ranges does a specific VPC connection allow?
  - id: updateConnection
    intent: Update a VPC connection
    question: Can I change the CIDR ranges on an existing connection?
  - id: recreateConnection
    intent: Recreate a VPC connection
    question: Can I recreate a cluster connection's cloud objects and update its external ID?
  - id: deleteConnection
    intent: Delete a VPC connection
    question: How do I disconnect my VPC from a cluster?
  phrasing_ops: 6
  slug: scylladb-account-network-cluster-connection-api
- baseURL: https://api.cloud.scylladb.com
  baseurl_source: declared
  description: The Cluster API from ScyllaDB — 10 operation(s) for cluster.
  name: ScyllaDB Cluster API
  phrasing_intents:
  - id: getClusters
    intent: List clusters in an account
    question: Which ScyllaDB clusters belong to my account?
  - id: deleteCluster
    intent: Delete a cluster asynchronously
    question: How do I delete a cluster I no longer need?
  - id: resizeCluster
    intent: Resize a cluster's node count
    question: Can I scale a cluster up or down by changing the number of nodes?
  - id: updateDcScalingPolicy
    intent: Update a data center's scaling policy
    question: How do I change the instance types a data center scales to?
  - id: createCluster
    intent: Create a new cluster
    question: How do I spin up a new ScyllaDB cluster?
  - id: getClusterDetails
    intent: Get full details of one cluster
    question: What are the full details of a specific cluster?
  - id: getClusterNodes
    intent: List the nodes in a cluster
    question: Which nodes are running in my cluster?
  - id: getClusterDCs
    intent: List the data centers of a cluster
    question: Which data centers does my cluster span?
  phrasing_ops: 10
  slug: scylladb-cluster-api
- baseURL: https://api.cloud.scylladb.com
  baseurl_source: declared
  description: The Cluster Request API from ScyllaDB — 2 operation(s) for cluster request.
  name: ScyllaDB Cluster Request API
  phrasing_intents:
  - id: getClusterRequests
    intent: List cluster requests for a cluster
    question: What cluster requests have been made for my cluster?
  - id: getClusterRequestById
    intent: Get a cluster request
    question: What are the details of a specific cluster request?
  phrasing_ops: 2
  slug: scylladb-cluster-request-api
- baseURL: https://api.cloud.scylladb.com
  baseurl_source: declared
  description: The Deployment API from ScyllaDB — 4 operation(s) for deployment.
  name: ScyllaDB Deployment API
  phrasing_intents:
  - id: getCloudProviders
    intent: List cloud providers supported for deployments
    question: Which cloud providers can I deploy ScyllaDB Cloud on?
  - id: getScyllaVersions
    intent: List available ScyllaDB Cloud service versions
    question: Which ScyllaDB Cloud service versions can I deploy?
  - id: getCloudProviderRegions
    intent: List regions available for a cloud provider
    question: Which regions does a given cloud provider support for deployments?
  - id: getCloudProviderRegion
    intent: List instance types for a cloud provider region
    question: Which instance types are available in a specific region of a cloud provider?
  phrasing_ops: 4
  slug: scylladb-deployment-api
- baseURL: https://api.cloud.scylladb.com
  baseurl_source: declared
  description: The Pricing API from ScyllaDB — 1 operation(s) for pricing.
  name: ScyllaDB Pricing API
  phrasing_intents:
  - id: searchPricing
    intent: Search pricing items
    question: What does a given infrastructure cost in ScyllaDB Cloud?
  phrasing_ops: 1
  slug: scylladb-pricing-api
- baseURL: http://localhost:10000
  baseurl_source: declared
  description: The Vector Search API from ScyllaDB — 1 operation(s) for vector search.
  name: ScyllaDB Vector Search API
  phrasing_intents:
  - id: installVectorSearch
    intent: Install vector search nodes in a datacenter
    question: How do I add vector search nodes to a datacenter?
  - id: deleteVectorSearch
    intent: Remove vector search nodes from a datacenter
    question: How do I remove vector search nodes from a datacenter?
  - id: getVectorSearchInfo
    intent: Get vector search node info for a datacenter
    question: Which vector search nodes are running in my cluster's datacenter?
  - id: resizeVectorSearch
    intent: Resize vector search nodes in a datacenter
    question: Can I resize vector search nodes in a datacenter?
  phrasing_ops: 4
  slug: scylladb-vector-search-api
artifact_total: 56
collections:
- collection_type: postman
  name: ScyllaDB Cloud Account API
  slug: postman-scylladb-account-api
- collection_type: postman
  name: ScyllaDB Cloud Account Account Cluster Network API
  slug: postman-scylladb-account-cluster-network-api
- collection_type: postman
  name: ScyllaDB Cloud Account Account network cluster connection API
  slug: postman-scylladb-account-network-cluster-connection-api
- collection_type: postman
  name: ScyllaDB Cloud Account Cluster API
  slug: postman-scylladb-cluster-api
- collection_type: postman
  name: ScyllaDB Cloud Account Cluster Request API
  slug: postman-scylladb-cluster-request-api
- collection_type: postman
  name: ScyllaDB Cloud Account Deployment API
  slug: postman-scylladb-deployment-api
- collection_type: postman
  name: ScyllaDB Cloud Account Pricing API
  slug: postman-scylladb-pricing-api
- collection_type: postman
  name: ScyllaDB Cloud Account VectorSearch API
  slug: postman-scylladb-vectorsearch-api
- collection_type: open
  name: ScyllaDB Cloud Account API
  slug: open-scylladb-account-api
- collection_type: open
  name: ScyllaDB Cloud Account Account Cluster Network API
  slug: open-scylladb-account-cluster-network-api
- collection_type: open
  name: ScyllaDB Cloud Account Account network cluster connection API
  slug: open-scylladb-account-network-cluster-connection-api
- collection_type: open
  name: ScyllaDB Cloud Account Cluster API
  slug: open-scylladb-cluster-api
- collection_type: open
  name: ScyllaDB Cloud Account Cluster Request API
  slug: open-scylladb-cluster-request-api
- collection_type: open
  name: ScyllaDB Cloud Account Deployment API
  slug: open-scylladb-deployment-api
- collection_type: open
  name: ScyllaDB Cloud Account Pricing API
  slug: open-scylladb-pricing-api
- collection_type: open
  name: ScyllaDB Cloud Account VectorSearch API
  slug: open-scylladb-vectorsearch-api
common:
- group: other
  href: https://artifacts.apis.io/scylladb/capabilities/scylladb-capability-edges.yml
  title: ScyllaDB Business Capability Map
  type: CapabilityMap
  url: capabilities/scylladb-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/scylladb/overview
- group: agent
  href: https://artifacts.apis.io/scylladb/agentic-access/scylladb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scylladb-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/scylladb/security/scylladb-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/scylladb-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/scylladb/security/scylladb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scylladb-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/scylladb/authentication/scylladb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scylladb-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.scylladb.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.scylladb.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.scylladb.com/stable/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/scylladb
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/scylladb
- group: other
  title: ''
  type: X
  url: https://x.com/ScyllaDB
- group: company
  title: ''
  type: Blog
  url: https://resources.scylladb.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.scylladb.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.scylladb.com/
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://www.scylladb.com/product/release-notes/
- group: operate
  title: ''
  type: Forums
  url: https://forum.scylladb.com/
- group: other
  title: ''
  type: University
  url: https://university.scylladb.com/
- group: design
  href: https://artifacts.apis.io/scylladb/vocabulary/scylladb-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scylladb-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/scylladb/json-ld/scylladb-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/scylladb-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/scylladb/plans/scylladb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scylladb-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/scylladb/rate-limits/scylladb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/scylladb-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/scylladb/finops/scylladb-finops.yml
  title: ''
  type: FinOps
  url: finops/scylladb-finops.yml
- group: other
  href: https://artifacts.apis.io/scylladb/compliance/scylladb-compliance.yml
  title: ''
  type: Attestations
  url: compliance/scylladb-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/scylladb/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/scylladb/gemini
created: '2026-06-12'
description: ScyllaDB is a high-performance distributed NoSQL database engineered for real-time, data-intensive applications, offering close-to-the-metal architecture with predictable single-digit millisecond latencies and millions of operations per second. It is fully compatible with Apache Cassandra's CQL interface and Amazon DynamoDB's API (via Project Alternator), enabling drop-in migration from either platform. ScyllaDB Cloud is a fully managed database-as-a-service available on AWS and GCP, providing a REST management API for automating cluster provisioning, scaling, networking, and configuration. The platform supports vector search, multi-region active-active replication, and a Kubernetes operator for self-managed deployments.
examples:
- key_count: 10
  name: ScyllaDB Create Cluster Example
  slug: scylladb-create-cluster-example
- key_count: 1
  name: ScyllaDB Firewall Rules Example
  slug: scylladb-firewall-rules-example
- key_count: 1
  name: ScyllaDB List Clusters Example
  slug: scylladb-list-clusters-example
- key_count: 1
  name: ScyllaDB Node Info Example
  slug: scylladb-node-info-example
finops:
- has_sources: true
  method: derived
  name: ScyllaDB Finops
  primary_unit: ''
  service_category: ''
  slug: scylladb-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/scylladb.png
json_schemas:
- name: Account
  property_count: 6
  slug: scylladb-account
- name: CIDR
  property_count: 0
  slug: scylladb-cidr
- name: CloudAccount
  property_count: 6
  slug: scylladb-cloud-account
- name: cloudProvider
  property_count: 3
  slug: scylladb-cloud-provider
- name: ClusterConnection
  property_count: 14
  slug: scylladb-cluster-connection
- name: ClusterRequest
  property_count: 14
  slug: scylladb-cluster-request
- name: ClusterInfo
  property_count: 24
  slug: scylladb-cluster
- name: ClusterVPCPeeringInfo
  property_count: 13
  slug: scylladb-cluster-vpcpeering-info
- name: errorObject
  property_count: 1
  slug: scylladb-error-object
- name: FirewallRule
  property_count: 3
  slug: scylladb-firewall-rule
- name: FirewallRules
  property_count: 3
  slug: scylladb-firewall-rules
- name: instance
  property_count: 26
  slug: scylladb-instance
- name: NodeInfo
  property_count: 17
  slug: scylladb-node
- name: NotificationEmail
  property_count: 3
  slug: scylladb-notification-email
- name: region
  property_count: 13
  slug: scylladb-region
- name: scyllaVersion
  property_count: 6
  slug: scylladb-scylla-version
- name: VectorSearchInfo
  property_count: 2
  slug: scylladb-vector-search-info
- name: VectorSearchRequest
  property_count: 2
  slug: scylladb-vector-search-request
jsonld:
- class_count: 13
  name: Scylladb Context
  property_count: 25
  slug: scylladb-context
layout: provider
modified: '2026-06-12'
name: ScyllaDB
nav: Providers
network: true
overview: 'ScyllaDB publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Account Cluster Network API, Account network cluster connection API, and 6 more. Tagged areas include Database, NoSQL, Cassandra Compatible, DynamoDB Compatible, and Distributed Database.


  The ScyllaDB catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ScyllaDB''s developer surface includes authentication, documentation, getting-started guide, engineering blog, pricing, release notes, and 20 more developer resources.'
plans:
- name: ScyllaDB Plans Pricing
  plan_count: 4
  slug: scylladb-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 2
  name: ScyllaDB Rate Limits
  slug: scylladb-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: ScyllaDB — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: scylladb-jsonschema-spectral-rules
score:
  band: developing
  composite: 48.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.26
  coverage:
    artifact_dirs: 28
    catalog_earned: 73.8
    catalog_earned_first_party: 12.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 23.5
    contract_quality: 68.6
    developer_ergonomics: 44.7
    discoverability: 57.1
    operational_transparency: 38.1
  previous_composite: 48.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/scylladb/scylladb-2026-06-20T193611.png
security:
- kind: authentication
  name: ScyllaDB Authentication
  slug: scylladb-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ScyllaDB Domain Security
  slug: scylladb-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: ScyllaDB Trust Center
  slug: scylladb-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS
slug: scylladb
tags:
- Database
- NoSQL
- Cassandra Compatible
- DynamoDB Compatible
- Distributed Database
- Real-Time
- Vector Search
- Cloud Database
website: https://www.scylladb.com/
---
