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
- group: auth
  href: https://artifacts.apis.io/virtusa/security/virtusa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/virtusa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.virtusa.com/
- group: company
  title: ''
  type: Blog
  url: https://www.virtusa.com/insights/perspectives
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.virtusa.com/privacy-statement
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.virtusa.com/terms-of-use
created: '2026-07-17'
description: Virtusa Corporation is a global provider of digital engineering, IT consulting, and outsourcing services headquartered in Southborough, Massachusetts. Founded in 1996, the company helps enterprises across banking and financial services, insurance, healthcare, communications, media, and manufacturing modernize their technology through cloud, data, AI, and application engineering. Formerly publicly traded on NASDAQ (VRTU), Virtusa was acquired by Baring Private Equity Asia in 2021 and employs tens of thousands of engineers worldwide. Virtusa operates as a professional-services and delivery organization; it does not publish a public developer portal or external API program, so this API Evangelist profile captures its corporate and domain-security footprint rather than a consumable API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/virtusa.png
layout: provider
modified: '2026-07-21'
name: Virtusa
nav: Providers
network: true
overview: 'Virtusa is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Digital Engineering, IT Services, and Consulting.


  Virtusa''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.92
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 8.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/virtusa/virtusa-2026-09-02T170029.png
security:
- kind: domain-security
  name: Virtusa Domain Security
  slug: virtusa-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: virtusa
tags:
- Company
- Enterprise
- Digital Engineering
- IT Services
- Consulting
- Cloud
- Outsourcing
website: https://www.virtusa.com/
---
