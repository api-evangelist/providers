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
    agent_skills: verified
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Tigris Agentic Access
  operation_count: 20
  slug: tigris-data-agentic-access
  summary_line: 20 operations · 12 acting
api_count: 1
apis:
- baseURL: https://t3.storage.dev
  baseurl_source: declared
  description: S3-compatible bucket management operations.
  name: Tigris Buckets API
  slug: tigris-data-buckets-api
- baseURL: https://t3.storage.dev
  baseurl_source: declared
  description: S3-compatible multipart upload operations for large objects.
  name: Tigris Multipart API
  slug: tigris-data-multipart-api
- baseURL: https://t3.storage.dev
  baseurl_source: declared
  description: S3-compatible object CRUD, tagging, and tiering operations.
  name: Tigris Objects API
  slug: tigris-data-objects-api
artifact_total: 15
collections:
- collection_type: open
  name: Tigris Object Storage (S3-Compatible) Buckets API
  slug: open-tigris-data-buckets-api
- collection_type: open
  name: Tigris Object Storage (S3-Compatible) Buckets Multipart API
  slug: open-tigris-data-multipart-api
- collection_type: open
  name: Tigris Object Storage (S3-Compatible) Buckets Objects API
  slug: open-tigris-data-objects-api
- collection_type: open
  name: Tigris Object Storage (S3-Compatible) API
  slug: open-tigris-data
common:
- group: agent
  href: https://artifacts.apis.io/tigris-data/agentic-access/tigris-data-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tigris-data-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tigris-data/security/tigris-data-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tigris-data-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tigris-data/security/tigris-data-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tigris-data-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tigris-data/authentication/tigris-data-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tigris-data-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tigrisdata
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tigrisdata
- group: company
  title: ''
  type: Website
  url: https://www.tigrisdata.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.tigrisdata.com/docs/
- group: commercial
  href: https://artifacts.apis.io/tigris-data/plans/tigris-data-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tigris-data-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tigris-data/rate-limits/tigris-data-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tigris-data-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tigris-data/finops/tigris-data-finops.yml
  title: ''
  type: FinOps
  url: finops/tigris-data-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.tigrisdata.com/blog/rss.xml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tigrisdata/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tigrisdata/tigris-agents-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tigrisdata/storage
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tigrisdata/auxesia
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.tigrisdata.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://tigrisdata.com/.well-known/agent-skills/index.json
created: '2026-06-20'
description: Tigris is a globally distributed, multi-cloud, S3-compatible object storage service. Data is automatically placed close to where it is read for low latency worldwide, with no egress fees. The storage API speaks the AWS S3 protocol at https://t3.storage.dev (formerly fly.storage.tigris.dev) so existing boto3, AWS SDK, and S3 clients work unchanged, with companion IAM and CloudFront-compatible APIs for access keys and public-key signing.
finops:
- has_sources: true
  method: generated
  name: Tigris Finops
  primary_unit: ''
  service_category: Storage
  slug: tigris-data-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tigris-data.png
layout: provider
modified: '2026-06-20'
name: Tigris
nav: Providers
network: true
overview: 'Tigris publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Buckets API, Multipart API, and Objects API. Tagged areas include Object Storage, S3 Compatible, Storage, Multi-Cloud, and Globally Distributed.


  The Tigris catalog on APIs.io includes 1 Spectral governance ruleset.


  Tigris'' developer surface includes authentication, documentation, engineering blog, and 15 more developer resources.'
plans:
- name: Tigris Plans Pricing
  plan_count: 3
  slug: tigris-data-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 3
  name: Tigris Rate Limits
  slug: tigris-data-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Tigris API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: tigris-data-rules
score:
  band: thin
  composite: 31.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.49
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 48.0
    developer_ergonomics: 37.7
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 31.5
  provenance:
    agentic_access: derived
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
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tigris-data/tigris-data-2026-06-20T195343.png
security:
- kind: authentication
  name: Tigris Authentication
  slug: tigris-data-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Tigris Domain Security
  slug: tigris-data-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Tigris Trust Center
  slug: tigris-data-trust-center
  summary_line: SOC 2
slug: tigris-data
tags:
- Object Storage
- S3 Compatible
- Storage
- Multi-Cloud
- Globally Distributed
website: https://www.tigrisdata.com
---
