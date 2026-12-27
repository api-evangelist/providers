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
  band: agent-aware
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 1
  name: Reposit Power Agentic Access
  operation_count: 39
  slug: reposit-power-agentic-access
  summary_line: 39 operations · 11 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.repositpower.com/
  baseurl_source: declared
  description: Authentication operations
  name: Reposit Power Auth API
  slug: reposit-power-auth-api
- baseURL: https://api.repositpower.com/
  baseurl_source: declared
  description: The battery API from Reposit Power — 1 operation(s) for battery.
  name: Reposit Power Battery API
  slug: reposit-power-battery-api
- baseURL: https://marketapi.repositpower.com
  baseurl_source: contract
  description: API end-points related to export curtailments.
  name: Reposit Power Curtailment API
  slug: reposit-power-curtailment-api
- baseURL: https://api.repositpower.com/
  baseurl_source: declared
  description: Deployment operations
  name: Reposit Power Deployment API
  slug: reposit-power-deployment-api
- baseURL: https://marketapi.repositpower.com
  baseurl_source: contract
  description: API end-points related to export dispatches.
  name: Reposit Power Dispatch API
  slug: reposit-power-dispatch-api
- baseURL: https://api.repositpower.com/
  baseurl_source: declared
  description: The inverter API from Reposit Power — 1 operation(s) for inverter.
  name: Reposit Power Inverter API
  slug: reposit-power-inverter-api
- baseURL: https://marketapi.repositpower.com
  baseurl_source: contract
  description: Indicates this API end-point is available to network organisations.
  name: Reposit Power Network API
  slug: reposit-power-network-api
- baseURL: https://marketapi.repositpower.com
  baseurl_source: contract
  description: API end-points related to deployments.
  name: Reposit Power Node API
  slug: reposit-power-node-api
- baseURL: https://marketapi.repositpower.com
  baseurl_source: contract
  description: API end-points related to powerstations.
  name: Reposit Power Station API
  slug: reposit-power-power-station-api
- baseURL: https://api.repositpower.com/
  baseurl_source: declared
  description: The solar API from Reposit Power — 2 operation(s) for solar.
  name: Reposit Power Solar API
  slug: reposit-power-solar-api
- baseURL: https://marketapi.repositpower.com
  baseurl_source: contract
  description: End-points relating to the management of your Reposit Fleet and marketapi users.
  name: Reposit Power Users API
  slug: reposit-power-users-api
artifact_total: 22
collections:
- collection_type: open
  name: Reposit Customer API - OpenAPI 3.0
  slug: open-reposit-power-customer-api
- collection_type: open
  name: Reposit Power Market API
  slug: open-reposit-power-market-api
common:
- group: other
  href: https://artifacts.apis.io/reposit-power/overlays/reposit-power-customer-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/reposit-power-customer-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/reposit-power/overlays/reposit-power-market-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/reposit-power-market-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/reposit-power/agentic-access/reposit-power-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/reposit-power-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/reposit-power/security/reposit-power-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reposit-power-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/reposit-power/authentication/reposit-power-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reposit-power-authentication.yml
- group: design
  href: https://artifacts.apis.io/reposit-power/conventions/reposit-power-conventions.yml
  title: ''
  type: Conventions
  url: conventions/reposit-power-conventions.yml
- group: design
  href: https://artifacts.apis.io/reposit-power/errors/reposit-power-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/reposit-power-problem-types.yml
- group: design
  href: https://artifacts.apis.io/reposit-power/lifecycle/reposit-power-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/reposit-power-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/reposit-power/lifecycle/reposit-power-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/reposit-power-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/reposit-power/conformance/reposit-power-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reposit-power-conformance.yml
- group: design
  href: https://artifacts.apis.io/reposit-power/data-model/reposit-power-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reposit-power-data-model.yml
- group: build
  href: https://artifacts.apis.io/reposit-power/packages/reposit-power-packages.yml
  title: ''
  type: Packages
  url: packages/reposit-power-packages.yml
- group: build
  href: https://artifacts.apis.io/reposit-power/packages/reposit-power-packages.yml
  title: ''
  type: SDKs
  url: packages/reposit-power-packages.yml
- group: agent
  href: https://artifacts.apis.io/reposit-power/mcp/reposit-power-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/reposit-power-mcp.yml
- group: agent
  href: https://artifacts.apis.io/reposit-power/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/reposit-power/llms/reposit-power-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reposit-power-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://repositpower.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://repositpower.com/blog/rss.xml
- group: start
  title: ''
  type: Login
  url: https://fleet.repositpower.com
- group: operate
  title: ''
  type: Contact
  url: https://repositpower.com/contact-us
- group: company
  title: ''
  type: Website
  url: https://repositpower.com/
- group: company
  title: ''
  type: About
  url: https://repositpower.com/about-us
- group: commercial
  title: ''
  type: Pricing
  url: https://repositpower.com/pricing
