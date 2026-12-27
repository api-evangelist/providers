---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 0
  name: Ledgy Agentic Access
  operation_count: 49
  slug: ledgy-app-agentic-access
  summary_line: 49 operations · 28 acting
api_count: 1
apis:
- description: API for Ledgy mobile application (not publicly documented)
  name: Ledgy API
  slug: ledgy-api
- description: The Accounts API from Ledgy — 2 operation(s) for accounts.
  name: Ledgy Accounts API
  slug: ledgy-app-accounts-api
- description: The Budgets API from Ledgy — 2 operation(s) for budgets.
  name: Ledgy Budgets API
  slug: ledgy-app-budgets-api
- description: The Categories API from Ledgy — 5 operation(s) for categories.
  name: Ledgy Categories API
  slug: ledgy-app-categories-api
- description: The GroupMembers API from Ledgy — 1 operation(s) for groupmembers.
  name: Ledgy Group Members API
  slug: ledgy-app-groupmembers-api
- description: The Groups API from Ledgy — 2 operation(s) for groups.
  name: Ledgy Groups API
  slug: ledgy-app-groups-api
- description: The Icons API from Ledgy — 1 operation(s) for icons.
  name: Ledgy Icons API
  slug: ledgy-app-icons-api
- description: The RecurringTransactions API from Ledgy — 2 operation(s) for recurringtransactions.
  name: Ledgy Recurring Transactions API
  slug: ledgy-app-recurringtransactions-api
- description: The Reports API from Ledgy — 3 operation(s) for reports.
  name: Ledgy Reports API
  slug: ledgy-app-reports-api
- description: The Settlements API from Ledgy — 2 operation(s) for settlements.
  name: Ledgy Settlements API
  slug: ledgy-app-settlements-api
- description: The Transactions API from Ledgy — 5 operation(s) for transactions.
  name: Ledgy Transactions API
  slug: ledgy-app-transactions-api
- description: The User Settings API from Ledgy — 1 operation(s) for user settings.
  name: Ledgy User Settings API
  slug: ledgy-app-user-settings-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/ledgy-app/capabilities/ledgy-app-capability-edges.yml
  title: Ledgy Business Capability Map
  type: CapabilityMap
  url: capabilities/ledgy-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ledgy-app/agentic-access/ledgy-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ledgy-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/ledgy-app/plans/ledgy-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ledgy-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ledgy-app/rules/ledgy-app-rules.yml
  title: ''
  type: Spectral
  url: rules/ledgy-app-rules.yml
- group: design
  href: https://artifacts.apis.io/ledgy-app/json-ld/ledgy-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ledgy-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/ledgy-app/vocabulary/ledgy-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ledgy-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ledgy-app/data-model/ledgy-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ledgy-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/ledgy-app/errors/ledgy-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ledgy-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ledgy-app/conformance/ledgy-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ledgy-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ledgy-app/llms/ledgy-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ledgy-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/ledgy-app/well-known/ledgy-app-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ledgy-app-api-security.txt
- group: agent
  href: https://artifacts.apis.io/ledgy-app/well-known/ledgy-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ledgy-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/ledgy-app/hosts/ledgy-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ledgy-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/ledgy-app/vendors/ledgy-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ledgy-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ledgy-app/authentication/ledgy-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ledgy-app-authentication.yml
- group: other
  title: ''
  type: Coverage
  url: https://api.ledgy.app/swagger/v1/swagger.json
- group: auth
  href: https://artifacts.apis.io/ledgy-app/security/ledgy-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ledgy-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ledgy.app/
- group: docs
  title: ''
  type: Documentation
  url: https://ledgy.app/api-v1.html
- group: commercial
  title: ''
  type: Pricing
  url: https://ledgy.app/pricing.html
- group: operate
  title: ''
  type: Support
  url: https://ledgy.app/support.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ledgy.app/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ledgy.app/privacy.html
coverage:
  checked: '2026-11-15'
  detail: Spec found at https://api.ledgy.app/swagger/v1/swagger.json describes Manilo API, not Ledgy; no owned contract
  evidence:
  - status: 200
    url: https://api.ledgy.app/swagger/v1/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: Ledgy is a multi-currency expense tracking app for iOS that lets users capture expenses via voice, photo, or text, automatically categorizes them with AI, and syncs data across devices via an encrypted cloud. It offers free solo use, with paid cloud features for multi-device sync, sharing, and advanced AI assistance. The service includes a web dashboard, Apple Watch integration, Telegram bot, and supports 14 languages.
image: https://ledgy.app/assets/og-image.png
jsonld:
- class_count: 52
  name: Ledgy App Context
  property_count: 86
  slug: ledgy-app-context
layout: provider
modified: '2026-11-15'
name: Ledgy
nav: Providers
network: true
overview: 'Ledgy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Accounts API, Budgets API, Categories API, and 9 more. Tagged areas include Finance, Expense Tracking, iOS, Artificial Intelligence, and Multi-Currency.


  The Ledgy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ledgy''s developer surface includes authentication, documentation, pricing, support, and 19 more developer resources.'
plans:
- name: Ledgy Plans Pricing
  plan_count: 3
  slug: ledgy-app-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Ledgy API Rules
  rule_count: 43
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 4
  slug: ledgy-app-rules
score:
  band: developing
  composite: 40.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.88
  coverage:
    artifact_dirs: 22
    catalog_earned: 60.8
    catalog_earned_first_party: 12.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 54.4
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ledgy-app/ledgy-app-2026-12-08T224242.png
security:
- kind: authentication
  name: Ledgy Authentication
  slug: ledgy-app-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Ledgy Domain Security
  slug: ledgy-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ledgy-app
tags:
- Finance
- Expense Tracking
- iOS
- Artificial Intelligence
- Multi-Currency
website: https://ledgy.app/
---
