---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: WarpStream Agentic Access
  operation_count: 15
  slug: warpstream-agentic-access
  summary_line: 15 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.warpstream.com
  baseurl_source: declared
  description: Manage API keys and access grants
  name: WarpStream API Keys API
  slug: warpstream-api-keys-api
- baseURL: https://api.warpstream.com
  baseurl_source: declared
  description: Monitor consumer groups and cluster health
  name: WarpStream Monitoring API
  slug: warpstream-monitoring-api
- baseURL: https://api.warpstream.com
  baseurl_source: declared
  description: Manage data pipelines (Bento, Orbit, Schema Linking)
  name: WarpStream Pipelines API
  slug: warpstream-pipelines-api
- baseURL: https://api.warpstream.com
  baseurl_source: declared
  description: Manage Kafka topics within virtual clusters
  name: WarpStream Topics API
  slug: warpstream-topics-api
- baseURL: https://api.warpstream.com
  baseurl_source: declared
  description: Manage SASL/SCRAM credentials for virtual cluster access
  name: WarpStream Virtual Cluster Credentials API
  slug: warpstream-virtual-cluster-credentials-api
- baseURL: https://api.warpstream.com
  baseurl_source: declared
  description: Manage Kafka-compatible virtual clusters
  name: WarpStream Virtual Clusters API
  slug: warpstream-virtual-clusters-api
- baseURL: https://api.warpstream.com
  baseurl_source: declared
  description: Manage WarpStream workspaces (account-level)
  name: WarpStream Workspaces API
  slug: warpstream-workspaces-api
- baseURL: https://api.warpstream.com
  baseurl_source: declared
  description: Manage Kafka ACL rules for access control
  name: WarpStream AC Ls API
  slug: warpstream-acls-api
artifact_total: 30
collections:
- collection_type: open
  name: WarpStream Management ACLs API
  slug: open-warpstream-acls-api
- collection_type: open
  name: WarpStream Management ACLs API Keys API
  slug: open-warpstream-api-keys-api
- collection_type: open
  name: WarpStream Management ACLs Monitoring API
  slug: open-warpstream-monitoring-api
- collection_type: open
  name: WarpStream Management ACLs Pipelines API
  slug: open-warpstream-pipelines-api
- collection_type: open
  name: WarpStream Management ACLs Topics API
  slug: open-warpstream-topics-api
- collection_type: open
  name: WarpStream Management ACLs Virtual Cluster Credentials API
  slug: open-warpstream-virtual-cluster-credentials-api
- collection_type: open
  name: WarpStream Management ACLs Virtual Clusters API
  slug: open-warpstream-virtual-clusters-api
- collection_type: open
  name: WarpStream Management ACLs Workspaces API
  slug: open-warpstream-workspaces-api
common:
- group: agent
  href: https://artifacts.apis.io/warpstream/agentic-access/warpstream-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/warpstream-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/warpstream/security/warpstream-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/warpstream-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/warpstream/security/warpstream-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/warpstream-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/warpstream/authentication/warpstream-authentication.yml
  title: ''
  type: Authentication
  url: authentication/warpstream-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.warpstream.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.warpstream.com/warpstream
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/warpstreamlabs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/warpstream/
- group: company
  title: ''
  type: Blog
  url: https://www.warpstream.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.warpstream.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.warpstream.com/
- group: other
  title: ''
  type: X
  url: https://twitter.com/warpstream_labs
- group: commercial
  href: https://artifacts.apis.io/warpstream/plans/warpstream-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/warpstream-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/warpstream/rate-limits/warpstream-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/warpstream-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/warpstream/finops/warpstream-finops.yml
  title: ''
  type: FinOps
  url: finops/warpstream-finops.yml
- group: design
  href: https://artifacts.apis.io/warpstream/vocabulary/warpstream-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/warpstream-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/warpstream/json-ld/warpstream-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/warpstream-context.jsonld
- group: company
  title: ''
  type: BlogRSS
  url: https://www.warpstream.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/warpstream/compliance/warpstream-compliance.yml
  title: ''
  type: Attestations
  url: compliance/warpstream-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/warpstreamlabs/claude-code-plugin
created: 2026-06-13
description: WarpStream is a diskless, Apache Kafka-compatible data streaming platform built directly on top of cloud object storage such as S3, GCP, and Azure. It eliminates the need for local disks, brokers to rebalance, and ZooKeeper, delivering Kafka compatibility through a single, stateless Go binary deployed as auto-scaling agents in customer VPCs. WarpStream offers a REST management API for programmatically controlling workspaces, virtual clusters, topics, ACLs, pipelines, agent pools, and BYOC deployments. The platform supports Exactly Once Semantics, transactions, a built-in Schema Registry, and Tableflow for streaming data into Iceberg tables, with pricing based purely on compute minutes and uncompressed data written and stored.
examples:
- key_count: 2
  name: Create Topic
  slug: create-topic
- key_count: 2
  name: Create Virtual Cluster
  slug: create-virtual-cluster
finops:
- has_sources: false
  method: generated
  name: WarpStream Finops
  primary_unit: ''
  service_category: ''
  slug: warpstream-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/warpstream.png
json_schemas:
- name: ApiKey
  property_count: 5
  slug: api-key
- name: Topic
  property_count: 6
  slug: topic
- name: VirtualCluster
  property_count: 10
  slug: virtual-cluster
jsonld:
- class_count: 13
  name: Warpstream Context
  property_count: 51
  slug: warpstream-context
layout: provider
modified: '2026-06-13'
name: WarpStream
nav: Providers
network: true
overview: 'WarpStream publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including API Keys API, Monitoring API, Pipelines API, and 5 more. Tagged areas include Kafka, Streaming, Serverless, Object Storage, and BYOC.


  The WarpStream catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  WarpStream''s developer surface includes authentication, documentation, engineering blog, pricing, and 16 more developer resources.'
plans:
- name: WarpStream Plans Pricing
  plan_count: 6
  slug: warpstream-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 5
  name: WarpStream Rate Limits
  slug: warpstream-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: WarpStream — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: warpstream-jsonschema-spectral-rules
score:
  band: developing
  composite: 39.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.56
  coverage:
    artifact_dirs: 21
    catalog_earned: 61.8
    catalog_earned_first_party: 0.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 23.5
    contract_quality: 62.4
    developer_ergonomics: 29.5
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 39.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/warpstream/warpstream-2026-06-20T201333.png
security:
- kind: authentication
  name: WarpStream Authentication
  slug: warpstream-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: WarpStream Domain Security
  slug: warpstream-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: trust-center
  name: WarpStream Trust Center
  slug: warpstream-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017
slug: warpstream
tags:
- Kafka
- Streaming
- Serverless
- Object Storage
- BYOC
- Data Streaming
- Apache Kafka
- Message Queue
- Event Streaming
website: https://www.warpstream.com/
---
