---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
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
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Zaptec Agentic Access
  operation_count: 19
  slug: zaptec-agentic-access
  summary_line: 19 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.zaptec.com
  baseurl_source: declared
  description: The ChargeHistory API from Zaptec — 2 operation(s) for chargehistory.
  name: Zaptec Charge History API
  phrasing_intents:
  - id: api_chargehistory_get
    intent: List completed charge sessions (deprecated)
    question: How do I list charge sessions from the older charge history endpoint?
  - id: api_chargehistory_installationreport_get
    intent: Get a usage report via GET (deprecated)
    question: Can I still fetch a usage report with a GET request to the old endpoint?
  - id: api_chargehistory_installationreport_post
    intent: Get a usage report
    question: How do I generate a usage report for chargers and users?
  phrasing_ops: 3
  slug: zaptec-chargehistory-api
- baseURL: https://api.zaptec.com
  baseurl_source: declared
  description: The Charger API from Zaptec — 5 operation(s) for charger.
  name: Zaptec Charger API
  phrasing_intents:
  - id: api_chargers_get
    intent: List chargers
    question: Which EV chargers do I have access to?
  - id: api_chargers_{id}_get
    intent: Get a charger's details
    question: What are the details of one EV charger?
  - id: api_chargers_{id}_update_post
    intent: Update a charger's settings
    question: How do I change a charger's max charge current?
  - id: api_chargers_{id}_state_get
    intent: Get a charger's state
    question: What is a charger's current state?
  - id: api_chargers_{id}_sendcommand_{commandid}_post
    intent: Send a command to a charger
    question: How do I restart a charger?
  phrasing_ops: 5
  slug: zaptec-charger-api
- baseURL: https://api.zaptec.com
  baseurl_source: declared
  description: The ChargerFirmware API from Zaptec — 1 operation(s) for chargerfirmware.
  name: Zaptec Charger Firmware API
  phrasing_intents:
  - id: api_chargerfirmware_installation_{installationid}_get
    intent: Get charger firmware details for an installation
    question: Which firmware version is running on all chargers in an installation?
  phrasing_ops: 1
  slug: zaptec-chargerfirmware-api
- baseURL: https://api.zaptec.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Constants API from Zaptec — 1 operation(s) for constants.
  name: Zaptec Constants API
  phrasing_intents:
  - id: api_constants_get
    intent: Get Zaptec system constants
    question: What enumerations and settings does Zaptec use system-wide?
  phrasing_ops: 1
  slug: zaptec-constants-api
- baseURL: https://api.zaptec.com
  baseurl_source: declared
  description: The Installation API from Zaptec — 5 operation(s) for installation.
  name: Zaptec Installation API
  phrasing_intents:
  - id: api_installation_get
    intent: List installations
    question: Which charging installations can I see?
  - id: api_installation_{id}_get
    intent: Get an installation's details
    question: What are the details of one installation?
  - id: api_installation_{id}_messagingconnectiondetails_get
    intent: Get AMQP connection details (deprecated)
    question: How do I subscribe to live charger events for an installation?
  - id: api_installation_{id}_update_post
    intent: Change an installation's available current
    question: How do I change the available current on an installation?
  - id: api_installation_{id}_hierarchy_get
    intent: Get an installation's circuit and charger hierarchy
    question: What circuits and chargers make up an installation?
  phrasing_ops: 5
  slug: zaptec-installation-api
- baseURL: https://api.zaptec.com
  baseurl_source: declared
  description: The Session API from Zaptec — 3 operation(s) for session.
  name: Zaptec Session API
  phrasing_intents:
  - id: api_sessions_archived_get
    intent: List completed charging sessions
    question: Which charging sessions did my chargers complete last month?
  - id: api_session_{id}_get
    intent: Get a charging session's details
    question: What happened during one specific charging session?
  - id: api_session_{id}_priority_post
    intent: Set priority on a charging session
    question: How do I make a charging session get power before others?
  phrasing_ops: 3
  slug: zaptec-session-api
- baseURL: https://api.zaptec.com
  baseurl_source: declared
  description: The User Group API from Zaptec — 1 operation(s) for user group.
  name: Zaptec User Group API
  phrasing_intents:
  - id: api_usergroups_{id}_messagingconnectiondetails_get
    intent: Get AMQP connection details for a user group
    question: How do I subscribe to live charger events for installations in a user group?
  phrasing_ops: 1
  slug: zaptec-user-group-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/zaptec/capabilities/zaptec-capability-edges.yml
  title: Zaptec Business Capability Map
  type: CapabilityMap
  url: capabilities/zaptec-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/zaptec/agentic-access/zaptec-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zaptec-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/zaptec/rate-limits/zaptec-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zaptec-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/zaptec/rules/zaptec-rules.yml
  title: ''
  type: Spectral
  url: rules/zaptec-rules.yml