- group: operate
  title: ''
  type: FAQ
  url: https://repositpower.com/faqs
- group: operate
  title: ''
  type: Support
  url: https://help.repositpower.com/knowledge
- group: commercial
  title: ''
  type: TermsOfService
  url: https://repositpower.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://repositpower.com/privacy-policy
- group: start
  title: ''
  type: Portal
  url: https://fleet.repositpower.com
- group: docs
  title: ''
  type: APIReference
  url: https://api.repositpower.com/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://marketapi.repositpower.com/docs/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/RepositPower
- group: operate
  title: ''
  type: ContactEmail
  url: mailto:api@repositpower.com
- group: commercial
  href: https://artifacts.apis.io/reposit-power/terms/reposit-power-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/reposit-power-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/reposit-power/privacy/reposit-power-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/reposit-power-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/reposit-power/eligibility/reposit-power-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/reposit-power-eligibility.yml
created: '2026-07-27'
description: 'Reposit Power is an Australian home-energy technology company founded in 2012 and headquartered in Canberra, ACT, that builds the Reposit Controller — a local control device and cloud platform that sits on top of a household''s solar, battery and meter and trades that stored energy into the National Electricity Market on the owner''s behalf, paying the household back as GridCredits and underwriting the result with its No Bill guarantee. It is not a retailer, a distributor or a meter provider; it sits one layer above them in the Australian energy value chain as a distributed-energy-resource aggregator and virtual power plant operator, selling through a national network of solar installers and partnering with retailers and network businesses who dispatch and curtail its fleet. Its API posture is the opposite of the retailer pattern and needs stating plainly. Reposit is NOT a designated Consumer Data Right energy data holder — it does not appear among the 84 energy data-holder
  brands on the ACCC CDR Register, and it is not an accredited data recipient — so the Australian statutory energy mandate simply does not reach it, and the company publishes no CDR page at all. What it does publish, entirely voluntarily and with no obligation compelling it, is two real, downloadable, anonymously readable OpenAPI contracts behind two live Swagger UI pages: a Customer API covering a household''s own solar, inverter, battery state-of-charge, house consumption, grid-meter power and earned GridCredits, and a much larger Market API used by Reposit Fleet that lets network and retailer organisations enumerate nodes, build power stations, pull fleet telemetry and issue export curtailments and dispatches against real homes. Every operational endpoint on both APIs returned 401 anonymously — the contracts are open, the data is not. There is no open market or grid data feed of any kind, no Green Button, no Consumer Data Standards conformance and no reference to IEEE 2030.5, CSIP-AUS,
  OpenADR or IEC CIM anywhere in either specification; the shape is proprietary, with the Australian National Meter Identifier as its only sector identifier.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/reposit-power.png
layout: provider
modified: '2026-09-16'
name: Reposit Power
nav: Providers
network: true
overview: 'Reposit Power publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Auth API, Battery API, Curtailment API, and 8 more. Tagged areas include Energy, Australia, Utilities, Electricity, and Batteries.


  The Reposit Power catalog on APIs.io includes 1 Spectral governance ruleset.


  Reposit Power''s developer surface includes authentication, engineering blog, pricing, FAQ, support, developer portal, API reference, and 28 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Reposit Power API Rules
  rule_count: 57
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 6
  slug: reposit-power-rules
score:
  band: developing
  composite: 44.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 13.2
      score: 16.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.5
  coverage:
    artifact_dirs: 30
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 57.6
    developer_ergonomics: 52.9
    discoverability: 66.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 45.5
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/reposit-power/reposit-power-2026-08-17T081528.png
security:
- kind: authentication
  name: Reposit Power Authentication
  slug: reposit-power-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Reposit Power Domain Security
  slug: reposit-power-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: Build and maintain a Reposit power station
  slug: reposit-power-build-power-station
  url: https://artifacts.apis.io/reposit-power/skills/reposit-power-build-power-station.md
- name: Dispatch a Reposit power station for grid support
  slug: reposit-power-dispatch-fleet-support
  url: https://artifacts.apis.io/reposit-power/skills/reposit-power-dispatch-fleet-support.md
- name: Read Reposit fleet and power station telemetry
  slug: reposit-power-read-fleet-telemetry
  url: https://artifacts.apis.io/reposit-power/skills/reposit-power-read-fleet-telemetry.md
- name: Read a Reposit household's own energy data
  slug: reposit-power-read-household-energy
  url: https://artifacts.apis.io/reposit-power/skills/reposit-power-read-household-energy.md
- name: Run an export curtailment against a Reposit power station
  slug: reposit-power-run-export-curtailment
  url: https://artifacts.apis.io/reposit-power/skills/reposit-power-run-export-curtailment.md
slug: reposit-power
tags:
- Energy
- Australia
- Utilities
- Electricity
- Batteries
- DER
- Virtual Power Plant
- Demand Response
- Solar
- Grid
- Energy Markets
- Smart Metering
- Storage
- Flexibility
website: https://repositpower.com/
---
