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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Filebase Agentic Access
  operation_count: 34
  slug: filebase-agentic-access
  summary_line: 34 operations · 19 acting
api_count: 4
apis:
- description: The Filebase S3-Compatible API provides standard AWS S3 protocol support for bucket and object management. Developers can use any existing S3 SDK, CLI tool, or framework with endpoint s3.filebase.io a
  name: Filebase S3-Compatible API
  slug: filebase-s3-api
- description: The Filebase Platform API provides account-level operations that complement the S3 API. Using HTTP Basic authentication with base64-encoded access key and secret key pairs as a Bearer token, developer
  name: Filebase Platform API
  slug: filebase-platform-api
- description: The Filebase IPFS Pinning Service API implements the vendor-neutral IPFS Pinning Service specification. Per-bucket Bearer tokens authenticate requests to list, add, retrieve, replace, and delete pinne
  name: Filebase IPFS Pinning Service API
  slug: filebase-ipfs-pinning-service-api
- description: The Filebase IPFS RPC API exposes core IPFS daemon functionality through an HTTP interface. Bucket-specific Bearer tokens authenticate all POST requests to the rpc.filebase.io endpoint. Capabilities s
  name: Filebase IPFS RPC API
  slug: filebase-ipfs-rpc-api
- baseURL: https://api.filebase.io
  baseurl_source: contract
  description: Per-bucket storage consumption
  name: Filebase Buckets API
  slug: filebase-buckets-api
- baseURL: https://rpc.filebase.io
  baseurl_source: contract
  description: Add, retrieve, and import IPFS data
  name: Filebase Data Management API
  slug: filebase-data-management-api
- baseURL: https://rpc.filebase.io
  baseurl_source: contract
  description: IPNS name publishing and resolution
  name: Filebase IPNS API
  slug: filebase-ipns-api
- baseURL: https://rpc.filebase.io
  baseurl_source: contract
  description: IPNS keypair management
  name: Filebase Keypairs API
  slug: filebase-keypairs-api
- baseURL: https://rpc.filebase.io
  baseurl_source: contract
  description: Mutable File System operations
  name: Filebase MFS API
  slug: filebase-mfs-api
- baseURL: https://s3.filebase.io
  baseurl_source: declared
  description: Large file multipart upload operations
  name: Filebase Multipart Upload API
  slug: filebase-multipart-upload-api
- baseURL: https://rpc.filebase.io
  baseurl_source: contract
  description: IPFS node information
  name: Filebase Node API
  slug: filebase-node-api
- baseURL: https://s3.filebase.io
  baseurl_source: declared
  description: Object upload, download, copy, delete, and metadata
  name: Filebase Objects API
  slug: filebase-objects-api
- baseURL: https://rpc.filebase.io
  baseurl_source: contract
  description: Pin and unpin IPFS objects
  name: Filebase Pinning API
  slug: filebase-pinning-api
- baseURL: https://api.filebase.io/v1/ipfs
  baseurl_source: contract
  description: IPFS pin management operations
  name: Filebase Pins API
  slug: filebase-pins-api
- baseURL: https://api.filebase.io
  baseurl_source: contract
  description: Account-level usage and bandwidth metrics
  name: Filebase Usage API
  slug: filebase-usage-api
artifact_total: 41
collections:
- collection_type: open
  name: Filebase IPFS Pinning Service Buckets API
  slug: open-filebase-buckets-api
- collection_type: open
  name: Filebase IPFS Pinning Service Buckets Data Management API
  slug: open-filebase-data-management-api
- collection_type: open
  name: Filebase IPFS Pinning Service Buckets IPNS API
  slug: open-filebase-ipns-api
- collection_type: open
  name: Filebase IPFS Pinning Service Buckets Keypairs API
  slug: open-filebase-keypairs-api
- collection_type: open
  name: Filebase IPFS Pinning Service Buckets MFS API
  slug: open-filebase-mfs-api
- collection_type: open
  name: Filebase IPFS Pinning Service Buckets Multipart Upload API
  slug: open-filebase-multipart-upload-api
- collection_type: open
  name: Filebase IPFS Pinning Service Buckets Node API
  slug: open-filebase-node-api
