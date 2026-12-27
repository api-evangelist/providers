---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - rate-limits
  - security
  - sandbox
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
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The nine partner APIs Flash publishes for Flash PARCS and Flash Valet: eParking (inject and manage parking reservations), Locations (real-time occupancy, garage status and active pricing), Monthly (mo'
  name: Flash Platform Partner APIs
  slug: flash-platform-apis
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/flashparking/plans/flashparking-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flashparking-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/flashparking/rate-limits/flashparking-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flashparking-rate-limits.yml
- group: company
  title: ''
  type: Blog
  url: https://www.flashparking.com/media-center/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.flashparking.com/media-center/feed/
- group: auth
  href: https://artifacts.apis.io/flashparking/security/flashparking-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flashparking-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.flashparking.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.flashos.com/support/home
- group: docs
  title: ''
  type: APIReference
  url: https://help.flashos.com/support/solutions/articles/60001639636-api-integrations-with-flash-parcs-and-flash-valet
- group: operate
  title: ''
  type: Support
  url: https://help.flashos.com/support/tickets/new
- group: company
  title: ''
  type: Blog
  url: https://www.flashparking.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.flashparking.com/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FlashParking-Inc
- group: commercial
  title: ''
  type: Pricing
  url: https://www.flashparking.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.flashparking.com/get-started/
- group: start
  title: ''
  type: Login
  url: https://www.flashparking.com/sign-in/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.flashparking.com/legal/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flashparking.com/legal/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.flashparking.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.flashos.com/support/solutions/60000334952
- group: auth
  title: ''
  type: Compliance
  url: https://www.flashparking.com/news-press/flashparkings-innovative-system-passes-annual-pci-dss-compliance-audit/
- group: operate
  href: https://artifacts.apis.io/flashparking/changelog/flashparking-changelog.yml
  title: Flash product release notes (structured)
  type: ChangeLog
  url: changelog/flashparking-changelog.yml
- group: design
  href: https://artifacts.apis.io/flashparking/lifecycle/flashparking-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/flashparking-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/flashparking/conformance/flashparking-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flashparking-conformance.yml
- group: start
  href: https://artifacts.apis.io/flashparking/sandbox/flashparking-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/flashparking-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/flashparking/llms/flashparking-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flashparking-llms.txt
- group: commercial
  href: https://artifacts.apis.io/flashparking/terms/flashparking-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flashparking-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flashparking/privacy/flashparking-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flashparking-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flashparking/compliance/flashparking-compliance.yml
  title: ''
  type: Attestations
  url: compliance/flashparking-compliance.yml
- group: other
  href: https://artifacts.apis.io/flashparking/eligibility/flashparking-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flashparking-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/flashparking/ai-preferences/flashparking-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/flashparking-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/flashparking/data-license/flashparking-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flashparking-data-license.yml
coverage:
  checked: '2026-08-16'
  detail: Flash names nine partner APIs in a single Freshdesk help-center article but publishes no base URL, no authentication model and no specification for any of them - the article ends at "contact sales@flashparking.com for pricing", and sandbox certification plus production access are sold as a paid monthly add-on.
  evidence:
  - status: 200
    url: https://help.flashos.com/support/solutions/articles/60001639636-api-integrations-with-flash-parcs-and-flash-valet
  - status: 0
    url: https://developer.flashparking.com/
  - status: 0
    url: https://api.flashparking.com/
  - status: 404
    url: https://www.flashparking.com/openapi.json
  - status: 404
    url: https://www.flashparking.com/developers/
  - status: 404
    url: https://www.flashparking.com/.well-known/agent-card.json
  reason: sales-gate
  state: gated
created: '2026-08-16'
description: 'Flash (formerly FlashParking) is an Austin, Texas parking technology company that sells an end-to-end mobility platform to parking asset owners and operators: cloud software (FlashOS), purpose-built PARCS gate and kiosk hardware, Flash Vision LPR/computer-vision cameras, valet and enforcement applications, EV charging, accounts-receivable automation, and a consumer Demand Network reached through its ParkWhiz/Arrive brands. Flash publishes a named catalog of nine partner APIs for Flash PARCS and Flash Valet - eParking, Locations, Monthly, Validations, Customer Service, Price Manager, FlashPass, Vehicle Request and Flash Receipt - used by partners including Ticketmaster, SpotHero, LAZ Parking, Genea and Daktronics. Those APIs are commercially gated: the help center documents what each API does but publishes no base URL, no authentication model and no machine-readable specification, and sandbox certification plus production access carry monthly fees arranged through sales@flashparking.com.'
image: https://www.flashparking.com/wp-content/uploads/flash-fallback.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.flashparking.com over HTTP.
  name: Flashparking MCP Server
  slug: flashparking
modified: '2026-10-06'
name: Flashparking
nav: Providers
network: true
overview: 'Flashparking is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Parking, Mobility, Transportation, and Payments.


  Flashparking''s developer surface includes engineering blog, documentation, API reference, support, pricing, signup flow, changelog, and 24 more developer resources.'
plans:
- name: Flashparking Plans Pricing
  plan_count: 0
  slug: flashparking-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: Flashparking Rate Limits
  slug: flashparking-rate-limits
score:
  band: thin
  composite: 32.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.41
      facet: regulatory
      mean: 13.2
      score: 15.9
      weight: 0.15
    base: 31.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.97
  coverage:
    artifact_dirs: 22
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 66.7
    operational_transparency: 33.3
  previous_composite: 32.0
  provenance:
    conformance: first-party
    mcp: site-plugin
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flashparking/flashparking-2026-09-02T145528.png
security:
- kind: domain-security
  name: Flashparking Domain Security
  slug: flashparking-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flashparking
tags:
- Company
- Parking
- Mobility
- Transportation
- Payments
- IoT
- Computer Vision
- Real Estate
- EV Charging
- Reservations
website: https://www.flashparking.com/
---
