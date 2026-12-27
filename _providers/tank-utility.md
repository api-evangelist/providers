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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://data.tankutility.com/api
  baseurl_source: declared
  description: Exchange account credentials for a short-lived API token.
  name: Tank Utility Authentication API
  slug: tank-utility-authentication-api
- baseURL: https://data.tankutility.com/api
  baseurl_source: declared
  description: List and read propane tank monitor devices.
  name: Tank Utility Devices API
  slug: tank-utility-devices-api
arazzos:
- description: Authenticate to the Tank Utility API, list the propane monitors on the account, and read the latest reading (fuel level %, temperature) for the first device.
  name: Tank Utility — read propane tank level
  slug: tank-utility-read-tank-level
artifact_total: 9
collections:
- collection_type: open
  name: Tank Utility Propane Monitor Authentication API
  slug: open-tank-utility-authentication-api
- collection_type: open
  name: Tank Utility Propane Monitor Authentication Devices API
  slug: open-tank-utility-devices-api
common:
- group: agent
  href: https://artifacts.apis.io/tank-utility/mcp/tank-utility-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/tank-utility-mcp.yml
- group: auth
  href: https://artifacts.apis.io/tank-utility/security/tank-utility-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tank-utility-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tank-utility/authentication/tank-utility-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tank-utility-authentication.yml
- group: design
  href: https://artifacts.apis.io/tank-utility/conventions/tank-utility-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tank-utility-conventions.yml
- group: design
  href: https://artifacts.apis.io/tank-utility/errors/tank-utility-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/tank-utility-error-codes.yml
- group: design
  href: https://artifacts.apis.io/tank-utility/lifecycle/tank-utility-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tank-utility-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tank-utility/data-model/tank-utility-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tank-utility-data-model.yml
- group: design
  href: https://artifacts.apis.io/tank-utility/conformance/tank-utility-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tank-utility-conformance.yml
- group: build
  href: https://artifacts.apis.io/tank-utility/packages/tank-utility-packages.yml
  title: ''
  type: Packages
  url: packages/tank-utility-packages.yml
- group: build
  href: https://artifacts.apis.io/tank-utility/cli/tank-utility-cli.yml
  title: ''
  type: CLI
  url: cli/tank-utility-cli.yml
- group: other
  href: https://artifacts.apis.io/tank-utility/overlays/tank-utility-devices-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tank-utility-devices-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/tank-utility/llms/tank-utility-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tank-utility-llms.txt
- group: agent
  href: https://artifacts.apis.io/tank-utility/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tank-utility/arazzo/tank-utility-read-tank-level.yml
  title: Read propane tank level
  type: Arazzo
  url: arazzo/tank-utility-read-tank-level.yml
- group: operate
  title: ''
  type: Support
  url: https://support.tankutility.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://tankutility.com/blog/
- group: start
  title: ''
  type: Login
  url: https://portal.tankutility.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tankutility.com/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.anova.com/privacy-policy/
- group: company
  title: ''
  type: Website
  url: https://tankutility.com
- group: commercial
  href: https://artifacts.apis.io/tank-utility/terms/tank-utility-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tank-utility-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tank-utility/eligibility/tank-utility-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tank-utility-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tank-utility/ai-preferences/tank-utility-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tank-utility-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tank-utility/data-license/tank-utility-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tank-utility-data-license.yml
created: '2026-07-17'
description: Tank Utility makes LTE-connected propane tank monitors, mobile apps, and a read-only API that surface their data. Its sensors report tank fuel level, temperature, and battery state so homeowners get low-fuel alerts and fuel marketers can route deliveries by real consumption instead of guesswork — Tank Utility says this drops the same gallons in up to 40% fewer deliveries. The Tank Utility API lets an account exchange credentials (HTTP Basic) for a short-lived token, list the monitors on the account, and read each device's latest reading. Tank Utility is owned by Anova.
image: https://tankutility.com/wp-content/uploads/2025/06/logo_merge.png
layout: provider
modified: '2026-07-21'
name: Tank Utility
nav: Providers
network: true
overview: 'Tank Utility publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Authentication API and Devices API. Tagged areas include Propane, Tank Monitoring, IoT, Fuel Delivery, and Telemetry.


  The Tank Utility catalog on APIs.io includes 1 Spectral governance ruleset.


  Tank Utility''s developer surface includes authentication, CLI, support, engineering blog, and 20 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Tank Utility API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: tank-utility-rules
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.39
      facet: regulatory
      mean: 13.2
      score: 15.8
      weight: 0.15
    base: 26.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.66
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 15.5
    developer_ergonomics: 29.7
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 26.7
  provenance:
    conformance: derived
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
    score: 15.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/tank-utility/tank-utility-2026-09-02T162519.png
security:
- kind: authentication
  name: Tank Utility Authentication
  slug: tank-utility-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Tank Utility Domain Security
  slug: tank-utility-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: Read propane tank level
  slug: tank-utility-read-tank-level
  url: https://artifacts.apis.io/tank-utility/skills/tank-utility-read-tank-level.md
slug: tank-utility
tags:
- Propane
- Tank Monitoring
- IoT
- Fuel Delivery
- Telemetry
- Energy
- Sensors
- Company
website: https://tankutility.com
---
