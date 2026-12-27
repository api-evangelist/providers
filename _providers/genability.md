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
  - sandbox
  - '{''url'': ''https://genability.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.arcadia.com/platform?utm_source=genability — a different registrable domain (genability.com -> arcadia.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Genability Agentic Access
  operation_count: 33
  slug: genability-agentic-access
  summary_line: 33 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.genability.com
  baseurl_source: declared
  description: The GET API from Genability — 1 operation(s) for get.
  name: Genability GET API
  phrasing_intents:
  - id: get-utility-taxes
    intent: List utility taxes
    question: What taxes apply to a given territory?
  phrasing_ops: 1
  slug: genability-get-api
- baseURL: https://api.genability.com
  baseurl_source: declared
  description: The Rest API from Genability — 32 operation(s) for rest.
  name: Genability Rest API
  phrasing_intents:
  - id: echo
    intent: Echo an error code back
    question: How do I test my API credentials by echoing an error code?
  - id: echo-api-hello
    intent: Say hello with valid credentials
    question: How do I confirm my appId and appKey are valid?
  - id: echo-api-errors
    intent: Simulate API error messages
    question: How do I test how my app handles a 404 error?
  - id: echo-api-authenticate
    intent: Check that my app credentials work
    question: Is the app key and app ID I'm sending valid?
  - id: echo-api-validate
    intent: Validate input formats
    question: How do I check that a date string is in ISO 8601 format?
  - id: calculate
    intent: Run one on-demand cost calculation
    question: How do I calculate the cost of a tariff over a date range for a property?
  - id: mass-calculate
    intent: Run multiple on-demand scenarios
    question: How do I run several cost scenarios in one request?
  - id: smart-price-api
    intent: Get marginal prices for a location
    question: What are the marginal electricity prices for a zip code over a time window?
  phrasing_ops: 32
  slug: genability-rest-api
artifact_total: 11
collections:
- collection_type: open
  name: signal
  slug: open-genability-signal
common:
- group: agent
  href: https://artifacts.apis.io/genability/mcp/genability-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/genability-mcp.yml
- group: auth
  href: https://artifacts.apis.io/genability/security/genability-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genability-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/genability/agentic-access/genability-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/genability-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/genability/authentication/genability-authentication.yml
  title: ''
  type: Authentication
  url: authentication/genability-authentication.yml
- group: build
  href: https://artifacts.apis.io/genability/packages/genability-packages.yml
  title: ''
  type: Packages
  url: packages/genability-packages.yml
- group: build
  href: https://artifacts.apis.io/genability/packages/genability-packages.yml
  title: ''
  type: SDKs
  url: packages/genability-packages.yml
- group: agent
  href: https://artifacts.apis.io/genability/well-known/genability-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/genability-well-known.yml
- group: agent
  href: https://artifacts.apis.io/genability/llms/genability-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/genability-llms.txt
- group: other
  href: https://artifacts.apis.io/genability/overlays/genability-signal-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/genability-signal-overlay.yaml
- group: design
  href: https://artifacts.apis.io/genability/conformance/genability-conformance.yml
  title: ''
  type: Conformance
  url: conformance/genability-conformance.yml
- group: design
  href: https://artifacts.apis.io/genability/errors/genability-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/genability-problem-types.yml
- group: design
  href: https://artifacts.apis.io/genability/lifecycle/genability-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/genability-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.arcadia.com
- group: design
  href: https://artifacts.apis.io/genability/conventions/genability-conventions.yml
  title: ''
  type: Conventions
  url: conventions/genability-conventions.yml
- group: operate
  href: https://artifacts.apis.io/genability/changelog/genability-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/genability-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.arcadia.com/v2022-12-21-Signal/changelog
- group: start
  href: https://artifacts.apis.io/genability/sandbox/genability-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/genability-sandbox.yml
- group: design
  href: https://artifacts.apis.io/genability/data-model/genability-data-model.yml
  title: ''
  type: DataModel
  url: data-model/genability-data-model.yml
- group: auth
  href: https://artifacts.apis.io/genability/security/genability-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/genability-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.arcadia.com/security
