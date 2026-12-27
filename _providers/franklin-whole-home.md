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
  - sandbox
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
    pagination_ratio: na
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
  score: 31.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Franklin Whole Home Agentic Access
  operation_count: 38
  slug: franklin-whole-home-agentic-access
  summary_line: 38 operations · 14 acting
api_count: 1
apis:
- baseURL: https://test-api.franklinwh.com
  baseurl_source: declared
  description: Token issuance for the FranklinWH partner API.
  name: Franklin Whole Home Authentication API
  slug: franklin-whole-home-authentication-api
- baseURL: https://test-api.franklinwh.com
  baseurl_source: declared
  description: Power, energy, telemetry, inventory and historical load data.
  name: Franklin Whole Home Device Data API
  slug: franklin-whole-home-device-data-api
- baseURL: https://test-api.franklinwh.com
  baseurl_source: declared
  description: Device inventory, device information and device parameters.
  name: Franklin Whole Home Devices API
  slug: franklin-whole-home-devices-api
- baseURL: https://test-api.franklinwh.com
  baseurl_source: declared
  description: Grid-event scheduling and query.
  name: Franklin Whole Home Grid Events API
  slug: franklin-whole-home-grid-events-api
- baseURL: https://test-api.franklinwh.com
  baseurl_source: declared
  description: Device grouping and bulk settings applied by group.
  name: Franklin Whole Home Groups API
  slug: franklin-whole-home-groups-api
- baseURL: https://test-api.franklinwh.com
  baseurl_source: declared
  description: Audit log of setting changes.
  name: Franklin Whole Home Modification Records API
  slug: franklin-whole-home-modification-records-api
- baseURL: https://test-api.franklinwh.com
  baseurl_source: declared
  description: Site records — query, list, modify and delete.
  name: Franklin Whole Home Sites API
  slug: franklin-whole-home-sites-api
- baseURL: https://test-api.franklinwh.com
  baseurl_source: declared
  description: Sunrun-specific operations on the /api-sunrun namespace.
  name: Franklin Whole Home Sunrun API
  slug: franklin-whole-home-sunrun-api
- baseURL: https://test-api.franklinwh.com
  baseurl_source: declared
  description: Sunrun site asset inventory.
  name: Franklin Whole Home Sunrun Sites API
  slug: franklin-whole-home-sunrun-sites-api
- baseURL: https://test-api.franklinwh.com
  baseurl_source: declared
  description: Sunrun energy-management and aPower switch control.
  name: Franklin Whole Home Sunrun System Setup API
  slug: franklin-whole-home-sunrun-system-setup-api
- baseURL: https://test-api.franklinwh.com
  baseurl_source: declared
  description: Time-of-use profiles, aPower switch control and smart-circuit settings.
  name: Franklin Whole Home System Settings API
  slug: franklin-whole-home-system-settings-api
- baseURL: https://test-api.franklinwh.com
  baseurl_source: declared
  description: Historical device warnings and backup (outage) events.
  name: Franklin Whole Home Warnings and Events API
  slug: franklin-whole-home-warnings-and-events-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/franklin-whole-home/overlays/franklin-whole-home-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/franklin-whole-home-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.franklinwh.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.franklinwh.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.franklinwh.com/
- group: company
  title: ''
  type: Blog
  url: https://www.franklinwh.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.franklinwh.com/support/contact/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.franklinwh.com/support/articles/faq/
- group: docs
  title: ''
  type: Documentation
  url: https://www.franklinwh.com/support/documents/
- group: start
  title: ''
  type: SignUp
  url: https://www.franklinwh.com/apply?role=installer
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.franklinwh.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.franklinwh.com/policy/
- group: auth
  href: https://artifacts.apis.io/franklin-whole-home/authentication/franklin-whole-home-authentication.yml
  title: ''
  type: Authentication
  url: authentication/franklin-whole-home-authentication.yml
- group: design
  href: https://artifacts.apis.io/franklin-whole-home/conventions/franklin-whole-home-conventions.yml
  title: ''
  type: Conventions
  url: conventions/franklin-whole-home-conventions.yml
- group: design
  href: https://artifacts.apis.io/franklin-whole-home/errors/franklin-whole-home-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/franklin-whole-home-problem-types.yml
- group: design
  href: https://artifacts.apis.io/franklin-whole-home/lifecycle/franklin-whole-home-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/franklin-whole-home-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/franklin-whole-home/conformance/franklin-whole-home-conformance.yml
  title: ''
  type: Conformance
  url: conformance/franklin-whole-home-conformance.yml
- group: design
  href: https://artifacts.apis.io/franklin-whole-home/data-model/franklin-whole-home-data-model.yml
  title: ''
  type: DataModel
  url: data-model/franklin-whole-home-data-model.yml
