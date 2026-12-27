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
  url: https://www.rimac-automobili.com/
- group: company
  title: ''
  type: About
  url: https://www.rimac-automobili.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://www.rimac-newsroom.com/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.rimac-automobili.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://www.rimac-automobili.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rimac-automobili.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rimac-automobili.com/legal-notice/
- group: auth
  title: ''
  type: Compliance
  url: https://www.rimac-automobili.com/legal-and-compliance-documents/
- group: company
  title: ''
  type: Careers
  url: https://www.rimac-group.com/careers/
- group: auth
  href: https://artifacts.apis.io/rimac-automobili/security/rimac-automobili-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rimac-automobili-domain-security.yml
- group: design
  href: https://artifacts.apis.io/rimac-automobili/conformance/rimac-automobili-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rimac-automobili-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rimac-automobili/llms/rimac-automobili-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rimac-automobili-llms.txt
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://forgeglobal.com/rimac-automobili_stock/
- group: commercial
  href: https://artifacts.apis.io/rimac-automobili/terms/rimac-automobili-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rimac-automobili-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rimac-automobili/privacy/rimac-automobili-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rimac-automobili-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rimac-automobili/eligibility/rimac-automobili-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rimac-automobili-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/rimac-automobili/data-license/rimac-automobili-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rimac-automobili-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: Rimac Automobili builds electric hypercars and keeps its vehicle software entirely in-house — its connected-car backend is a private MQTT telemetry platform serving only Rimac's own owner apps, and the corporate site has no /developers or /api section at all (both return HTTP 404), no /.well-known/ document on any of seven Rimac hosts, and no OpenAPI at any API-host root.
  evidence:
  - status: 404
    url: https://www.rimac-automobili.com/developers
  - status: 404
    url: https://www.rimac-automobili.com/api
  - status: 404
    url: https://www.rimac-automobili.com/openapi.json
  - status: 404
    url: https://www.rimac-technology.com/openapi.json
  - status: 404
    url: https://www.rimac-automobili.com/.well-known/agent-card.json
  - status: 404
    url: https://www.rimac-automobili.com/.well-known/security.txt
  - status: 404
    url: https://www.rimac-automobili.com/llms.txt
  - status: 200
    url: https://www.rimac-automobili.com/
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: Rimac Automobili d.o.o. is a Croatian electric hypercar manufacturer and automotive technology company founded by Mate Rimac in 2009 and headquartered at the Rimac Campus in Kerestinec, near Zagreb. It designs and builds the Nevera and Nevera R all-electric hypercars, and develops the vehicle software, infotainment, connectivity and telemetry stack that runs them in-house. Since the 2021 formation of the Bugatti Rimac joint venture with Porsche, the group's component and OEM-supply business was carved out into the sister company Rimac Technology, while Rimac Automobili remains the vehicle brand. Rimac operates a private, customer-only connected-vehicle backend — an MQTT-based telemetry platform feeding first-party iOS and Android owner apps with location, charging, battery and driving-performance data, plus over-the-air update and remote command channels — but it publishes no public developer program, developer portal, API reference, or machine-readable API contract of any kind.
  This profile is maintained in the API Evangelist network for company and portfolio tracking.
image: https://cloudfront.rimac-automobili.com/wp-content/uploads/2023/07/18115344/7-HYPERGARAGE-2880x1920.jpg
layout: provider
modified: '2026-08-26'
name: Rimac Automobili
nav: Providers
network: true
overview: 'Rimac Automobili is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Electric Vehicles, Manufacturing, and Automotive Technology.


  Rimac Automobili''s developer surface includes engineering blog, support, and 15 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    base: 13.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.03
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - croatia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 14.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rimac-automobili/rimac-automobili-2026-10-11T192202.png
security:
- kind: domain-security
  name: Rimac Automobili Domain Security
  slug: rimac-automobili-domain-security
  summary_line: TLSv1.2 · DMARC
slug: rimac-automobili
tags:
- Company
- Automotive
- Electric Vehicles
- Manufacturing
- Automotive Technology
- Hypercars
- Connected Vehicles
- Telematics
- Croatia
- Mobility
website: https://www.rimac-automobili.com/
---