- group: design
  href: https://artifacts.apis.io/zaptec/json-ld/zaptec-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zaptec-context.jsonld
- group: design
  href: https://artifacts.apis.io/zaptec/vocabulary/zaptec-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zaptec-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/zaptec/data-model/zaptec-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zaptec-data-model.yml
- group: auth
  href: https://artifacts.apis.io/zaptec/authentication/zaptec-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zaptec-authentication.yml
- group: operate
  href: https://artifacts.apis.io/zaptec/lifecycle/zaptec-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/zaptec-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zaptec/lifecycle/zaptec-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zaptec-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zaptec/errors/zaptec-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zaptec-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zaptec/conformance/zaptec-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zaptec-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zaptec/llms/zaptec-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zaptec-llms.txt
- group: agent
  href: https://artifacts.apis.io/zaptec/mcp/zaptec-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zaptec-mcp.yml
- group: agent
  href: https://artifacts.apis.io/zaptec/well-known/zaptec-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zaptec-well-known.yml
- group: other
  href: https://artifacts.apis.io/zaptec/hosts/zaptec-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zaptec-hosts.yml
- group: other
  href: https://artifacts.apis.io/zaptec/vendors/zaptec-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zaptec-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.zaptec.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.zaptec.com/docs/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zaptec.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.zaptec.com/reference/api_chargehistory_get
- group: auth
  href: https://artifacts.apis.io/zaptec/security/zaptec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zaptec-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zaptec.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.zaptec.com/info-hub
- group: operate
  title: ''
  type: Support
  url: https://www.zaptec.com/help
- group: company
  title: ''
  type: Blog
  url: https://www.zaptec.com/press-room
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zaptec.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zaptec.com/policies/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/zaptec/terms/zaptec-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zaptec-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zaptec/privacy/zaptec-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zaptec-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zaptec/eligibility/zaptec-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zaptec-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/zaptec/ai-preferences/zaptec-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/zaptec-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/zaptec/data-license/zaptec-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zaptec-data-license.yml
created: '2026-10-28'
description: Zaptec provides smart electric vehicle (EV) charging solutions for homes, businesses, and public spaces. Their platform offers scalable hardware and cloud‑based management, enabling partners and installers to deliver reliable, efficient charging experiences. Zaptec’s products include the Zaptec Go home charger, Zaptec Go 2, and the enterprise‑grade Zaptec Pro, all featuring patented technology for power efficiency and user‑friendly operation. The company also offers an information hub, partner programs, and sustainability initiatives, positioning itself as a leader in the transition to clean mobility.
image: https://zaptec.objects.frb.io/assets/New-brand-imagery-2025/New-imagery-Zaptec-Go-2/_1200x630_crop_center-center_82_none/Zaptec_Go2_Home_Charging_2367.jpg?mtime=1760424885
jsonld:
- class_count: 77
  name: Zaptec Context
  property_count: 293
  slug: zaptec-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.zaptec.com.
  name: Zaptec MCP Server
  slug: zaptec-mcp-yml
modified: '2026-10-28'
name: Zaptec
nav: Providers
network: true
overview: 'Zaptec publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Charge History API, Charger API, Charger Firmware API, and 4 more. Tagged areas include Company, EV Charging, Smart Charging, Energy, and Sustainability.


  The Zaptec catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zaptec''s developer surface includes authentication, changelog, getting-started guide, documentation, API reference, support, engineering blog, and 26 more developer resources.'
random_paper: 7
rate_limits:
- limit_count: 2
  name: Zaptec Rate Limits
  slug: zaptec-rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Zaptec API Rules
  rule_count: 15
  severity_counts:
    error: 10
    hint: 0
    info: 2
    warn: 3
  slug: zaptec-rules
scopes:
- name: Zaptec Scopes
  scope_count: 0
  slug: zaptec-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 40.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 13.2
      score: 21.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.42
  coverage:
    artifact_dirs: 29
    catalog_earned: 56.8
    catalog_earned_first_party: 8.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 55.6
    developer_ergonomics: 33.7
    discoverability: 66.7
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zaptec/zaptec-2026-11-03T150420.png
security:
- kind: authentication
  name: Zaptec Authentication
  slug: zaptec-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Zaptec Domain Security
  slug: zaptec-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: zaptec
tags:
- Company
- EV Charging
- Smart Charging
- Energy
- Sustainability
- Platform
website: https://zaptec.com/
---