- group: start
  href: https://artifacts.apis.io/franklin-whole-home/sandbox/franklin-whole-home-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/franklin-whole-home-sandbox.yml
- group: build
  href: https://artifacts.apis.io/franklin-whole-home/packages/franklin-whole-home-packages.yml
  title: ''
  type: Packages
  url: packages/franklin-whole-home-packages.yml
- group: agent
  href: https://artifacts.apis.io/franklin-whole-home/mcp/franklin-whole-home-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/franklin-whole-home-mcp.yml
- group: agent
  href: https://artifacts.apis.io/franklin-whole-home/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/franklin-whole-home/llms/franklin-whole-home-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/franklin-whole-home-llms.txt
- group: operate
  href: https://artifacts.apis.io/franklin-whole-home/rate-limits/franklin-whole-home-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/franklin-whole-home-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/franklin-whole-home/plans/franklin-whole-home-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/franklin-whole-home-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/franklin-whole-home/security/franklin-whole-home-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/franklin-whole-home-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/franklin-whole-home/agentic-access/franklin-whole-home-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/franklin-whole-home-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/franklin-whole-home/terms/franklin-whole-home-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/franklin-whole-home-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/franklin-whole-home/privacy/franklin-whole-home-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/franklin-whole-home-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/franklin-whole-home/eligibility/franklin-whole-home-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/franklin-whole-home-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/franklin-whole-home/ai-preferences/franklin-whole-home-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/franklin-whole-home-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/franklin-whole-home/data-license/franklin-whole-home-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/franklin-whole-home-data-license.yml
created: '2026-08-16'
description: 'Franklin Whole Home (FranklinWH Energy Storage Inc.) builds whole-home energy management and storage hardware for residential solar: the aPower lithium iron phosphate AC battery, the aGate energy management and controller unit, and the FranklinWH mobile app, together forming an ecosystem that coordinates solar, battery, grid, generator and EV power sources for backup, self-consumption, time-of-use arbitrage and off-grid operation. Founded in 2019 and headquartered in the San Francisco Bay Area, the company designs and manufactures nearly all of its own components and sells through a certified installer and distributor channel. FranklinWH publishes a partner API - a unified developer access platform for authorised third-party owners, financiers, installers and service providers to read device and site data, monitor system performance, receive operational alerts and perform approved remote device control.'
image: https://www.franklinwh.com/icoLogo1.png
layout: provider
modified: '2026-08-16'
name: Franklin Whole Home
nav: Providers
network: true
overview: 'Franklin Whole Home publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Authentication API, Device Data API, Devices API, and 9 more. Tagged areas include Company, Energy, Energy Storage, Home Energy Management, and Solar.


  The Franklin Whole Home catalog on APIs.io includes 1 Spectral governance ruleset.


  Franklin Whole Home''s developer surface includes API reference, engineering blog, support, documentation, signup flow, authentication, sandbox, and 24 more developer resources.'
plans:
- name: Franklin Whole Home Plans Pricing
  plan_count: 0
  slug: franklin-whole-home-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Franklin Whole Home Rate Limits
  slug: franklin-whole-home-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Franklin Whole Home API Rules
  rule_count: 68
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 1
  slug: franklin-whole-home-rules
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.39
      facet: regulatory
      mean: 13.2
      score: 15.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.42
  coverage:
    artifact_dirs: 30
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 16.4
    developer_ergonomics: 36.6
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 28.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 12
      marker_coverage: 100.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 15.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/franklin-whole-home/franklin-whole-home-2026-08-17T080936.png
security:
- kind: authentication
  name: Franklin Whole Home Authentication
  slug: franklin-whole-home-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Franklin Whole Home Domain Security
  slug: franklin-whole-home-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Change FranklinWH battery and circuit settings safely
  slug: franklin-whole-home-battery-control
  url: https://artifacts.apis.io/franklin-whole-home/skills/franklin-whole-home-battery-control.md
- name: Pull FranklinWH energy and backup telemetry
  slug: franklin-whole-home-energy-telemetry
  url: https://artifacts.apis.io/franklin-whole-home/skills/franklin-whole-home-energy-telemetry.md
- name: Inventory a FranklinWH fleet
  slug: franklin-whole-home-fleet-inventory
  url: https://artifacts.apis.io/franklin-whole-home/skills/franklin-whole-home-fleet-inventory.md
slug: franklin-whole-home
tags:
- Company
- Energy
- Energy Storage
- Home Energy Management
- Solar
- Batteries
- IoT
- Smart Home
- Electric Vehicles
- Cleantech
- Device Telemetry
website: https://www.franklinwh.com/
---
