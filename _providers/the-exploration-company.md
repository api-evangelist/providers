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
  href: https://artifacts.apis.io/the-exploration-company/security/the-exploration-company-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-exploration-company-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.exploration.space/
- group: company
  title: ''
  type: About
  url: https://www.exploration.space/about
- group: company
  title: ''
  type: Blog
  url: https://www.exploration.space/blog
- group: operate
  title: ''
  type: Support
  url: https://www.exploration.space/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.exploration.space/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iubenda.com/privacy-policy/12177334
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/exploration-company/
- group: commercial
  href: https://artifacts.apis.io/the-exploration-company/terms/the-exploration-company-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/the-exploration-company-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/the-exploration-company/privacy/the-exploration-company-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/the-exploration-company-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/the-exploration-company/eligibility/the-exploration-company-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/the-exploration-company-eligibility.yml
created: '2026-07-17'
description: The Exploration Company (TEC) is a European deep-tech space startup founded in July 2021 by Hélène Huby and a team of aerospace engineers from Airbus and ArianeGroup. Headquartered in Munich, Germany with sites in Bordeaux, Oberpfaffenhofen, Italy, France, Houston, and the MENA region, TEC develops Nyx, a family of modular, reusable, in-orbit refuelable spacecraft designed to carry cargo — and eventually humans — to low Earth orbit, lunar orbit, and the Moon, serving space stations and long-distance research missions. The company has raised a €40.5M Series A and a €150M Series B and is a certified B Corp. It exposes no public developer API; interfaces are provided to payload customers via a Payload User's Guide.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/the-exploration-company.png
layout: provider
modified: '2026-07-21'
name: The Exploration Company
nav: Providers
network: true
overview: 'The Exploration Company is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Deep Tech, Space, Aerospace, and Spacecraft.


  The Exploration Company''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 11.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.28
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 11.3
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
screenshot: https://apis.io/screenshots/the-exploration-company/the-exploration-company-2026-09-02T163337.png
security:
- kind: domain-security
  name: The Exploration Company Domain Security
  slug: the-exploration-company-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: the-exploration-company
tags:
- Company
- Deep Tech
- Space
- Aerospace
- Spacecraft
- Reusable Spacecraft
- Space Transportation
- Cargo Capsule
- Munich
- Germany
website: https://www.exploration.space/
---
