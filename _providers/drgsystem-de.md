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
  href: https://artifacts.apis.io/drgsystem-de/hosts/drgsystem-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/drgsystem-de-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.drgsystem.de/news
- group: auth
  href: https://artifacts.apis.io/drgsystem-de/security/drgsystem-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/drgsystem-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://drgsystem.de/
coverage:
  checked: '2026-11-06'
  detail: MCP endpoint requires POST, which is disallowed, preventing contract discovery
  evidence:
  - status: 405
    url: https://drgsystem.de/mcp
  reason: auth-required
  state: gated
created: '2026-11-05'
description: DRG System Deutschland provides an online catalogue of medical classification systems including ICD-10-GM, OPS, DRG, ZE, PEPP, DKR, ATC and related coding guidelines. The platform offers searchable access to all years from 2010 to 2027, with comparison tools, news updates, and a coding trainer to assist healthcare professionals in accurate billing and documentation.
image: https://www.drgsystem.de/opengraph-image-s7q7cj?c27aeabcd91b6252
layout: provider
modified: '2026-11-05'
name: DRG System Deutschland
nav: Providers
network: true
overview: DRG System Deutschland is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Medical Coding, Catalog, Germany, and DRG.
random_paper: 0
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.32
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
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 3.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DRG System Deutschland Domain Security
  slug: drgsystem-de-domain-security
  summary_line: TLSv1.3 · DMARC
slug: drgsystem-de
tags:
- Healthcare
- Medical Coding
- Catalog
- Germany
- DRG
website: https://drgsystem.de/
---
