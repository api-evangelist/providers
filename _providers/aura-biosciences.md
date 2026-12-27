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
  href: https://artifacts.apis.io/aura-biosciences/hosts/aura-biosciences-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aura-biosciences-hosts.yml
- group: other
  href: https://artifacts.apis.io/aura-biosciences/vendors/aura-biosciences-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aura-biosciences-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aura-biosciences/security/aura-biosciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aura-biosciences-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://forgeglobal.com/aura-biosciences_stock/
created: '2026-09-26'
description: Aura Biosciences is a biotechnology company focused on developing innovative cell‑based therapies that precisely target disease‑causing cells while sparing healthy tissue. Leveraging its proprietary platform, the company aims to create next‑generation treatments for a range of serious conditions, advancing both research and clinical development to bring transformative therapies to patients.
layout: provider
modified: '2026-09-26'
name: Aura Biosciences
nav: Providers
network: true
overview: Aura Biosciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Therapeutics, Cell Therapy, Clinical Development, and Company.
random_paper: 29
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.64
  coverage:
    artifact_dirs: 5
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
  previous_composite: 3.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aura-biosciences/aura-biosciences-2026-10-11T181135.png
security:
- kind: domain-security
  name: Aura Biosciences Domain Security
  slug: aura-biosciences-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aura-biosciences
tags:
- Biotechnology
- Therapeutics
- Cell Therapy
- Clinical Development
- Company
website: https://forgeglobal.com/aura-biosciences_stock/
---
