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
- group: auth
  href: https://artifacts.apis.io/ovo-energy/security/ovo-energy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ovo-energy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ovo-energy/security/ovo-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ovo-energy-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ovo-energy/well-known/ovo-energy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ovo-energy-well-known.yml
- group: design
  href: https://artifacts.apis.io/ovo-energy/conformance/ovo-energy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ovo-energy-conformance.yml
- group: build
  href: https://artifacts.apis.io/ovo-energy/packages/ovo-energy-packages.yml
  title: ''
  type: Packages
  url: packages/ovo-energy-packages.yml
- group: agent
  href: https://artifacts.apis.io/ovo-energy/llms/ovo-energy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ovo-energy-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.ovoenergy.com/
- group: company
  title: ''
  type: About
  url: https://www.ovoenergy.com/about
- group: company
  title: ''
  type: GroupWebsite
  url: https://company.ovo.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ovotech
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ovoenergy
- group: company
  title: ''
  type: Blog
  url: https://www.ovoenergy.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.ovoenergy.com/help
- group: operate
  title: ''
  type: Forum
  url: https://forum.ovoenergy.com/
- group: start
  title: ''
  type: CustomerPortal
  url: https://my.ovoenergy.com/login
- group: start
  title: ''
  type: Login
  url: https://my.ovoenergy.com/login
- group: start
  title: ''
  type: SignUp
  url: https://www.ovoenergy.com/get-energy-quote
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ovoenergy.com/home-energy-plans
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ovoenergy.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ovoenergy.com/terms
- group: auth
  href: https://artifacts.apis.io/ovo-energy/well-known/ovo-energy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ovo-energy-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.ovoenergy.com/security
- group: company
  title: ''
  type: Careers
  url: https://careers.ovo.com/
- group: commercial
  href: https://artifacts.apis.io/ovo-energy/terms/ovo-energy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ovo-energy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ovo-energy/privacy/ovo-energy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ovo-energy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ovo-energy/eligibility/ovo-energy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ovo-energy-eligibility.yml
created: '2026-07-27'
description: 'OVO Energy is a United Kingdom household electricity and gas supplier founded in Bristol in 2009 by Stephen Fitzpatrick, and — after absorbing SSE''s household energy business in January 2020 — the third-largest domestic supplier in Great Britain with roughly four million home energy customers. It sits at the retail end of the GB energy value chain: buying wholesale, holding an Ofgem supply licence, settling through Elexon, reading SMETS2 smart meters over the licensed Smart DCC network, and billing the customer, alongside solar, home battery, heat pump, EV smart-charging (Charge Anytime) and demand-flexibility (Power Move) propositions. Its parent OVO Group also owns Kaluza, an API-first energy intelligence platform licensed to utilities worldwide — the direct British analogue to Octopus Energy''s Kraken — but that platform is a separate brand on a separate domain, and none of its API surface is published under OVO Energy. OVO Energy''s own API posture is closed: no developer
  portal, no API documentation, no machine-readable contract, and no third-party route to a customer''s usage or billing data. developer.ovoenergy.com, developers.ovoenergy.com, docs.ovoenergy.com and data.ovoenergy.com do not resolve; /developers, /api, /docs, /openapi.json and /.well-known/openid-configuration all return 404; api.ovoenergy.com resolves and is live but answers every path with a bare text/plain 404 ("No context-path matches the request URI"). The only consumer data surface found is undocumented and unsupported — smartpaymapi.ovoenergy.com/usage/api/half-hourly returns HTTP 401 JSON to an anonymous caller and serves half-hourly smart-meter consumption only to a signed-in OVO customer session. Britain mandated the metering INFRASTRUCTURE, not a data right: OVO is bound by the Smart Energy Code and the DCC, which is live and implemented, but no consumer data-portability mandate equivalent to Australia''s Consumer Data Right or Ontario''s Green Button applies to it. The Australian
  namesake, OVO Energy Pty Ltd, IS a designated CDR energy data holder — but it was acquired outright by AGL Energy in April 2024 and is no longer part of this organization, so that obligation does not attach here. Consumer data is closed, open market data is published by other GB parties (NESO, Elexon, the DNOs), and on 11 May 2026 OVO agreed the sale of this retail business to E.ON, with Kaluza explicitly excluded from the deal.'
image: https://www.ovoenergy.com/apple-touch-icon.png
layout: provider
modified: '2026-07-27'
name: OVO Energy
nav: Providers
network: true
overview: 'OVO Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, United Kingdom, Utilities, Electricity, and Gas.


  OVO Energy''s developer surface includes engineering blog, support, signup flow, pricing, and 22 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 13.2
      score: 23.3
      weight: 0.15
    base: 17.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.49
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 19.5
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ovo-energy/ovo-energy-2026-08-07T191145.png
security:
- kind: domain-security
  name: OVO Energy Domain Security
  slug: ovo-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: OVO Energy Vulnerability Disclosure
  slug: ovo-energy-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: ovo-energy
tags:
- Energy
- United Kingdom
- Utilities
- Electricity
- Gas
- Smart Metering
- Energy Retail
- Solar
- EV Charging
- Demand Response
website: https://www.ovoenergy.com/
---
