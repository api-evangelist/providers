---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://meso.network
- group: agent
  href: https://artifacts.apis.io/meso/well-known/meso-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/meso-well-known.yml
- group: auth
  href: https://artifacts.apis.io/meso/well-known/meso-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/meso-security.txt
- group: auth
  href: https://artifacts.apis.io/meso/security/meso-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/meso-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://meso.network/security
- group: auth
  href: https://artifacts.apis.io/meso/security/meso-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meso-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/meso/llms/meso-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meso-llms.txt
created: '2026-07-17'
description: Meso is payment infrastructure designed for crypto. Backed by Ribbit Capital, the company is positioned as a payments-rails provider for the cryptocurrency sector. As of this enrichment pass its public web presence is a single-page marketing site at meso.network with no publicly documented developer portal, API reference, or OpenAPI definition surfaced yet. The one machine-readable artifact the company publishes is a PGP-signed RFC 9116 security.txt at /.well-known/security.txt declaring a security contact and disclosure policy. This profile was added to the API Evangelist network as a Ribbit Capital portfolio lead and is tracked for future API surface as the product launches.
image: https://meso.network/assets/img/open-meta.png
layout: provider
modified: '2026-07-20'
name: Meso
nav: Providers
network: true
overview: Meso is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Payments, Payment Infrastructure, and Fintech.
random_paper: 36
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.95
      facet: regulatory
      mean: 19.5
      score: 13.2
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.6
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 4.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/meso/meso-2026-10-11T191419.png
security:
- kind: domain-security
  name: Meso Domain Security
  slug: meso-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Meso Vulnerability Disclosure
  slug: meso-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: meso
tags:
- Company
- Cryptocurrency
- Payments
- Payment Infrastructure
- Fintech
- Blockchain
website: https://meso.network
---
