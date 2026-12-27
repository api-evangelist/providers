---
access_model:
  confidence: low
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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: char.gy Agentic Access
  operation_count: 2
  slug: chargy-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: char.gy's commercial Open Charge Point Interface implementation in the Charge Point Operator role, used so that another network's drivers can authorise, charge and be settled on char.gy infrastructure
  name: char.gy OCPI CPO Roaming API
  slug: chargy-ocpi-cpo-api
- baseURL: https://char.gy/open-ocpi
  baseurl_source: declared
  conformant_ops: 0
  description: Reference and availability data for char.gy charge points.
  name: char.gy Locations API
  slug: chargy-locations-api
- baseURL: https://char.gy/open-ocpi
  baseurl_source: declared
  conformant_ops: 0
  description: Published price components for char.gy charging sessions.
  name: char.gy Tariffs API
  slug: chargy-tariffs-api
artifact_total: 12
collections:
- collection_type: open
  name: char.gy Open Charge Point Data API
  slug: open-chargy-open-charge-point-data
common:
- group: other
  href: https://artifacts.apis.io/chargy/overlays/chargy-open-charge-point-data-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/chargy-open-charge-point-data-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/chargy/mcp/chargy-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/chargy-mcp.yml
- group: agent
  href: https://artifacts.apis.io/chargy/agentic-access/chargy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chargy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/chargy/security/chargy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chargy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/chargy/authentication/chargy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chargy-authentication.yml
- group: design
  href: https://artifacts.apis.io/chargy/conventions/chargy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chargy-conventions.yml
- group: design
  href: https://artifacts.apis.io/chargy/conformance/chargy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chargy-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://help.char.gy/support/solutions/articles/77000576948-public-charge-point-regulations-2023
- group: design
  href: https://artifacts.apis.io/chargy/lifecycle/chargy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chargy-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chargy/data-model/chargy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chargy-data-model.yml
- group: agent
  href: https://artifacts.apis.io/chargy/llms/chargy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chargy-llms.txt
- group: agent
  href: https://artifacts.apis.io/chargy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://char.gy/
- group: docs
  title: ''
  type: Documentation
  url: https://help.char.gy/support/solutions/articles/77000576948-public-charge-point-regulations-2023
- group: company
  title: ''
  type: About
  url: https://char.gy/us/about
- group: other
  title: ''
  type: Products
  url: https://char.gy/us/our-products-ev-charging
- group: company
  title: ''
  type: Partners
  url: https://char.gy/us/partners
- group: other
  title: ''
  type: Drivers
  url: https://char.gy/us/drivers
- group: commercial
  title: ''
  type: Pricing
  url: https://char.gy/us/pricing
- group: company
  title: ''
  type: Blog
  url: https://char.gy/us/news
- group: operate
  title: ''
  type: Support
  url: https://help.char.gy/
- group: operate
  title: ''
  type: Contact
  url: https://char.gy/us/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://char.gy/us/privacy-notice
- group: commercial
  title: ''
  type: TermsOfService
  url: https://char.gy/us/terms-of-use
- group: start
  title: ''
  type: SignUp
  url: https://char.gy/users/payg_registrations/new
- group: start
  title: ''
  type: Login
  url: https://char.gy/users/sign_in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/char-gy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/char.gy
- group: other
  title: ''
  type: Application
  url: https://apps.apple.com/app/1636840750
- group: other
  title: ''
  type: Application
  url: https://play.google.com/store/apps/details?id=com.chargy_limited.driverapp
- group: commercial
  href: https://artifacts.apis.io/chargy/terms/chargy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chargy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chargy/privacy/chargy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chargy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chargy/eligibility/chargy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chargy-eligibility.yml
