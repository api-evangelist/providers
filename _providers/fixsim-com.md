---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 20.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 40
  human_in_the_loop: 0
  name: FIXSIM Agentic Access
  operation_count: 84
  slug: fixsim-com-agentic-access
  summary_line: 84 operations · 40 acting
api_count: 1
apis:
- baseURL: https://portal.fixsim.com
  baseurl_source: declared
  description: The ExecutionsIn API from FIXSIM — 4 operation(s) for executionsin.
  name: FIXSIM Executions In API
  slug: fixsim-com-executionsin-api
- baseURL: https://portal.fixsim.com
  baseurl_source: declared
  description: The ExecutionsOut API from FIXSIM — 5 operation(s) for executionsout.
  name: FIXSIM Executions Out API
  slug: fixsim-com-executionsout-api
- baseURL: https://portal.fixsim.com
  baseurl_source: declared
  description: The Instances API from FIXSIM — 1 operation(s) for instances.
  name: FIXSIM Instances API
  slug: fixsim-com-instances-api
- baseURL: https://portal.fixsim.com
  baseurl_source: declared
  description: The OrdersIn API from FIXSIM — 5 operation(s) for ordersin.
  name: FIXSIM Orders In API
  slug: fixsim-com-ordersin-api
- baseURL: https://portal.fixsim.com
  baseurl_source: declared
  description: The OrdersOut API from FIXSIM — 6 operation(s) for ordersout.
  name: FIXSIM Orders Out API
  slug: fixsim-com-ordersout-api
- baseURL: https://portal.fixsim.com
  baseurl_source: declared
  description: The RawMessages API from FIXSIM — 1 operation(s) for rawmessages.
  name: FIXSIM Raw Messages API
  slug: fixsim-com-rawmessages-api
- baseURL: https://portal.fixsim.com
  baseurl_source: declared
  description: The Securities API from FIXSIM — 1 operation(s) for securities.
  name: FIXSIM Securities API
  slug: fixsim-com-securities-api
- baseURL: https://portal.fixsim.com
  baseurl_source: declared
  description: The Sessions API from FIXSIM — 3 operation(s) for sessions.
  name: FIXSIM Sessions API
  slug: fixsim-com-sessions-api
- baseURL: https://portal.fixsim.com
  baseurl_source: declared
  description: The SessionSettings API from FIXSIM — 1 operation(s) for sessionsettings.
  name: FIXSIM Session Settings API
  slug: fixsim-com-sessionsettings-api
- baseURL: https://portal.fixsim.com
  baseurl_source: declared
  description: The Sso API from FIXSIM — 4 operation(s) for sso.
  name: FIXSIM SSO API
  slug: fixsim-com-sso-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/fixsim-com/agentic-access/fixsim-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fixsim-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/fixsim-com/plans/fixsim-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fixsim-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fixsim-com/rules/fixsim-com-rules.yml
  title: ''
  type: Spectral
  url: rules/fixsim-com-rules.yml
- group: design
  href: https://artifacts.apis.io/fixsim-com/json-ld/fixsim-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fixsim-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/fixsim-com/vocabulary/fixsim-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fixsim-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fixsim-com/data-model/fixsim-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fixsim-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/fixsim-com/changelog/fixsim-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fixsim-com-changelog.yml
- group: start
  href: https://artifacts.apis.io/fixsim-com/sandbox/fixsim-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fixsim-com-sandbox.yml
- group: design
  href: https://artifacts.apis.io/fixsim-com/errors/fixsim-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fixsim-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fixsim-com/conformance/fixsim-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fixsim-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fixsim-com/llms/fixsim-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fixsim-com-llms.txt
- group: other
  href: https://artifacts.apis.io/fixsim-com/hosts/fixsim-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fixsim-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fixsim.com/tos
- group: start
  title: ''
  type: Sandbox
  url: https://www.fixsim.com/sandbox
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fixsim.com/privacypolicy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fixsim.com/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.fixsim.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.fixsim.com/whats-new
- group: start
  title: ''
  type: GettingStarted
  url: https://www.fixsim.com/fix-onboarding-delays
- group: docs
  title: ''
  type: APIReference
  url: https://portal.fixsim.com/swagger/index.html
- group: auth
  href: https://artifacts.apis.io/fixsim-com/authentication/fixsim-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fixsim-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fixsim-com/security/fixsim-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fixsim-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fixsim.com/
created: '2026-11-08'
description: FIXSIM provides a FIX Protocol testing platform offering sandbox environments, certification tools, and live FIX message simulation. It enables OMS/EMS vendors and broker‑dealers to validate session logic, replay messages, and automate regression testing without installations or sales calls. The service includes free trials, pricing details, tutorials, and extensive resources for FIX protocol developers.
image: https://www.fixsim.com/assets/img/og-image.png
json_schemas:
- name: ExecutionsIn
  property_count: 25
  slug: fixsim-com-executions-in
- name: ExecutionsOut
  property_count: 26
  slug: fixsim-com-executions-out
- name: InstanceInfo
  property_count: 4
  slug: fixsim-com-instance-info
- name: NewSecurity
  property_count: 4
  slug: fixsim-com-new-security
- name: OrderSingleIn
  property_count: 16
  slug: fixsim-com-order-single-in
- name: OrderSingleOut
  property_count: 16
  slug: fixsim-com-order-single-out
- name: RawMessage
  property_count: 1
  slug: fixsim-com-raw-message
- name: Security
  property_count: 5
  slug: fixsim-com-security
- name: SessionInfo
  property_count: 15
  slug: fixsim-com-session-info
- name: SessionSettings
  property_count: 19
  slug: fixsim-com-session-settings
jsonld:
- class_count: 22
  name: Fixsim Com Context
  property_count: 97
  slug: fixsim-com-context
layout: provider
modified: '2026-11-08'
name: FIXSIM
nav: Providers
network: true
overview: 'FIXSIM publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Executions In API, Executions Out API, Instances API, and 7 more. Tagged areas include FIX, FIX Protocol, Testing, Sandbox, and Financial Services.


  The FIXSIM catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FIXSIM''s developer surface includes changelog, sandbox, pricing, getting-started guide, API reference, authentication, and 17 more developer resources.'
plans:
- name: FIXSIM Plans Pricing
  plan_count: 3
  slug: fixsim-com-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: FIXSIM API Rules
  rule_count: 33
  severity_counts:
    error: 29
    hint: 0
    info: 2
    warn: 2
  slug: fixsim-com-rules
score:
  band: developing
  composite: 45.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.36
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 56.1
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fixsim-com/fixsim-com-2026-12-08T205735.png
security:
- kind: authentication
  name: FIXSIM Authentication
  slug: fixsim-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: FIXSIM Domain Security
  slug: fixsim-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fixsim-com
tags:
- FIX
- FIX Protocol
- Testing
- Sandbox
- Financial Services
website: https://fixsim.com/
---
