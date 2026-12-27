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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/dealflo/security/dealflo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dealflo-domain-security.yml
- group: company
  title: Successor product (OneSpan Digital Agreements)
  type: Website
  url: https://www.onespan.com/digital-agreements/products/electronic-signature
created: '2026-07-17'
description: Dealflo was a UK-based financial-technology company that provided an automated agreement, identity-verification, and e-signature platform used by lenders and financial institutions to capture, verify, and legally bind financial agreements end to end. It was acquired by OneSpan (formerly VASCO Data Security) in September 2018 for roughly USD 55 million and folded into OneSpan's Digital Agreements / electronic-signature product line. The dealflo.com domain now 301-redirects to onespan.com and Dealflo no longer operates an independent developer program, public documentation, or API. This record is retained in the API Evangelist network as a portfolio/company lead surfaced from the HV Capital portfolio; no independent API artifacts exist to enrich because the product surface has been absorbed by OneSpan.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dealflo.png
layout: provider
modified: '2026-07-18'
name: Dealflo
nav: Providers
network: true
overview: Dealflo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, E-Signature, Digital Agreements, and Identity Verification.
random_paper: 7
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.94
  coverage:
    artifact_dirs: 3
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
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dealflo/dealflo-2026-07-25T211512.png
security:
- kind: domain-security
  name: Dealflo Domain Security
  slug: dealflo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dealflo
tags:
- Company
- Fintech
- E-Signature
- Digital Agreements
- Identity Verification
- Financial Services
- Acquired
website: https://www.onespan.com/digital-agreements/products/electronic-signature
---
