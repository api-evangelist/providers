---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Chargefox's Open Charge Point Interface implementation in the Charge Point Operator role, used for roaming so that another network's drivers can authorise, charge and be billed on Chargefox infrastruc
  name: Chargefox OCPI CPO API
  slug: chargefox-ocpi-cpo-api
- baseURL: https://app.chargefox.com/api/fleets/v1
  baseurl_source: declared
  description: The Fleets API from Chargefox — 4 operation(s) for fleets.
  name: Chargefox Fleets API
  phrasing_intents:
  - id: getApiFleetsV1Usage
    intent: List fleet charge sessions on the network
    question: How do I see all the charge sessions completed by my fleet's vehicles on the Chargefox network?
  - id: getApiFleetsV1Sessions
    intent: List charge sessions at fleet-owned stations
    question: Which charge sessions happened at my fleet's own charge stations?
  - id: getApiFleetsV1Vehicles
    intent: List vehicles managed by a fleet
    question: Which vehicles are managed by my fleet on the Chargefox platform?
  - id: getApiFleetsV1Invoices
    intent: List fleet invoices
    question: What invoices have been issued to my fleet's organisation?
  phrasing_ops: 4
  slug: chargefox-fleets-api
artifact_total: 15
collections:
- collection_type: open
  name: Fleets API
  slug: open-chargefox-fleets-api
common:
- group: other
  href: https://artifacts.apis.io/chargefox/capabilities/chargefox-capability-edges.yml
  title: Chargefox Business Capability Map
  type: CapabilityMap
  url: capabilities/chargefox-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/chargefox/mcp/chargefox-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/chargefox-mcp.yml
- group: auth
  href: https://artifacts.apis.io/chargefox/security/chargefox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chargefox-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/chargefox/authentication/chargefox-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chargefox-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.chargefox.com/
- group: docs
  title: ''
  type: Documentation
  url: https://app.chargefox.com/developers/docs/getting_started
- group: docs
  title: ''
  type: APIReference
  url: https://app.chargefox.com/developers/docs/fleets
- group: operate
  title: ''
  type: RateLimits
  url: https://app.chargefox.com/developers/docs/rate_limits
- group: other
  title: ''
  type: Application
  url: https://app.chargefox.com/
- group: company
  title: ''
  type: Blog
  url: https://www.chargefox.com/news
- group: operate
  title: ''
  type: Support
  url: https://support.chargefox.com/hc/en-au
- group: operate
  title: ''
  type: Contact
  url: https://www.chargefox.com/get-in-touch
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.chargefox.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.chargefox.com/legal/terms-conditions
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chargefox
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/chargefox
- group: company
  title: ''
  type: About
  url: https://www.chargefox.com/company
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.chargefox.com/developers/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://app.chargefox.com/developers/docs/getting_started
- group: start
  title: ''
  type: Login
  url: https://app.chargefox.com/users/sign_in
- group: operate
  title: ''
  type: StatusPage
  url: https://www.chargefox.com/status
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.chargefox.com/
- group: design
  href: https://artifacts.apis.io/chargefox/lifecycle/chargefox-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chargefox-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chargefox/conformance/chargefox-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chargefox-conformance.yml
- group: design
  href: https://artifacts.apis.io/chargefox/conventions/chargefox-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chargefox-conventions.yml
- group: design
  href: https://artifacts.apis.io/chargefox/errors/chargefox-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chargefox-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chargefox/data-model/chargefox-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chargefox-data-model.yml
- group: build
  href: https://artifacts.apis.io/chargefox/packages/chargefox-packages.yml
  title: ''
  type: Packages
  url: packages/chargefox-packages.yml
- group: agent
  href: https://artifacts.apis.io/chargefox/well-known/chargefox-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chargefox-well-known.yml
- group: agent
  href: https://artifacts.apis.io/chargefox/llms/chargefox-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chargefox-llms.txt
- group: agent
  href: https://artifacts.apis.io/chargefox/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/chargefox/examples/_index.yml
  title: ''
  type: Examples
  url: examples/_index.yml
- group: other
  href: https://artifacts.apis.io/chargefox/overlays/chargefox-fleets-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/chargefox-fleets-api-overlay.yaml
- group: operate
  href: https://artifacts.apis.io/chargefox/rate-limits/chargefox-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chargefox-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/chargefox/privacy/chargefox-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chargefox-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chargefox/compliance/chargefox-compliance.yml
  title: ''
  type: Attestations
  url: compliance/chargefox-compliance.yml
