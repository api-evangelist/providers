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
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/greenchoice/security/greenchoice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/greenchoice-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/greenchoice/well-known/greenchoice-well-known.yml
  title: Well-Known Document Probe
  type: WellKnown
  url: well-known/greenchoice-well-known.yml
- group: other
  href: https://artifacts.apis.io/greenchoice/well-known/greenchoice-openid-configuration.json
  title: OpenID Connect Discovery Document
  type: OpenIDConnect
  url: well-known/greenchoice-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/greenchoice/authentication/greenchoice-authentication.yml
  title: Authentication Profile
  type: Authentication
  url: authentication/greenchoice-authentication.yml
- group: auth
  href: https://artifacts.apis.io/greenchoice/scopes/greenchoice-scopes.yml
  title: OAuth Scopes
  type: OAuthScopes
  url: scopes/greenchoice-scopes.yml
- group: design
  href: https://artifacts.apis.io/greenchoice/conformance/greenchoice-conformance.yml
  title: Conformance
  type: Conformance
  url: conformance/greenchoice-conformance.yml
- group: auth
  href: https://artifacts.apis.io/greenchoice/conformance/greenchoice-conformance.yml
  title: Published Compliance and Certification
  type: Compliance
  url: conformance/greenchoice-conformance.yml
- group: build
  href: https://artifacts.apis.io/greenchoice/packages/greenchoice-packages.yml
  title: Client Libraries
  type: Packages
  url: packages/greenchoice-packages.yml
- group: agent
  href: https://artifacts.apis.io/greenchoice/llms/greenchoice-llms.txt
  title: llms.txt
  type: LLMsTxt
  url: llms/greenchoice-llms.txt
- group: commercial
  href: https://artifacts.apis.io/greenchoice/plans/greenchoice-plans-pricing.yml
  title: Plans and Pricing
  type: Plans
  url: plans/greenchoice-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/greenchoice/rate-limits/greenchoice-rate-limits.yml
  title: Rate Limits
  type: RateLimits
  url: rate-limits/greenchoice-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/greenchoice/techradar/greenchoice-tech-radar.yml
  title: Greenchoice Tech Radar
  type: X-TechRadar
  url: techradar/greenchoice-tech-radar.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/greenchoice
- group: company
  title: Greenchoice Website
  type: Website
  url: https://www.greenchoice.nl
- group: operate
  title: Klantenservice
  type: Support
  url: https://www.greenchoice.nl/klantenservice/
- group: commercial
  title: Tarieven
  type: Pricing
  url: https://www.greenchoice.nl/tarieven/
- group: commercial
  title: Voorwaarden
  type: TermsOfService
  url: https://www.greenchoice.nl/klantenservice/voorwaarden/
- group: commercial
  title: Privacy statement
  type: PrivacyPolicy
  url: https://www.greenchoice.nl/privacy/
- group: start
  title: Mijn Greenchoice
  type: Login
  url: https://mijn.greenchoice.nl/
- group: company
  title: Nieuws
  type: Blog
  url: https://www.greenchoice.nl/nieuws/artikelen/
- group: other
  href: https://artifacts.apis.io/greenchoice/privacy/greenchoice-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/greenchoice-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/greenchoice/eligibility/greenchoice-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/greenchoice-eligibility.yml
created: '2025-03-01'
description: 'Greenchoice is a Dutch energy supplier focused on green electricity and gas, offering renewable energy contracts, solar panels, home batteries, heat pumps and EV charging to consumers and businesses in the Netherlands. It runs no developer programme and publishes no API: the only machine-readable contract on any Greenchoice host is the OpenID Connect discovery document behind its own customer single sign-on at sso.greenchoice.nl.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/greenchoice.png
layout: provider
modified: '2026-09-12'
name: Greenchoice
nav: Providers
network: true
overview: 'Greenchoice is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Electricity, Gas, Renewables, and Sustainability.


  Greenchoice''s developer surface includes authentication, support, pricing, engineering blog, and 18 more developer resources.'
plans:
- name: Greenchoice Plans Pricing
  plan_count: 0
  slug: greenchoice-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Greenchoice Rate Limits
  slug: greenchoice-rate-limits
scopes:
- name: Greenchoice Scopes
  scope_count: 6
  slug: greenchoice-scopes
  summary_line: 6 scopes · authorization_code/client_credentials/device_code
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.72
      facet: regulatory
      mean: 13.2
      score: 31.3
      weight: 0.15
    base: 21.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.94
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 23.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 31.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/greenchoice/greenchoice-2026-06-20T182358.png
security:
- kind: authentication
  name: Greenchoice Authentication
  slug: greenchoice-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Greenchoice Domain Security
  slug: greenchoice-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: greenchoice
tags:
- Energy
- Electricity
- Gas
- Renewables
- Sustainability
- Netherlands
website: https://www.greenchoice.nl
---
