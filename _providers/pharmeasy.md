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
  url: https://pharmeasy.in/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://pharmeasy.in/blog/feed/
- group: auth
  href: https://artifacts.apis.io/pharmeasy/security/pharmeasy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pharmeasy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pharmeasy.in/
- group: company
  title: ''
  type: Blog
  url: https://pharmeasy.in/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pharmeasy.in/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pharmeasy.in/legal/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://pharmeasy.in/customer-support-policy
- group: auth
  title: ''
  type: VulnerabilityDisclosure
  url: https://pharmeasy.in/vulnerability-disclosure-policy
- group: auth
  title: ''
  type: Security
  url: https://pharmeasy.in/vulnerability-disclosure-policy
- group: agent
  href: https://artifacts.apis.io/pharmeasy/well-known/pharmeasy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pharmeasy-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/pharmeasy/terms/pharmeasy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pharmeasy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pharmeasy/privacy/pharmeasy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pharmeasy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pharmeasy/eligibility/pharmeasy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pharmeasy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pharmeasy/ai-preferences/pharmeasy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pharmeasy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pharmeasy/data-license/pharmeasy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pharmeasy-data-license.yml
created: '2026-07-17'
description: 'PharmEasy is one of India''s largest digital healthcare platforms, operating a consumer online pharmacy and health marketplace at pharmeasy.in. It lets users order prescription and over-the-counter medicines (with prescription upload and verification), buy health and wellness products, book diagnostic lab tests and health checkup packages, and consult doctors via telemedicine, plus a PLUS subscription for recurring savings. Surfaced as a portfolio company of Bessemer Venture Partners and Prosus Ventures and added to the API Evangelist network for enrichment. PharmEasy runs an internal API at api.pharmeasy.in but publishes no public developer program, API documentation, SDKs, or OpenAPI; it does operate a responsible-disclosure security program (infosec@pharmeasy.in). Sector: healthcare / e-pharmacy.'
image: https://pharmeasy.in/pe_logo_2x.png
layout: provider
modified: '2026-10-06'
name: Pharmeasy
nav: Providers
network: true
overview: 'Pharmeasy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Pharmacy, E-Pharmacy, and Diagnostics.


  Pharmeasy''s developer surface includes engineering blog, support, and 14 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 12.1
      score: 17.6
      weight: 0.15
    base: 13.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.66
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 14.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pharmeasy/pharmeasy-2026-09-02T151136.png
security:
- kind: domain-security
  name: Pharmeasy Domain Security
  slug: pharmeasy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Pharmeasy Vulnerability Disclosure
  slug: pharmeasy-vulnerability-disclosure
  summary_line: contact published
slug: pharmeasy
tags:
- Company
- Healthcare
- Pharmacy
- E-Pharmacy
- Diagnostics
- Telehealth
- India
- E-Commerce
website: https://www.pharmeasy.in/
---