created: '2026-07-27'
description: 'Chargefox is Australia''s largest public electric-vehicle charging network and, since 2023, a charging software platform rather than a hardware owner. Founded in 2017 and headquartered in Melbourne, it was acquired outright in 2022 by Australian Motoring Services, the joint vehicle of six state motoring clubs — NRMA, RACV, RACQ, RAA, RAC and RACT — which makes it one of the very few member-owned pieces of national energy infrastructure in the country. Its own company page claims 2,200+ public charging plugs, 5,000+ charging sessions a day and 170,000+ app downloads. In the Australian energy value chain it sits downstream of the retailer and the meter: it does not generate, transmit or sell electricity as a licensed retailer, it operates the charge points other businesses, councils and governments own, authorises drivers, meters the session, prices it and settles it. That position is exactly why the Consumer Data Right does not touch it. Chargefox does NOT appear among the 84
  energy data-holder brands on the ACCC CDR Register checked on 2026-07-27 — even though Arcline by RACV, an energy retailer owned by one of Chargefox''s own shareholder clubs, does — so the statutory mandate that produced Australia''s identical fifty-bank banking contract stops at the retail electricity licence and never reaches the charge point. What Chargefox has instead is an entirely voluntary, entirely commercial API posture built on a genuine industry standard. It publishes a real, anonymously readable developer documentation site at https://app.chargefox.com/developers/docs carrying a Redoc-rendered OpenAPI 3.0.1 contract for a four-endpoint Fleets API, and its own rate-limit documentation enumerates a full Open Charge Point Interface CPO implementation across OCPI 2.1.1, 2.2 and 2.2.1 covering locations, sessions, CDRs, tariffs, tokens and commands. Every one of those endpoints is closed. Anonymous probes returned 401 with `WWW-Authenticate: Token realm="Application"` on the OCPI
  paths and 401 on the Fleets paths, and no anonymous locations, tariff or network-status feed of any kind could be found, so Chargefox publishes zero open market data and zero consumer data — a documented standard, fully implemented, entirely behind a commercial gate.'
examples:
- key_count: 2
  name: Chargefox Fleets Invoices 200
  slug: chargefox-fleets-invoices-200
- key_count: 2
  name: Chargefox Fleets Sessions 200
  slug: chargefox-fleets-sessions-200
- key_count: 2
  name: Chargefox Fleets Usage 200
  slug: chargefox-fleets-usage-200
- key_count: 2
  name: Chargefox Fleets Vehicles 200
  slug: chargefox-fleets-vehicles-200
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/chargefox.png
layout: provider
modified: '2026-07-27'
name: Chargefox
nav: Providers
network: true
overview: 'Chargefox publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Fleets API, and 1 more. Tagged areas include Energy, Australia, EV Charging, Electricity, and Utilities.


  The Chargefox catalog on APIs.io includes 1 Spectral governance ruleset.


  Chargefox''s developer surface includes authentication, documentation, API reference, engineering blog, support, getting-started guide, code examples, and 29 more developer resources.'
random_paper: 31
rate_limits:
- limit_count: 25
  name: Chargefox Rate Limits
  slug: chargefox-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Chargefox API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: chargefox-rules
score:
  band: developing
  composite: 51.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 13.2
      score: 21.6
      weight: 0.15
    base: 49.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.99
  coverage:
    artifact_dirs: 31
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 52.3
    developer_ergonomics: 57.6
    discoverability: 66.1
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 51.0
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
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
screenshot: https://apis.io/screenshots/chargefox/chargefox-2026-08-07T163259.png
security:
- kind: authentication
  name: Chargefox Authentication
  slug: chargefox-authentication
  summary_line: http/custom · 2 schemes
- kind: domain-security
  name: Chargefox Domain Security
  slug: chargefox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Chargefox Trust Center
  slug: chargefox-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: Audit a Chargefox fleet's vehicle register and RFID cards
  slug: chargefox-audit-fleet-vehicle-register
  url: https://artifacts.apis.io/chargefox/skills/chargefox-audit-fleet-vehicle-register.md
- name: Reconcile fleet charging costs against a Chargefox invoice
  slug: chargefox-reconcile-fleet-charging-costs
  url: https://artifacts.apis.io/chargefox/skills/chargefox-reconcile-fleet-charging-costs.md
- name: Report charge-station revenue for a Chargefox site host
  slug: chargefox-report-site-host-revenue
  url: https://artifacts.apis.io/chargefox/skills/chargefox-report-site-host-revenue.md
slug: chargefox
tags:
- Energy
- Australia
- EV Charging
- Electricity
- Utilities
- OCPI
- Charge Point Operator
- Roaming
- Fleet Management
- Mobility
- Charging Sessions
- Electrification
website: https://www.chargefox.com/
---
