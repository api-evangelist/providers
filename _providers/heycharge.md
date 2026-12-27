---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  - sandbox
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
    openapi_examples: partial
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
  score: 23.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 1
  name: HeyCharge Agentic Access
  operation_count: 23
  slug: heycharge-agentic-access
  summary_line: 23 operations · 10 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.heycharge.com/v1/b2b
  baseurl_source: declared
  description: API user authentication
  name: HeyCharge Auth API
  slug: heycharge-auth-api
- baseURL: https://api.heycharge.com/v1/b2b
  baseurl_source: declared
  description: Charger information and access control
  name: HeyCharge Chargers API
  slug: heycharge-chargers-api
- baseURL: https://api.heycharge.com/v1/b2b
  baseurl_source: declared
  description: Sub-properties within a site
  name: HeyCharge Properties API
  slug: heycharge-properties-api
- baseURL: https://api.heycharge.com/v1/b2b
  baseurl_source: declared
  description: Session information
  name: HeyCharge Sessions API
  slug: heycharge-sessions-api
- baseURL: https://api.heycharge.com/v1/b2b
  baseurl_source: declared
  description: Sites (physical locations)
  name: HeyCharge Sites API
  slug: heycharge-sites-api
- baseURL: https://api.heycharge.com/v1/b2b
  baseurl_source: declared
  description: User information
  name: HeyCharge Users API
  slug: heycharge-users-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/heycharge/agentic-access/heycharge-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/heycharge-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/heycharge/rules/heycharge-rules.yml
  title: ''
  type: Spectral
  url: rules/heycharge-rules.yml
- group: design
  href: https://artifacts.apis.io/heycharge/json-ld/heycharge-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/heycharge-context.jsonld
- group: design
  href: https://artifacts.apis.io/heycharge/vocabulary/heycharge-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/heycharge-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/heycharge/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/heycharge/data-model/heycharge-data-model.yml
  title: ''
  type: DataModel
  url: data-model/heycharge-data-model.yml
- group: design
  href: https://artifacts.apis.io/heycharge/conventions/heycharge-conventions.yml
  title: ''
  type: Conventions
  url: conventions/heycharge-conventions.yml
- group: start
  href: https://artifacts.apis.io/heycharge/sandbox/heycharge-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/heycharge-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/heycharge/lifecycle/heycharge-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/heycharge-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/heycharge/lifecycle/heycharge-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/heycharge-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/heycharge/errors/heycharge-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/heycharge-problem-types.yml
- group: design
  href: https://artifacts.apis.io/heycharge/conformance/heycharge-conformance.yml
  title: ''
  type: Conformance
  url: conformance/heycharge-conformance.yml
- group: other
  href: https://artifacts.apis.io/heycharge/overlays/heycharge-b2b-agent-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/heycharge-b2b-agent-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/heycharge/llms/heycharge-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heycharge-llms.txt
- group: auth
  href: https://artifacts.apis.io/heycharge/well-known/heycharge-portal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/heycharge-portal-security.txt
- group: auth
  href: https://artifacts.apis.io/heycharge/well-known/heycharge-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/heycharge-help-security.txt
- group: agent
  href: https://artifacts.apis.io/heycharge/well-known/heycharge-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/heycharge-well-known.yml
- group: other
  href: https://artifacts.apis.io/heycharge/hosts/heycharge-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heycharge-hosts.yml
- group: build
  href: https://artifacts.apis.io/heycharge/integrations/heycharge-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/heycharge-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/heycharge/vendors/heycharge-vendors.yml
  title: ''
  type: Vendors
  url: vendors/heycharge-vendors.yml
- group: build
  href: https://artifacts.apis.io/heycharge/packages/heycharge-packages.yml
  title: ''
  type: Packages
  url: packages/heycharge-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.heycharge.com/en/collections/19674167-1-getting-started
- group: auth
  href: https://artifacts.apis.io/heycharge/authentication/heycharge-authentication.yml
  title: ''
  type: Authentication
  url: authentication/heycharge-authentication.yml
