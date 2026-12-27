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
api_count: 1
apis:
- description: Live production API host for Evie mobile app, undocumented and returns 404 for anonymous callers.
  name: Evie Charging API
  slug: evie-charging-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/evie-networks/hosts/evie-networks-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/evie-networks-hosts.yml
- group: other
  href: https://artifacts.apis.io/evie-networks/vendors/evie-networks-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/evie-networks-vendors.yml
- group: auth
  href: https://artifacts.apis.io/evie-networks/security/evie-networks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evie-networks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://evie.com.au/
- group: company
  title: ''
  type: About
  url: https://evie.com.au/about-evie/
- group: company
  title: ''
  type: Blog
  url: https://evie.com.au/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://evie.com.au/feed/
- group: operate
  title: ''
  type: Support
  url: https://evie.com.au/help-center/
- group: operate
  title: ''
  type: FAQ
  url: https://evie.com.au/frequently-asked-questions/
- group: operate
  title: ''
  type: ContactUs
  url: https://evie.com.au/contact-us/
- group: company
  title: ''
  type: Careers
  url: https://evie.com.au/about-evie/careers/
- group: other
  title: ''
  type: Team
  url: https://evie.com.au/about-evie/our-team/
- group: agent
  href: https://artifacts.apis.io/evie-networks/llms/evie-networks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evie-networks-llms.txt
- group: design
  href: https://artifacts.apis.io/evie-networks/conformance/evie-networks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/evie-networks-conformance.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://evie.com.au/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://evie.com.au/terms-of-service/
- group: company
  title: ''
  type: LinkedIn
  url: https://au.linkedin.com/company/evie-networks
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/goevie
- group: commercial
  href: https://artifacts.apis.io/evie-networks/terms/evie-networks-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/evie-networks-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/evie-networks/privacy/evie-networks-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/evie-networks-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/evie-networks/eligibility/evie-networks-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/evie-networks-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/evie-networks/ai-preferences/evie-networks-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/evie-networks-ai-preferences.yml
coverage:
  checked: '2026-12-20'
  detail: The provider's API host api.goevie.com.au returns 404 for anonymous GETs and no machine‑readable spec is published.
  evidence:
  - status: 404
    url: https://api.goevie.com.au/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-27'
description: 'Evie Networks is an Australian electric-vehicle charging infrastructure company, founded in 2017 and backed by the St Baker Energy Innovation Fund, that owns and operates one of the country''s largest DC fast and ultrafast public charging networks across 300+ locations in every state and territory. It sits downstream of the electricity retail market as a charge point operator (CPO) and e-mobility service provider, buying energy and reselling it as charging sessions to drivers and fleets, and it also builds and operates charging assets for site hosts, councils, dealerships and commercial property owners. Its API posture is closed: as of 2026-07-27 there is no developer portal, no published API documentation, no OpenAPI or other machine-readable contract, and no named support for the EV charging interoperability standards (OCPP, OCPI, ISO 15118). Evie is not a designated data holder under Australia''s Consumer Data Right energy regime — the CDR Register''s public energy data-holder
  brand summary lists 84 brands and Evie is not among them — so the statutory data mandate that produced identical APIs across Australian banks and energy retailers does not reach the EV charging layer at all. A live production API host exists at api.goevie.com.au serving the Evie Charging mobile app, but it is undocumented, unadvertised and returns a Google Cloud Endpoints 404 to anonymous callers. Neither consumer charging-session data nor network/market data is published through any documented public interface; charger location data reaches developers only through third-party aggregators.'
image: https://evie.com.au/wp-content/uploads/2023/07/evie-favicon-300x300.png
layout: provider
modified: '2026-07-27'
name: Evie Networks
nav: Providers
network: true
overview: 'Evie Networks is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Australia, EV Charging, Electricity, and Utilities.


  Evie Networks'' developer surface includes engineering blog, support, FAQ, and 19 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.11
      facet: regulatory
      mean: 13.2
      score: 13.9
      weight: 0.15
    base: 14.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.52
  coverage:
    artifact_dirs: 17
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.9
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 13.6
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/evie-networks/evie-networks-2026-08-07T165052.png
security:
- kind: domain-security
  name: Evie Networks Domain Security
  slug: evie-networks-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: evie-networks
tags:
- Energy
- Australia
- EV Charging
- Electricity
- Utilities
- E-Mobility
- Charging Infrastructure
- Fleet Management
- Transport Electrification
website: https://evie.com.au/
---
