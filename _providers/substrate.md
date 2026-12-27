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
  type: Blog
  url: https://substrate.com/news
- group: auth
  href: https://artifacts.apis.io/substrate/security/substrate-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/substrate-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/substrate/security/substrate-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/substrate-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/substrate/security/substrate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/substrate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://substrate.com
- group: auth
  href: https://artifacts.apis.io/substrate/well-known/substrate-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/substrate-security.txt
- group: agent
  href: https://artifacts.apis.io/substrate/well-known/substrate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/substrate-well-known.yml
created: '2026-07-17'
description: Substrate is a semiconductor manufacturing company building America's next-generation chip foundry, with the stated mission of returning the United States to dominance in advanced semiconductor fabrication. Rather than designing chips, the company is inventing manufacturing technology intended to extend Moore's Law while lowering the cost of building state-of-the-art fabs and the wafers they produce. Substrate is a hard-tech / advanced-manufacturing venture backed by General Catalyst; it is a physical-infrastructure company and does not publish a public developer API, SDKs, or developer documentation. This API Evangelist profile was surfaced from the General Catalyst portfolio and enriched with the provider's public identity and security surface.
image: https://substrate.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: Substrate
nav: Providers
network: true
overview: 'Substrate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Manufacturing, Hardware, and Deep Tech.


  Substrate''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.41
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 6.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/substrate/substrate-2026-09-02T161100.png
security:
- kind: domain-security
  name: Substrate Domain Security
  slug: substrate-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Substrate Vulnerability Disclosure
  slug: substrate-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: substrate
tags:
- Company
- Semiconductors
- Manufacturing
- Hardware
- Deep Tech
- Foundry
website: https://substrate.com
---
