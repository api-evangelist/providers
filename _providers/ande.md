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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/ande/hosts/ande-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ande-hosts.yml
- group: other
  href: https://artifacts.apis.io/ande/vendors/ande-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ande-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ande/security/ande-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ande-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://forgeglobal.com/ande_stock/
coverage:
  checked: 2026-09-24
  detail: ANDE provides DNA technology products and does not expose a software API.
  evidence:
  - status: 200
    url: https://www.ande.com
  reason: not-a-software-company
  state: none
created: '2026-09-24'
description: ANDE Rapid DNA is the global leader in Rapid DNA technology, empowering agencies worldwide to provide fast, accurate DNA identification. FBI NDIS approved, it is used for disaster victim identification, criminal forensic investigations, booking, sexual assault, border security, counterterrorism, government services, and environmental protection. The company offers rapid DNA profiling solutions for public safety, investigations, and energy/environmental protection, delivering results in less than two hours.
layout: provider
modified: '2026-09-24'
name: ANDE
nav: Providers
network: true
overview: ANDE is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, DNA, Rapid-Identification, Public Safety, and Biotechnology.
random_paper: 8
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.08
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: venue_as_website
  previous_composite: 3.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ande/ande-2026-10-11T141933.png
security:
- kind: domain-security
  name: ANDE Domain Security
  slug: ande-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ande
tags:
- Company
- DNA
- Rapid-Identification
- Public Safety
- Biotechnology
website: https://forgeglobal.com/ande_stock/
---
