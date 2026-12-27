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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
  score: 30.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Wattwatchers Agentic Access
  operation_count: 14
  slug: wattwatchers-agentic-access
  summary_line: 14 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api-v3.wattwatchers.com.au
  baseurl_source: declared
  description: Operations related to devices
  name: Wattwatchers Devices API
  slug: wattwatchers-devices-api
- baseURL: https://api-v3.wattwatchers.com.au
  baseurl_source: declared
  description: Operations related to Long Energy (LE)
  name: Wattwatchers Long Energy API
  slug: wattwatchers-long-energy-api
- baseURL: https://api-v3.wattwatchers.com.au
  baseurl_source: declared
  description: Operations related to Modbus
  name: Wattwatchers Modbus API
  slug: wattwatchers-modbus-api
- baseURL: https://api-v3.wattwatchers.com.au
  baseurl_source: declared
  description: Operations related to Short Energy (SE)
  name: Wattwatchers Short Energy API
  slug: wattwatchers-short-energy-api
artifact_total: 14
collections:
- collection_type: open
  name: Wattwatchers API
  slug: open-wattwatchers-rest-api-v3
common:
- group: agent
  href: https://artifacts.apis.io/wattwatchers/agentic-access/wattwatchers-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wattwatchers-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wattwatchers/security/wattwatchers-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wattwatchers-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wattwatchers/authentication/wattwatchers-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wattwatchers-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://wattwatchers.com.au/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.wattwatchers.com.au/
- group: docs
  title: ''
  type: InteractiveDocumentation
  url: https://docs.wattwatchers.com.au/api/v3/openapi/index.html
- group: auth
  title: ''
  type: Authentication
  url: https://docs.wattwatchers.com.au/api/v3/auth.html
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.wattwatchers.com.au/api/v3/rate-limits.html
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.wattwatchers.com.au/api/v3/release-notes.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wattwatchers
- group: build
  title: ''
  type: SampleCode
  url: https://github.com/wattwatchers/rest-api-notebooks
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wattwatchers-digital-energy
- group: operate
  title: ''
  type: Support
  url: https://service.wattwatchers.com.au/
- group: other
  title: ''
  type: Applications
  url: https://docs.wattwatchers.com.au/apps.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.wattwatchers.com.au/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.wattwatchers.com.au/api/v3/endpoints.html
- group: start
  title: ''
  type: GettingStarted
  url: https://service.wattwatchers.com.au/getting-started-with-wattwatchers
- group: operate
  title: ''
  type: Roadmap
  url: https://docs.wattwatchers.com.au/api/roadmap.html
- group: build
  href: https://artifacts.apis.io/wattwatchers/packages/wattwatchers-packages.yml
  title: ''
  type: Packages
  url: packages/wattwatchers-packages.yml
- group: design
  href: https://artifacts.apis.io/wattwatchers/errors/wattwatchers-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/wattwatchers-error-codes.yml
- group: design
  href: https://artifacts.apis.io/wattwatchers/conventions/wattwatchers-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wattwatchers-conventions.yml
- group: operate
  href: https://artifacts.apis.io/wattwatchers/rate-limits/wattwatchers-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wattwatchers-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/wattwatchers/lifecycle/wattwatchers-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wattwatchers-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/wattwatchers/changelog/wattwatchers-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/wattwatchers-changelog.yml
- group: design
  href: https://artifacts.apis.io/wattwatchers/conformance/wattwatchers-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wattwatchers-conformance.yml
- group: design
  href: https://artifacts.apis.io/wattwatchers/data-model/wattwatchers-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wattwatchers-data-model.yml
- group: agent
  href: https://artifacts.apis.io/wattwatchers/mcp/wattwatchers-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/wattwatchers-mcp.yml
- group: agent
  href: https://artifacts.apis.io/wattwatchers/llms/wattwatchers-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wattwatchers-llms.txt
- group: agent
  href: https://artifacts.apis.io/wattwatchers/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/wattwatchers/examples/wattwatchers-rest-api-v3-examples.json
  title: ''
  type: Examples
  url: examples/wattwatchers-rest-api-v3-examples.json
