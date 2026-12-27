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
  band: agent-aware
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
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://vetcove.com/
- group: start
  title: ''
  type: SignUp
  url: https://vetcove.com/signup
- group: start
  title: ''
  type: Login
  url: https://vetcove.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://vetcove.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vetcove.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vetcove.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://vetcove.com/contact
- group: operate
  title: ''
  type: StatusPage
  url: https://status.vetcove.com/
- group: auth
  href: https://artifacts.apis.io/vetcove/security/vetcove-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vetcove-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/vetcove/terms/vetcove-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vetcove-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vetcove/privacy/vetcove-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vetcove-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vetcove/eligibility/vetcove-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vetcove-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vetcove/ai-preferences/vetcove-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vetcove-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vetcove/data-license/vetcove-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vetcove-data-license.yml
created: '2026-07-17'
description: Vetcove is a free purchasing and procurement platform for veterinary clinics and animal-health organizations that lets a practice shop every distributor and manufacturer at once. It consolidates accounts from suppliers such as Henry Schein, Patterson Vet, MWI, and Midwest Veterinary into one interface where staff compare live pricing and availability, place and track orders, and manage inventory across vendors without changing existing supplier relationships. The service is delivered as a web application and mobile app and is free to veterinary clinics and nonprofits. No public developer API, OpenAPI, or developer portal was found during enrichment; this profile captures the company identity and a probed domain-security posture.
image: https://s3.amazonaws.com/vetcove-system/facebook_share2.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at developer.vetcove.com over HTTP.
  name: Vetcove MCP Server
  slug: vetcove
modified: '2026-07-21'
name: Vetcove
nav: Providers
network: true
overview: 'Vetcove is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise Saas, Veterinary, Animal Health, and E-Commerce.


  Vetcove''s developer surface includes signup flow, pricing, support, and 11 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 18.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.29
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 51.7
    operational_transparency: 19.0
  previous_composite: 18.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vetcove/vetcove-2026-09-02T165825.png
security:
- kind: domain-security
  name: Vetcove Domain Security
  slug: vetcove-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: vetcove
tags:
- Company
- Enterprise Saas
- Veterinary
- Animal Health
- E-Commerce
- Procurement
- Marketplace
- Pets
website: https://vetcove.com/
---
