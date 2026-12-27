---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/place/security/place-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/place-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/place/well-known/place-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/place-well-known.yml
- group: auth
  href: https://artifacts.apis.io/place/authentication/place-authentication.yml
  title: ''
  type: Authentication
  url: authentication/place-authentication.yml
- group: auth
  href: https://artifacts.apis.io/place/scopes/place-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/place-scopes.yml
- group: design
  href: https://artifacts.apis.io/place/conformance/place-conformance.yml
  title: ''
  type: Conformance
  url: conformance/place-conformance.yml
- group: agent
  href: https://artifacts.apis.io/place/llms/place-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/place-llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PLACE-INC
- group: company
  title: ''
  type: Website
  url: https://place.com/
- group: other
  title: ''
  type: Platform
  url: https://place.com/platform/
- group: other
  title: ''
  type: Technology
  url: https://place.com/real-estate-technology/
- group: company
  title: ''
  type: About
  url: https://place.com/about-place/
- group: company
  title: ''
  type: Blog
  url: https://place.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://place.com/feed/
- group: company
  title: ''
  type: Press
  url: https://place.com/press/
- group: operate
  title: ''
  type: Support
  url: https://place.com/contact/
- group: start
  title: ''
  type: SignUp
  url: https://place.com/join/
- group: start
  title: ''
  type: Login
  url: https://place.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://place.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://place.com/privacy-policy/
- group: company
  title: ''
  type: Careers
  url: https://place.com/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/placeinc
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://forgeglobal.com/place_stock/
- group: commercial
  href: https://artifacts.apis.io/place/terms/place-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/place-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/place/privacy/place-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/place-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/place/eligibility/place-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/place-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/place/ai-preferences/place-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/place-ai-preferences.yml
coverage:
  checked: '2026-08-05'
  detail: PLACE ships its real-estate operating platform only to contracted teams behind Okta single sign-on — there is no developer.place.com, docs.place.com or api.place.com host in DNS, the platform page never mentions an API, and the only machine-readable documents on any PLACE host are the OIDC/OAuth discovery blobs its sign-on servers emit.
  evidence:
  - status: 0
    url: https://developer.place.com/
  - status: 404
    url: https://place.com/llms.txt
  - status: 404
    url: https://place.com/.well-known/api-catalog
  - status: 200
    url: https://place.com/platform/
  - status: 200
    url: https://sso.place.com/.well-known/openid-configuration
  reason: no-developer-program
  state: none
created: '2026-08-05'
description: PLACE, Inc. is a Bellingham, Washington real estate technology and business-services company founded in 2020 by Ben Kinney and Chris Suarez. It sells an end-to-end operating platform to real estate teams, agents and brokerages — a CRM with lead-generation websites, transaction management, automated marketing, mobile apps and AI tooling — bundled with shared back-office services covering accounting, hiring, training, finance and digital advertising, plus adjacent mortgage, title and escrow, insurance, property management and home-services offerings. PLACE partners with teams in 500+ locations across the United States and Canada, raised a $100M Series A led by a division of Goldman Sachs Asset Management at unicorn valuation, and acquired MLS data platform Remine to extend its technology ecosystem. The platform is delivered only to contracted teams behind single sign-on; PLACE publishes no public API, developer portal, SDK or machine-readable specification.
image: https://place.com/wp-content/uploads/2025/12/Group-8805.jpg
layout: provider
modified: '2026-08-05'
name: PLACE
nav: Providers
network: true
overview: 'PLACE is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, PropTech, CRM, and Transaction Management.


  PLACE''s developer surface includes authentication, engineering blog, support, signup flow, and 22 more developer resources.'
random_paper: 37
scopes:
- name: PLACE Scopes
  scope_count: 8
  slug: place-scopes
  summary_line: 8 scopes · authorizationCode
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.03
      facet: regulatory
      mean: 20.6
      score: 27.5
      weight: 0.15
    base: 18.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.71
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 19.7
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 27.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/place/place-2026-09-02T151347.png
security:
- kind: authentication
  name: PLACE Authentication
  slug: place-authentication
  summary_line: openIdConnect/oauth2 · 3 schemes
- kind: domain-security
  name: PLACE Domain Security
  slug: place-domain-security
  summary_line: TLSv1.3 · DMARC
slug: place
tags:
- Company
- Real Estate
- PropTech
- CRM
- Transaction Management
- Brokerage
- MLS
- Mortgage
- Title and Escrow
- Business Services
- Identity
website: https://place.com/
---
