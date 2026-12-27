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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: myenergi Agentic Access
  operation_count: 17
  slug: myenergi-agentic-access
  summary_line: 17 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.myenergi.com
  baseurl_source: declared
  description: The Command API from myenergi — 3 operation(s) for command.
  name: myenergi Command API
  slug: myenergi-command-api
- baseURL: https://api.myenergi.com
  baseurl_source: declared
  description: The Device API from myenergi — 4 operation(s) for device.
  name: myenergi Device API
  slug: myenergi-device-api
- baseURL: https://api.myenergi.com
  baseurl_source: declared
  description: The Device settings API from myenergi — 1 operation(s) for device settings.
  name: myenergi Device settings API
  slug: myenergi-device-settings-api
- baseURL: https://api.myenergi.com
  baseurl_source: declared
  description: The Devices API from myenergi — 4 operation(s) for devices.
  name: myenergi Devices API
  slug: myenergi-devices-api
- baseURL: https://api.myenergi.com
  baseurl_source: declared
  description: The GridPay API from myenergi — 4 operation(s) for gridpay.
  name: myenergi Grid Pay API
  slug: myenergi-gridpay-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/myenergi/capabilities/myenergi-capability-edges.yml
  title: myenergi Business Capability Map
  type: CapabilityMap
  url: capabilities/myenergi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/myenergi/agentic-access/myenergi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/myenergi-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/myenergi/rules/myenergi-rules.yml
  title: ''
  type: Spectral
  url: rules/myenergi-rules.yml
- group: design
  href: https://artifacts.apis.io/myenergi/vocabulary/myenergi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/myenergi-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/myenergi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/myenergi/errors/myenergi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/myenergi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/myenergi/conformance/myenergi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/myenergi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/myenergi/llms/myenergi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/myenergi-llms.txt
- group: agent
  href: https://artifacts.apis.io/myenergi/well-known/myenergi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/myenergi-well-known.yml
- group: other
  href: https://artifacts.apis.io/myenergi/hosts/myenergi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/myenergi-hosts.yml
- group: other
  href: https://artifacts.apis.io/myenergi/vendors/myenergi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/myenergi-vendors.yml
- group: build
  href: https://artifacts.apis.io/myenergi/packages/myenergi-packages.yml
  title: ''
  type: SDKs
  url: packages/myenergi-packages.yml
- group: build
  href: https://artifacts.apis.io/myenergi/packages/myenergi-packages.yml
  title: ''
  type: Packages
  url: packages/myenergi-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.myenergi.com/terms-and-conditions/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.myenergi.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.myenergi.com/terms-and-conditions/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://www.myenergi.com/login/
- group: start
  title: ''
  type: GettingStarted
  url: https://support.myenergi.com/hc/en-gb/articles/5209609055377-Connect-your-myenergi-product-to-Wi-Fi-WiFi-setup-and-offline-fixes
- group: auth
  href: https://artifacts.apis.io/myenergi/authentication/myenergi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/myenergi-authentication.yml
- group: auth
  href: https://artifacts.apis.io/myenergi/security/myenergi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myenergi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.myenergi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.myenergi.com/hc/en-gb
- group: operate
  title: ''
  type: Support
  url: https://support.myenergi.com/hc/en-gb
- group: company
  title: ''
  type: Blog
  url: https://www.myenergi.com/news/
created: '2026-11-16'
description: myenergi designs and manufactures renewable energy products that enable households and businesses to generate, store, and use clean electricity. Their portfolio includes the Zappi EV charger, the Eddi solar diverter, and the Libbi battery storage system, all aimed at making eco‑energy simple and accessible. The company operates globally, offering products tailored to various markets and providing support through a dedicated installer network and online resources.
layout: provider
modified: '2026-11-16'
name: myenergi
nav: Providers
network: true
overview: 'myenergi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Command API, Device API, Device settings API, and 2 more. Tagged areas include Company, Renewable Energy, EV Charging, Solar, and Battery Storage.


  The myenergi catalog on APIs.io includes 1 Spectral governance ruleset.


  myenergi''s developer surface includes getting-started guide, authentication, documentation, support, engineering blog, and 19 more developer resources.'
random_paper: 24
rate_limits:
- limit_count: 0
  name: myenergi Rate Limits
  slug: myenergi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: myenergi API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: myenergi-rules
score:
  band: developing
  composite: 39.6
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
    base: 39.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.58
  coverage:
    artifact_dirs: 22
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 48.1
    developer_ergonomics: 48.3
    discoverability: 80.4
    operational_transparency: 14.3
  previous_composite: 39.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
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
security:
- kind: authentication
  name: myenergi Authentication
  slug: myenergi-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: myenergi Domain Security
  slug: myenergi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: myenergi-command-zappi-workflow
  slug: myenergi-command-zappi-workflow
  url: https://artifacts.apis.io/myenergi/skills/myenergi-command-zappi-workflow.md
- name: myenergi-configure-auto-schedule
  slug: myenergi-configure-auto-schedule
  url: https://artifacts.apis.io/myenergi/skills/myenergi-configure-auto-schedule.md
- name: myenergi-device-settings-update
  slug: myenergi-device-settings-update
  url: https://artifacts.apis.io/myenergi/skills/myenergi-device-settings-update.md
- name: myenergi-gridpay-activate
  slug: myenergi-gridpay-activate
  url: https://artifacts.apis.io/myenergi/skills/myenergi-gridpay-activate.md
- name: handle-zappi-boost
  slug: myenergi-handle-zappi-boost
  url: https://artifacts.apis.io/myenergi/skills/myenergi-handle-zappi-boost.md
slug: myenergi
tags:
- Company
- Renewable Energy
- EV Charging
- Solar
- Battery Storage
website: https://www.myenergi.com/
---