created: '2026-07-27'
description: 'char.gy is a British public electric-vehicle charge point operator that specialises in on-street charging for the roughly forty percent of UK households with no off-street parking, and it is best known for putting the charger inside the lamp post. Founded by Richard Stobart out of the digital agency Unboxed, it installed its first public charger in Marlow, Buckinghamshire in 2018, is now led by CEO John Lewis from Floor 5, 55 King William St, London EC4R 9AD, and is backed with £100m by Zouk Capital through the UK Government-backed Charging Infrastructure Investment Fund. Its own about page claims over 5,000 charge points and 28.3 million kg of CO2 saved, and its live open data feed returned an x-total-count of 5,409 locations on 2026-07-27. In the UK energy value chain it sits at the very end of the wire: it is not a licensed supplier, not a network operator and not a metering agent, it operates charge points on street furniture owned by local authorities — Haringey, Southwark,
  Brent, Barnet, Harrow, Coventry, Brighton and Hove, Richmond and Wandsworth, Enfield and others — authorising drivers, metering the session and pricing it. Britain has no consumer data-portability mandate for energy equivalent to Australia''s Consumer Data Right, so nothing compels char.gy to expose an individual driver''s usage or billing data through an API, and it does not: there is no consumer API, no OAuth server, no OpenID Connect discovery document and no accredited-recipient scheme anywhere on the domain. What Britain DID mandate here is open infrastructure data. The Public Charge Point Regulations 2023 (SI 2023/1168), Part 4 regulation 10(5), require every charge point operator to make reference data and availability data available to the public free of charge, in a machine readable format, and — the crucial clause — "without any requirement to agree to terms and conditions regarding the use of that data". char.gy complies, and the compliance is real rather than claimed: it publishes
  an OCPI-shaped Locations feed and an OCPI-shaped Tariffs feed at https://char.gy/open-ocpi/locations and https://char.gy/open-ocpi/tariffs, both of which returned HTTP 200 with application/json to a completely anonymous GET on 2026-07-27, paginated with x-total-count, x-limit and RFC 5988 Link rel="next" headers, carrying real GB*CGY*E*NNNNN EVSE identifiers, IEC 62196 Type 2 connectors, per-connector tariff_ids and time-of-day restricted pence-per-kWh price components. The posture is therefore the clean split this sector keeps producing, but rotated: market and infrastructure data wide open and genuinely ungated because a regulation forbids gating it, consumer data entirely absent because no regulation asks for it, and the commercial OCPI CPO roaming interface at /ocpi/cpo/ closed behind OCPI Token authorization for partner e-mobility service providers. There is no developer portal — the entire public documentation for the open API is a single Freshdesk help-centre article.'
examples:
- key_count: 4
  name: char.gy Locations Response
  slug: chargy-locations-response
- key_count: 4
  name: char.gy Tariffs Response
  slug: chargy-tariffs-response
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/chargy.png
layout: provider
modified: '2026-07-27'
name: char.gy
nav: Providers
network: true
overview: 'char.gy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Locations API, Tariffs API, and 1 more. Tagged areas include Energy, United Kingdom, EV Charging, Electricity, and Utilities.


  The char.gy catalog on APIs.io includes 1 Spectral governance ruleset.


  char.gy''s developer surface includes authentication, documentation, pricing, engineering blog, support, signup flow, and 27 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: char.gy API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: chargy-rules
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 13.2
      score: 21.6
      weight: 0.15
    base: 32.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.46
  coverage:
    artifact_dirs: 27
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 31.8
    contract_quality: 18.3
    developer_ergonomics: 29.7
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 33.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 21.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/chargy/chargy-2026-08-07T163259.png
security:
- kind: authentication
  name: char.gy Authentication
  slug: chargy-authentication
  summary_line: none/http · 2 schemes
- kind: domain-security
  name: char.gy Domain Security
  slug: chargy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Find char.gy charge points and what they cost
  slug: chargy-find-charge-points-and-prices
  url: https://artifacts.apis.io/chargy/skills/chargy-find-charge-points-and-prices.md
- name: Keep a local mirror of the char.gy open charge point dataset in sync
  slug: chargy-sync-open-charge-data
  url: https://artifacts.apis.io/chargy/skills/chargy-sync-open-charge-data.md
slug: chargy
tags:
- Energy
- United Kingdom
- EV Charging
- Electricity
- Utilities
- OCPI
- Charge Point Operator
- Open Data
- Roaming
- Tariffs
- Mobility
- Electrification
website: https://char.gy/
---