- group: agent
  href: https://artifacts.apis.io/genability/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://genability.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.arcadia.com/v2022-12-21-Signal/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.arcadia.com/v2022-12-21-Signal/docs/welcome-to-signal
- group: docs
  title: ''
  type: APIReference
  url: https://docs.arcadia.com/v2022-12-21-Signal/reference/api-basics
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.arcadia.com/v2022-12-21-Signal/docs/quick-start
- group: auth
  title: ''
  type: Authentication
  url: https://docs.arcadia.com/v2022-12-21-Signal/reference/authentication
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.arcadia.com/v2022-12-21-Signal/docs/rate-limit-best-practices
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.arcadia.com/v2022-12-21-Signal/llms.txt
- group: start
  title: ''
  type: SignUp
  url: https://dash.genability.com/signup
- group: start
  title: ''
  type: Login
  url: https://dash.genability.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Genability
- group: build
  title: ''
  type: SDKs
  url: https://github.com/Genability/genability-js
- group: build
  title: ''
  type: SDKs
  url: https://github.com/Genability/genability-java
- group: build
  title: ''
  type: SDKs
  url: https://github.com/Genability/Genability-PHP-Library
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/genability
- group: operate
  title: ''
  type: Support
  url: https://www.arcadia.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.arcadia.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://platform-legal.arcadia.com/#platform-terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://platform-legal.arcadia.com/#arcadia-privacy-policy
created: '2026-07-27'
description: 'Genability is a United States energy-data platform, based in San Francisco and now part of Arcadia, that sells programmatic access to North American electricity tariff data and a bill-calculation engine. Its Signal API — served from api.genability.com and documented as "Arcadia Platform - Signal" — covers electricity utilities, tariffs, territories, seasons, time-of-use definitions, calendars, utility taxes and typical-usage baselines across the USA, Canada and Mexico, plus on-demand and mass cost calculations used for solar savings analysis, storage dispatch, EV charging economics, procurement and bill auditing. Genability sits in the private, commercial layer of the energy value chain: it is not a utility, not a retailer and not a designated data holder under any consumer-energy-data mandate, so no Green Button, ESPI, CDR or other energy data standard is referenced anywhere in its documentation. Its API posture is honestly "self-serve but entirely closed data": a developer
  can sign up at dash.genability.com in minutes, but every endpoint — including the ones pathed /rest/public/ — returns 401 without an appId/appKey, so none of this tariff or market reference data is openly published, and Genability exposes no individual customer''s usage or billing data at all (that consumer-data surface lives in Arcadia''s separate Plug/Arc API).'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-27'
name: Genability
nav: Providers
network: true
overview: 'Genability publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: GET API and Rest API. Tagged areas include Energy, United States, Utilities, Electricity, and Tariffs.


  The Genability catalog on APIs.io includes 1 Spectral governance ruleset.


  Genability''s developer surface includes authentication, changelog, sandbox, documentation, API reference, getting-started guide, signup flow, and 33 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Genability API Rules
  rule_count: 46
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 11
  slug: genability-rules
score:
  band: developing
  composite: 49.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 13.2
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.75
  coverage:
    artifact_dirs: 29
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 56.3
    developer_ergonomics: 80.8
    discoverability: 73.2
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 49.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/genability/genability-2026-08-07T165554.png
security:
- kind: authentication
  name: Genability Authentication
  slug: genability-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Genability Domain Security
  slug: genability-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Genability Vulnerability Disclosure
  slug: genability-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 3
skills:
- name: Find a customer's utility and tariff
  slug: genability-find-utility-and-tariff
  url: https://artifacts.apis.io/genability/skills/genability-find-utility-and-tariff.md
- name: Price a usage scenario against a tariff
  slug: genability-run-cost-calculation
  url: https://artifacts.apis.io/genability/skills/genability-run-cost-calculation.md
- name: Validate credentials and debug a Signal integration
  slug: genability-validate-and-debug
  url: https://artifacts.apis.io/genability/skills/genability-validate-and-debug.md
slug: genability
tags:
- Energy
- United States
- Utilities
- Electricity
- Tariffs
- Energy Rates
- Rate Calculation
- Energy Data Platform
- Solar
- Grid
website: https://genability.com/
---