- group: auth
  href: https://artifacts.apis.io/heycharge/security/heycharge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heycharge-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.heycharge.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.heycharge.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.heycharge.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.heycharge.com/b2b
- group: build
  title: ''
  type: SDKs
  url: https://www.heycharge.com/products/sdk/
- group: start
  title: ''
  type: Login
  url: https://admin.heycharge.com/
- group: operate
  title: ''
  type: Support
  url: https://help.heycharge.com/de-form/
- group: operate
  title: ''
  type: Contact
  url: https://www.heycharge.com/contact/
- group: company
  title: ''
  type: Newsroom
  url: https://www.heycharge.com/news/
- group: company
  title: ''
  type: Careers
  url: https://www.heycharge.com/careers/
- group: company
  title: ''
  type: About
  url: https://www.heycharge.com/company
- group: other
  title: ''
  type: Imprint
  url: https://www.heycharge.com/imprint
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.heycharge.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.heycharge.com/privacy/
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/heycharge
created: '2026-12-16'
description: HeyCharge (HeyCharge GmbH, Munich, Germany; founded 2020, backed by Y Combinator) builds offline-capable EV charging infrastructure that works over Bluetooth and cryptography instead of SIM cards, WiFi or network wiring, aimed at underground parking, apartment buildings, fleets, hotels and retrofits of existing OCPP chargers. Its portfolio spans wallboxes, CONNECT retrofit and gateway hardware, a SecureCharge module, a charge point management system (CPMS), a driver app, and a white-label SDK/API with developer documentation and a B2B API reference.
image: https://www.heycharge.com/images/og-default.jpg
json_schemas:
- name: AssignChargersToSite
  property_count: 2
  slug: heycharge-assign-chargers-to-site
- name: Charger
  property_count: 7
  slug: heycharge-charger
- name: InviteManager
  property_count: 2
  slug: heycharge-invite-manager
- name: Session
  property_count: 6
  slug: heycharge-session
- name: UserGroup
  property_count: 7
  slug: heycharge-user-group
- name: User
  property_count: 5
  slug: heycharge-user
jsonld:
- class_count: 20
  name: Heycharge Context
  property_count: 42
  slug: heycharge-context
layout: provider
modified: '2026-12-16'
name: HeyCharge
nav: Providers
network: true
overview: 'HeyCharge publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Auth API, Chargers API, Properties API, and 3 more. Tagged areas include Company, EV Charging, Electric Vehicles, Charge Point Management, and Bluetooth.


  The HeyCharge catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HeyCharge''s developer surface includes sandbox, getting-started guide, authentication, documentation, API reference, support, and 33 more developer resources.'
plans:
- name: HeyCharge Plans Pricing
  plan_count: 0
  slug: heycharge-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: HeyCharge Rate Limits
  slug: heycharge-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: HeyCharge API Rules
  rule_count: 61
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 4
  slug: heycharge-rules
score:
  band: developing
  composite: 53.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 13.2
      score: 23.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.81
  coverage:
    artifact_dirs: 28
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 8.8
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 74.6
    developer_ergonomics: 69.2
    discoverability: 85.7
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: HeyCharge Authentication
  slug: heycharge-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: HeyCharge Domain Security
  slug: heycharge-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: grant-charger-access
  slug: heycharge-grant-charger-access
  url: https://artifacts.apis.io/heycharge/skills/heycharge-grant-charger-access.md
- name: onboard-a-site
  slug: heycharge-onboard-a-site
  url: https://artifacts.apis.io/heycharge/skills/heycharge-onboard-a-site.md
- name: report-charging-sessions
  slug: heycharge-report-charging-sessions
  url: https://artifacts.apis.io/heycharge/skills/heycharge-report-charging-sessions.md
slug: heycharge
tags:
- Company
- EV Charging
- Electric Vehicles
- Charge Point Management
- Bluetooth
- OCPP
- Energy
- SDK
website: https://www.heycharge.com/
---
