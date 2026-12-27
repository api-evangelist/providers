---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: mostly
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
  score: 17.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 2
  name: Lightning Labs Agentic Access
  operation_count: 71
  slug: lightning-labs-agentic-access
  summary_line: 71 operations · 33 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: The Lightning API from Lightning Labs — 64 operation(s) for lightning.
  name: Lightning Labs Lightning API
  slug: lightning-labs-lightning-api
artifact_total: 9
collections:
- collection_type: open
  name: Labs LND Lightning API
  slug: open-lightning-labs-lightning-api
- collection_type: open
  name: Lightning Labs LND API
  slug: open-lightning-labs
common:
- group: other
  href: https://artifacts.apis.io/lightning-labs/capabilities/lightning-labs-capability-edges.yml
  title: Lightning Labs Business Capability Map
  type: CapabilityMap
  url: capabilities/lightning-labs-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/lightning-labs/plans/lightning-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lightning-labs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lightning-labs/rate-limits/lightning-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lightning-labs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lightning-labs/finops/lightning-labs-finops.yml
  title: ''
  type: FinOps
  url: finops/lightning-labs-finops.yml
- group: company
  title: ''
  type: Website
  url: https://lightning.engineering
- group: agent
  href: https://artifacts.apis.io/lightning-labs/agentic-access/lightning-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lightning-labs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lightning-labs/security/lightning-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lightning-labs-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lightning-labs-inc
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lightningnetwork
- group: company
  title: ''
  type: Blog
  url: https://lightning.engineering/blog/
created: '2024-11-08'
description: At Lightning Labs, we develop software that powers the Lightning Network. Our open source, secure, and scalable Lightning systems enable users to send and receive money more efficiently than ever before. We also offer a series of verifiable, non-custodial Lightning-based financial services. We bridge the world of open source software and the next-generation of bitcoin financial software.
finops:
- has_sources: false
  method: generated
  name: Lightning Labs Finops
  primary_unit: request
  service_category: API
  slug: lightning-labs-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lightning-labs.png
layout: provider
modified: '2026-09-16'
name: Lightning Labs
nav: Providers
network: true
overview: 'Lightning Labs publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Lightning API. Tagged areas include Bitcoin, Cryptocurrency, Lightning Network, and Payments.


  The Lightning Labs catalog on APIs.io includes 1 Spectral governance ruleset.


  Lightning Labs'' developer surface includes engineering blog and 9 more developer resources.'
plans:
- name: Lightning Labs Plans Pricing
  plan_count: 3
  slug: lightning-labs-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 5
  name: Lightning Labs Rate Limits
  slug: lightning-labs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Lightning Labs API Rules
  rule_count: 42
  severity_counts:
    error: 35
    hint: 0
    info: 3
    warn: 4
  slug: lightning-labs-rules
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.46
      facet: regulatory
      mean: 19.5
      score: 3.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 20.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.26
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.5
    catalog_earned_first_party: 0.0
    catalog_gap: 77.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 35.3
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 11.9
  previous_composite: 17.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lightning-labs/lightning-labs-2026-06-20T184519.png
security:
- kind: domain-security
  name: Lightning Labs Domain Security
  slug: lightning-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lightning-labs
tags:
- Bitcoin
- Cryptocurrency
- Lightning Network
- Payments
website: https://lightning.engineering
---
