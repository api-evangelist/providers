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
  url: https://elektrikapp.com/
- group: company
  title: ''
  type: About
  url: https://www.elektrikapp.com/about-us/index.html
- group: start
  title: ''
  type: SignUp
  url: https://app.elektrikapp.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.elektrikapp.com/terms
- group: company
  title: ''
  type: Blog
  url: https://www.elektrikapp.com/resources/news
- group: other
  title: ''
  type: Podcast
  url: https://mvexperts.elektrikapp.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/elektrikapp
- group: auth
  href: https://artifacts.apis.io/elektrik-app/security/elektrik-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elektrik-app-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/elektrik-app/terms/elektrik-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/elektrik-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/elektrik-app/eligibility/elektrik-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/elektrik-app-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/elektrik-app/ai-preferences/elektrik-app-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/elektrik-app-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/elektrik-app/data-license/elektrik-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/elektrik-app-data-license.yml
created: '2026-07-17'
description: Elektrik is a medium voltage (MV) equipment procurement platform for electrical distributors, contractors, and Engineering, Procurement & Construction (EPC) firms. Founded in 2020 by Mario Dealba out of the Techstars Alabama EnergyTech Accelerator, the company streamlines sourcing of medium- to high-voltage supplies (roughly 5kV-35kV / 600V-69kV) including MV cable, terminations, splices, deadbreak and loadbreak connectors, and transformers. Buyers build part lists and specifications in the web app and Elektrik surfaces matching products across leading manufacturers such as TE Connectivity, BURNDY, Richards Manufacturing, and PFISTERER, compressing a traditionally slow, quote-driven procurement cycle. Backed by Techstars and growth capital, Elektrik is added to the API Evangelist network for enrichment; the company does not currently publish a public API, developer portal, or OpenAPI.
image: https://www.elektrikapp.com/elektrik-blue.svg
layout: provider
modified: '2026-07-19'
name: Elektrik App
nav: Providers
network: true
overview: 'Elektrik App is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Procurement, Medium Voltage, Electrical Equipment, and Energy.


  Elektrik App''s developer surface includes signup flow, engineering blog, and 10 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 7.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.71
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/elektrik-app/elektrik-app-2026-07-25T213115.png
security:
- kind: domain-security
  name: Elektrik App Domain Security
  slug: elektrik-app-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: elektrik-app
tags:
- Company
- Procurement
- Medium Voltage
- Electrical Equipment
- Energy
- Supply Chain
- EPC
- Marketplace
- Energy Tech
website: https://elektrikapp.com/
---
