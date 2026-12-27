---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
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
  score: 19.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Control Plane API manages clusters (create / modify / suspend), users, roles, backups, alerts, metrics, and billing. Authentication is Bearer with a Zilliz API key.
  name: Zilliz Cloud Control Plane API
  slug: zilliz-control-plane
- description: Data Plane endpoints handle collection, vector, partition, index, and role operations on a specific cluster. Authentication accepts either a Zilliz API key or a cluster `db_admin:password` pair.
  name: Zilliz Cloud Data Plane API
  slug: zilliz-data-plane
- baseURL: https://api.cloud.zilliz.com/v2
  baseurl_source: declared
  description: 'Control plane: cloud and region discovery.'
  name: Zilliz Cloud Providers API
  phrasing_intents:
  - id: listClouds
    intent: List supported cloud providers and regions
    question: Which cloud providers and regions can I deploy a Zilliz cluster into?
  phrasing_ops: 1
  slug: zilliz-cloud-providers-api
- baseURL: https://api.cloud.zilliz.com/v2
  baseurl_source: declared
  description: 'Control plane: cluster lifecycle management.'
  name: Zilliz Clusters API
  phrasing_intents:
  - id: listClusters
    intent: List clusters
    question: Which Zilliz clusters do I have in my project?
  - id: createServerlessCluster
    intent: Create a serverless cluster
    question: How do I create a serverless cluster?
  - id: createDedicatedCluster
    intent: Create a dedicated cluster
    question: How do I create a dedicated cluster?
  - id: describeCluster
    intent: Describe a cluster
    question: What is the status of a specific cluster?
  - id: dropCluster
    intent: Delete a cluster
    question: How do I delete a cluster?
  - id: suspendCluster
    intent: Suspend a cluster
    question: How do I suspend a cluster to save costs?
  - id: resumeCluster
    intent: Resume a suspended cluster
    question: How do I resume a suspended cluster?
  phrasing_ops: 7
  slug: zilliz-clusters-api
- baseURL: https://api.cloud.zilliz.com/v2
  baseurl_source: declared
  description: 'Data plane: vector collection operations.'
  name: Zilliz Collections API
  phrasing_intents:
  - id: listCollections
    intent: List vector collections in a cluster
    question: Which vector collections exist in my Zilliz Cloud cluster?
  phrasing_ops: 1
  slug: zilliz-collections-api
artifact_total: 14
collections:
- collection_type: open
  name: Zilliz Cloud Cloud Providers API
  slug: open-zilliz-cloud-providers-api
- collection_type: open
  name: Zilliz Cloud Clusters API
  slug: open-zilliz-clusters-api
- collection_type: open
  name: Zilliz Cloud Collections API
  slug: open-zilliz-collections-api
common:
- group: company
  title: ''
  type: Blog
  url: https://zilliz.com/blog
- group: other
  href: https://artifacts.apis.io/zilliz/capabilities/zilliz-capability-edges.yml
  title: Zilliz Business Capability Map
  type: CapabilityMap
  url: capabilities/zilliz-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/zilliz/security/zilliz-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zilliz-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/zilliz/security/zilliz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zilliz-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zilliztech
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zilliz
- group: company
  title: ''
  type: Website
  url: https://zilliz.com/
- group: start
  title: ''
  type: Portal
  url: https://docs.zilliz.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://zilliz.com/pricing
- group: other
  title: Maintainer of Milvus
  type: ParentRelationship
  url: https://milvus.io/
- group: commercial
  href: https://artifacts.apis.io/zilliz/plans/zilliz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zilliz-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zilliz/rate-limits/zilliz-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zilliz-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zilliz/finops/zilliz-finops.yml
  title: ''
  type: FinOps
  url: finops/zilliz-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://zilliz.com/partners
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.zilliz.com/llms.txt
- group: other
  href: https://artifacts.apis.io/zilliz/compliance/zilliz-compliance.yml
  title: ''
  type: Attestations
  url: compliance/zilliz-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zilliztech/memsearch
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zilliztech/mfs
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zilliztech/milvus-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zilliztech/zilliz-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zilliztech/zilliz-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zilliztech/zilliz-launchpad
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zilliztech/Grokbot-Milvus-Plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zilliztech/gemini-cli-extension
created: '2026-05-08'
description: Zilliz Cloud is the managed vector database service built by the Milvus maintainers. It exposes a Control Plane API for cluster management and a Data Plane API for vector operations. Offers Serverless, Dedicated, and BYOC plans.
finops:
- has_sources: true
  method: generated
  name: Zilliz Finops
  primary_unit: ''
  service_category: Vector Database
  slug: zilliz-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zilliz.png
layout: provider
modified: '2026-10-06'
name: Zilliz
nav: Providers
network: true
overview: 'Zilliz publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Cloud Providers API, Clusters API, Collections API, and 2 more. Tagged areas include Vector Search, Artificial Intelligence, Cloud, Milvus, and Managed.


  The Zilliz catalog on APIs.io includes 1 Spectral governance ruleset.


  Zilliz''s developer surface includes engineering blog, developer portal, pricing, and 21 more developer resources.'
plans:
- name: Zilliz Plans Pricing
  plan_count: 1
  slug: zilliz-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 1
  name: Zilliz Rate Limits
  slug: zilliz-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Zilliz API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: zilliz-rules
score:
  band: thin
  composite: 34.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.57
  coverage:
    artifact_dirs: 18
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 13.6
    contract_quality: 52.7
    developer_ergonomics: 38.8
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 34.6
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zilliz/zilliz-2026-06-20T201901.png
security:
- kind: domain-security
  name: Zilliz Domain Security
  slug: zilliz-domain-security
  summary_line: TLSv1.2 · DMARC
- kind: trust-center
  name: Zilliz Trust Center
  slug: zilliz-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: zilliz
tags:
- Vector Search
- Artificial Intelligence
- Cloud
- Milvus
- Managed
website: https://zilliz.com/
---