- group: other
  href: https://artifacts.apis.io/wattwatchers/overlays/wattwatchers-rest-api-v3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wattwatchers-rest-api-v3-overlay.yaml
created: '2026-07-27'
description: 'Wattwatchers is an Australian digital energy company (founded 2007, headquartered in Sydney, NSW) that designs and manufactures the Auditor family of DIN-rail electricity monitoring and switching devices, and operates the cloud platform behind them. It sits behind the meter rather than at it — Auditors clamp onto individual circuits and report real-time, circuit-level energy data over 4G or WiFi to Wattwatchers'' hosted platform, which resells that data to solar installers, energy retailers, energy services companies, EV and DER programs, schools and research trials. Its API posture is genuinely open at the documentation layer and closed at the data layer — the full REST API v3 (Mercury) reference, a live Swagger UI and a downloadable OpenAPI 3.0 contract are all served anonymously from docs.wattwatchers.com.au, but no key is self-serve: Wattwatchers issues bearer tokens by hand and scopes each one to the specific devices you own or manage, so the API returns your fleet''s
  data and nothing else. Consumer usage data is therefore available through a documented API, while no open grid or market data is published at all. Wattwatchers is not a designated Consumer Data Right energy data holder and does not appear as an accredited data recipient — the CDR energy mandate applies to retailers and AEMO, not to behind-the-meter hardware vendors, so this platform carries no CDR obligation and implements no CDR or Green Button data standard. Wattwatchers entered voluntary administration in October 2025 and was acquired by EPX Limited (ASX:EPX, formerly EP&T Global); the Wattwatchers knowledge base now redirects to support.epx.tech, while the developer documentation, the API host and the OpenAPI contract all remain live and unchanged.'
examples:
- key_count: 7
  name: Wattwatchers Rest Api V3 Examples
  slug: wattwatchers-rest-api-v3-examples
image: https://docs.wattwatchers.com.au/assets/images/favicon.png
layout: provider
modified: '2026-07-27'
name: Wattwatchers
nav: Providers
network: true
overview: 'Wattwatchers publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Devices API, Long Energy API, Modbus API, and 1 more. Tagged areas include Energy, Australia, Utilities, Electricity, and Smart Metering.


  The Wattwatchers catalog on APIs.io includes 1 Spectral governance ruleset.


  Wattwatchers'' developer surface includes authentication, documentation, changelog, support, API reference, getting-started guide, code examples, and 24 more developer resources.'
random_paper: 33
rate_limits:
- limit_count: 2
  name: Wattwatchers Rate Limits
  slug: wattwatchers-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Wattwatchers API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: wattwatchers-rules
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.55
      facet: regulatory
      mean: 13.2
      score: 9.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.15
  coverage:
    artifact_dirs: 28
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 56.0
    developer_ergonomics: 55.2
    discoverability: 66.1
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 38.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wattwatchers/wattwatchers-2026-09-02T170454.png
security:
- kind: authentication
  name: Wattwatchers Authentication
  slug: wattwatchers-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Wattwatchers Domain Security
  slug: wattwatchers-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: Pull interval energy data for a device
  slug: wattwatchers-pull-interval-energy
  url: https://artifacts.apis.io/wattwatchers/skills/wattwatchers-pull-interval-energy.md
- name: Switch a circuit on or off
  slug: wattwatchers-switch-a-circuit
  url: https://artifacts.apis.io/wattwatchers/skills/wattwatchers-switch-a-circuit.md
- name: Continuously sync a fleet's energy data
  slug: wattwatchers-sync-fleet-data
  url: https://artifacts.apis.io/wattwatchers/skills/wattwatchers-sync-fleet-data.md
slug: wattwatchers
tags:
- Energy
- Australia
- Utilities
- Electricity
- Smart Metering
- Energy Data
- IoT
- Solar
- DER
- Demand Response
website: https://wattwatchers.com.au/
---
