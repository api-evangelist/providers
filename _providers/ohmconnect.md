---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.ohmconnect.com/about-us/newsroom
- group: company
  title: ''
  type: Website
  url: https://www.ohmconnect.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ohmconnect.com
- group: operate
  title: ''
  type: Support
  url: https://www.ohmconnect.com/help
- group: start
  title: ''
  type: SignUp
  url: https://login.ohmconnect.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.ohmconnect.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ohmconnect.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ohmconnect.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ohmconnect
- group: auth
  href: https://artifacts.apis.io/ohmconnect/authentication/ohmconnect-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ohmconnect-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ohmconnect/security/ohmconnect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ohmconnect-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ohmconnect/llms/ohmconnect-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ohmconnect-llms.txt
- group: commercial
  href: https://artifacts.apis.io/ohmconnect/terms/ohmconnect-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ohmconnect-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ohmconnect/privacy/ohmconnect-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ohmconnect-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ohmconnect/eligibility/ohmconnect-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ohmconnect-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ohmconnect/ai-preferences/ohmconnect-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ohmconnect-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ohmconnect/data-license/ohmconnect-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ohmconnect-data-license.yml
created: '2026-07-17'
description: OhmConnect is a residential demand-response and virtual power plant company that turns household electricity flexibility into grid capacity. It alerts customers during "OhmHours" — windows when grid power is most expensive or carbon-intensive — and pays them cash, gift cards, and prizes for reducing or automating down their usage, then aggregates those reductions and sells them into wholesale energy markets. It serves California utility customers (PG&E, SCE, and SDG&E) and operates as a competitive retail electricity provider in Texas through OhmConnect Energy. OhmConnect runs a login-gated developer portal (developer.ohmconnect.com) secured with AWS Cognito OAuth2, but publishes no public API specification.
image: https://cdn.prod.website-files.com/628decbd69d2a151a1bbecd2/634773439fd2754c60a4a97f_ohmconnect-save-energy-save-money-preview.jpg
layout: provider
modified: '2026-10-06'
name: Ohmconnect
nav: Providers
network: true
overview: 'Ohmconnect is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Demand Response, Virtual Power Plant, and Utilities.


  Ohmconnect''s developer surface includes engineering blog, support, signup flow, authentication, and 13 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 13.2
      score: 13.8
      weight: 0.15
    base: 15.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.43
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 15.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ohmconnect/ohmconnect-2026-08-07T190040.png
security:
- kind: authentication
  name: Ohmconnect Authentication
  slug: ohmconnect-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Ohmconnect Domain Security
  slug: ohmconnect-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ohmconnect
tags:
- Company
- Energy
- Demand Response
- Virtual Power Plant
- Utilities
- Smart Home
- Sustainability
- Electricity
website: https://www.ohmconnect.com
---
