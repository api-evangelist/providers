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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 28.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Shadeform Agentic Access
  operation_count: 23
  slug: shadeform-agentic-access
  summary_line: 23 operations · 12 acting
api_count: 1
apis:
- baseURL: https://api.shadeform.ai/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Query standardized instance types, availability, and pricing.
  name: Shadeform Instance Types API
  slug: shadeform-instance-types-api
- baseURL: https://api.shadeform.ai/v1
  baseurl_source: declared
  description: Launch and manage GPU instances across clouds.
  name: Shadeform Instances API
  slug: shadeform-instances-api
- baseURL: https://api.shadeform.ai/v1
  baseurl_source: declared
  description: Manage SSH public keys for instance access.
  name: Shadeform SSH Keys API
  slug: shadeform-ssh-keys-api
- baseURL: https://api.shadeform.ai/v1
  baseurl_source: declared
  description: Save and reuse launch templates.
  name: Shadeform Templates API
  slug: shadeform-templates-api
- baseURL: https://api.shadeform.ai/v1
  baseurl_source: declared
  description: Manage persistent storage volumes.
  name: Shadeform Volumes API
  slug: shadeform-volumes-api
artifact_total: 18
collections:
- collection_type: open
  name: Shadeform Instance Types API
  slug: open-shadeform-instance-types-api
- collection_type: open
  name: Shadeform Instance Types Instances API
  slug: open-shadeform-instances-api
- collection_type: open
  name: Shadeform Instance Types SSH Keys API
  slug: open-shadeform-ssh-keys-api
- collection_type: open
  name: Shadeform Instance Types Templates API
  slug: open-shadeform-templates-api
- collection_type: open
  name: Shadeform Instance Types Volumes API
  slug: open-shadeform-volumes-api
- collection_type: open
  name: Shadeform API
  slug: open-shadeform
common:
- group: other
  href: https://artifacts.apis.io/shadeform/capabilities/shadeform-capability-edges.yml
  title: Shadeform Business Capability Map
  type: CapabilityMap
  url: capabilities/shadeform-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/shadeform/agentic-access/shadeform-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shadeform-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/shadeform/security/shadeform-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shadeform-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/shadeform/authentication/shadeform-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shadeform-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/shadeform
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shadeformai
- group: company
  title: ''
  type: Website
  url: https://www.shadeform.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.shadeform.ai
- group: commercial
  href: https://artifacts.apis.io/shadeform/plans/shadeform-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shadeform-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/shadeform/rate-limits/shadeform-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shadeform-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/shadeform/finops/shadeform-finops.yml
  title: ''
  type: FinOps
  url: finops/shadeform-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://shadeform.com/resources/articles
created: '2026-06-21'
description: Shadeform is a GPU cloud marketplace that exposes a single REST API for deploying and managing GPU compute across many underlying clouds. One interface lets you compare real-time availability and per-GPU-hour pricing, then launch, inspect, restart, and delete instances, attach volumes and SSH keys, and reuse saved launch templates across providers such as Lambda, Nebius, Crusoe, and Hyperstack.
finops:
- has_sources: true
  method: generated
  name: Shadeform Finops
  primary_unit: ''
  service_category: Compute
  slug: shadeform-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shadeform.png
layout: provider
modified: '2026-06-21'
name: Shadeform
nav: Providers
network: true
overview: 'Shadeform publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Instance Types API, Instances API, SSH Keys API, and 2 more. Tagged areas include GPU, Cloud, Marketplace, Compute, and Infrastructure.


  The Shadeform catalog on APIs.io includes 1 Spectral governance ruleset.


  Shadeform''s developer surface includes authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Shadeform Plans Pricing
  plan_count: 2
  slug: shadeform-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 3
  name: Shadeform Rate Limits
  slug: shadeform-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Shadeform API Rules
  rule_count: 62
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 2
  slug: shadeform-rules
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 15.1
      score: 7.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.1
  coverage:
    artifact_dirs: 18
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 57.4
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 30.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/shadeform/shadeform-2026-09-02T155055.png
security:
- kind: authentication
  name: Shadeform Authentication
  slug: shadeform-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Shadeform Domain Security
  slug: shadeform-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shadeform
tags:
- GPU
- Cloud
- Marketplace
- Compute
- Infrastructure
- Artificial Intelligence
website: https://www.shadeform.ai
---
