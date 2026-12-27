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
- group: company
  title: ''
  type: Website
  url: https://fixed.com.au
- group: other
  title: ''
  type: Services
  url: https://www.fixed.com.au/services/
- group: operate
  title: ''
  type: Support
  url: https://www.fixed.com.au/contact-us/
- group: auth
  href: https://artifacts.apis.io/fixed/security/fixed-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fixed-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/fixed/well-known/fixed-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fixed-well-known.yml
created: '2026-07-17'
description: Fixed (fixed.com.au) is a Brisbane, Australia based construction, refurbishment and facility-maintenance company specialising in the childcare sector. The business delivers centre refurbishments, reactive and preventative maintenance, emergency repairs, landscaping and outdoor play-space (yard) services for childcare and early-learning facilities across Australia, with licensed and inducted teams and 24/7 after-hours availability. It is a services trades business with a WordPress marketing website and no public developer program, API, SDK, or machine-readable surface. This entry was auto-created as a stub from a venture-portfolio match; that match is almost certainly a domain/name collision (see x-notes) and the profile is retained here as an enriched, no-API-surface company record.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fixed.png
layout: provider
modified: '2026-07-19'
name: Fixed
nav: Providers
network: true
overview: 'Fixed is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Facility Management, Maintenance, and Childcare.


  Fixed''s developer surface includes support and 4 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.83
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 3.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fixed/fixed-2026-07-25T214652.png
security:
- kind: domain-security
  name: Fixed Domain Security
  slug: fixed-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fixed
tags:
- Company
- Construction
- Facility Management
- Maintenance
- Childcare
- Australia
- Trades Services
website: https://fixed.com.au
---
