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
  href: https://artifacts.apis.io/lantum/security/lantum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lantum-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/lantum/llms/lantum-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lantum-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.lantum.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.lantum.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/networklocum
- group: company
  title: ''
  type: LinkedIn
  url: https://uk.linkedin.com/company/lantum
- group: start
  title: ''
  type: SignUp
  url: https://lantum.com/login
- group: operate
  title: ''
  type: Support
  url: https://support.lantum.com/hc/en-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.lantum.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lantum.com/ts-and-cs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lantum.com/privacy-policy
created: '2026-07-24'
description: Lantum (formerly Network Locum, founded 2012 in Shoreditch, London) is a United Kingdom healthcare workforce-management company whose Connected Scheduling platform helps NHS primary- and secondary-care organisations build digital staff banks, manage rotas and e-rostering, run automated timesheets and payments, and fill clinical shifts from a verified network of 30,000+ locum clinicians. It serves over 2,000 primary-care organisations, GP practices, PCNs, GP federations, and integrated care systems across the UK. Lantum is a practice-management and workforce platform rather than a clinical-data interoperability vendor, and it does NOT publish a public developer portal, a documented REST API, or an HL7 FHIR CapabilityStatement. Its product is delivered through a gated web and mobile application (lantum.com), onboarded via sales and demo request, with any system integrations (for example to GP clinical systems) handled through private partner arrangements rather than a self-serve
  public API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-24'
name: Lantum
nav: Providers
network: true
overview: 'Lantum is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, United Kingdom, Workforce Management, NHS, and National Health System.


  Lantum''s developer surface includes engineering blog, signup flow, support, and 8 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 9.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.17
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 8.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lantum/lantum-2026-07-25T224524.png
security:
- kind: domain-security
  name: Lantum Domain Security
  slug: lantum-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lantum
tags:
- Healthcare
- United Kingdom
- Workforce Management
- NHS
- National Health System
- Staff Bank
- Rota Scheduling
- Primary Care
- Practice Management
- Healthcare Staffing
- Locum
website: https://www.lantum.com/
---