- collection_type: open
  name: Filebase IPFS Pinning Service Buckets Objects API
  slug: open-filebase-objects-api
- collection_type: open
  name: Filebase IPFS Service Buckets Pinning API
  slug: open-filebase-pinning-api
- collection_type: open
  name: Filebase IPFS Pinning Service Buckets Pins API
  slug: open-filebase-pins-api
- collection_type: open
  name: Filebase IPFS Pinning Service Buckets Usage API
  slug: open-filebase-usage-api
common:
- group: other
  href: https://artifacts.apis.io/filebase/capabilities/filebase-capability-edges.yml
  title: Filebase Business Capability Map
  type: CapabilityMap
  url: capabilities/filebase-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/filebase/agentic-access/filebase-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/filebase-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/filebase/security/filebase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/filebase-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/filebase/authentication/filebase-authentication.yml
  title: ''
  type: Authentication
  url: authentication/filebase-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://filebase.com/
- group: docs
  title: ''
  type: Documentation
  url: https://filebase.com/docs/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/filebase
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/filebase
- group: other
  title: ''
  type: X
  url: https://twitter.com/Filebase
- group: company
  title: ''
  type: Blog
  url: https://filebase.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://filebase.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.filebase.com/
- group: commercial
  href: https://artifacts.apis.io/filebase/plans/filebase-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/filebase-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/filebase/rate-limits/filebase-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/filebase-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/filebase/finops/filebase-finops.yml
  title: ''
  type: FinOps
  url: finops/filebase-finops.yml
created: '2026-06-13'
description: Filebase is an S3-compatible object storage and IPFS pinning platform that combines familiar cloud storage APIs with decentralized, blockchain-backed infrastructure. Developers can store, manage, and pin files to IPFS using standard S3 tooling, a dedicated IPFS Pinning Service API, and an IPFS RPC API — all without changing existing workflows. Filebase delivers geo-redundant 3x replication, free egress for object storage, a global CDN, and predictable pricing, making it straightforward to build Web3 applications on top of decentralized networks through a Web2-style developer experience.
examples:
- key_count: 3
  name: Filebase Add Ipfs Response Example
  slug: filebase-add-ipfs-response-example
- key_count: 4
  name: Filebase Pin Example
  slug: filebase-pin-example
- key_count: 6
  name: Filebase Pin Status Example
  slug: filebase-pin-status-example
- key_count: 3
  name: Filebase Usage Example
  slug: filebase-usage-example
finops:
- has_sources: false
  method: generated
  name: Filebase Finops
  primary_unit: ''
  service_category: ''
  slug: filebase-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/filebase.png
json_schemas:
- name: Filebase Pin
  property_count: 4
  slug: filebase-pin
- name: Filebase Pin Status
  property_count: 6
  slug: filebase-pin-status
- name: Filebase Usage Metrics
  property_count: 2
  slug: filebase-usage
jsonld:
- class_count: 15
  name: Filebase Context
  property_count: 32
  slug: filebase-context
layout: provider
modified: '2026-06-13'
name: Filebase
nav: Providers
network: true
overview: 'Filebase publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Buckets API, Data Management API, IPNS API, and 12 more. Tagged areas include Object Storage, IPFS, S3 Compatible, Decentralized Storage, and Pinning.


  The Filebase catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Filebase''s developer surface includes authentication, documentation, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: Filebase Plans Pricing
  plan_count: 3
  slug: filebase-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Filebase Rate Limits
  slug: filebase-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Filebase — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: filebase-jsonschema-spectral-rules
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.75
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.3
    catalog_earned_first_party: 0.0
    catalog_gap: 57.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 64.7
    developer_ergonomics: 23.3
    discoverability: 78.6
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 9.1
      total: 11
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/filebase/filebase-2026-06-20T181207.png
security:
- kind: authentication
  name: Filebase Authentication
  slug: filebase-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Filebase Domain Security
  slug: filebase-domain-security
  summary_line: TLSv1.3 · DMARC
slug: filebase
tags:
- Object Storage
- IPFS
- S3 Compatible
- Decentralized Storage
- Pinning
- Web3
- Cloud Storage
- Blockchain
- Storage
website: https://filebase.com/
---
