---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Warm Agentic Access
  operation_count: 10
  slug: warm-io-agentic-access
  summary_line: 10 operations · 3 acting
api_count: 2
apis:
- baseURL: https://app.warm.io
  baseurl_source: declared
  description: The Automation API from Warm, for automation.
  name: Warm Automation API
  slug: warm-io-automation-api
- baseURL: https://app.warm.io
  baseurl_source: declared
  description: Export financial data as structured JSON
  name: Warm Export API
  slug: warm-io-export-api
- baseURL: https://app.warm.io
  baseurl_source: declared
  description: The Handoffs API from Warm, for handoffs.
  name: Warm Handoffs API
  slug: warm-io-handoffs-api
- baseURL: https://app.warm.io
  baseurl_source: declared
  description: The Verification API from Warm, for verification.
  name: Warm Verification API
  slug: warm-io-verification-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/warm-io/agentic-access/warm-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/warm-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/warm-io/plans/warm-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/warm-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/warm-io/rules/warm-io-rules.yml
  title: ''
  type: Spectral
  url: rules/warm-io-rules.yml
- group: design
  href: https://artifacts.apis.io/warm-io/json-ld/warm-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/warm-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/warm-io/vocabulary/warm-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/warm-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/warm-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/warm-io/data-model/warm-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/warm-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/warm-io/cli/warm-io-cli.yml
  title: ''
  type: CLI
  url: cli/warm-io-cli.yml
- group: auth
  href: https://artifacts.apis.io/warm-io/authentication/warm-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/warm-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/warm-io/errors/warm-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/warm-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/warm-io/conformance/warm-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/warm-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/warm-io/llms/warm-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/warm-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/warm-io/well-known/warm-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/warm-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/warm-io/hosts/warm-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/warm-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/warm-io/vendors/warm-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/warm-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/warm-io/packages/warm-io-packages.yml
  title: ''
  type: SDKs
  url: packages/warm-io-packages.yml
- group: build
  href: https://artifacts.apis.io/warm-io/packages/warm-io-packages.yml
  title: ''
  type: Packages
  url: packages/warm-io-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.warm.io/
- group: auth
  title: ''
  type: Security
  url: https://warm.io/security/
- group: start
  title: ''
  type: Login
  url: https://app.warm.io/login
- group: auth
  href: https://artifacts.apis.io/warm-io/security/warm-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/warm-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://warm.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://warm.io/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://warm.io/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://warm.io/developers/
- group: start
  title: ''
  type: GettingStarted
  url: https://warm.io/developers/
- group: operate
  title: ''
  type: Support
  url: https://warm.io/contact/
- group: company
  title: ''
  type: Blog
  url: https://warm.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://warm.io/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://warm.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://warm.io/privacy/
created: '2026-12-24'
description: Warm provides a personal finance dashboard that aggregates balances, spending, and upcoming bills across multiple bank accounts. Users can manually track finances for free or enable automatic sync with paid plans that connect to over 12,000 banks. The platform offers features such as transaction search, budgeting, savings goals, net‑worth tracking, and AI‑driven workflow assistance, all without ever storing bank passwords. Warm aims to give users clear visibility into their financial health while maintaining strong security and privacy standards.
image: https://warm.io/og-default.png
json_schemas:
- name: AgentHandoffRequest
  property_count: 2
  slug: warm-io-agent-handoff-request
- name: AgentHandoffResponse
  property_count: 9
  slug: warm-io-agent-handoff-response
- name: ExportTransactionsResponse
  property_count: 4
  slug: warm-io-export-transactions-response
- name: FinancialContextMeta
  property_count: 8
  slug: warm-io-financial-context-meta
- name: FinancialContext
  property_count: 12
  slug: warm-io-financial-context
- name: TransactionMonth
  property_count: 5
  slug: warm-io-transaction-month
jsonld:
- class_count: 53
  name: Warm Io Context
  property_count: 184
  slug: warm-io-context
layout: provider
modified: '2026-12-24'
name: Warm
nav: Providers
network: true
overview: 'Warm publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Automation API, Export API, Handoffs API, and 1 more. Tagged areas include Personal Finance, Dashboards, Banking, Budgeting, and Artificial Intelligence.


  The Warm catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Warm''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 24 more developer resources.'
plans:
- name: Warm Plans Pricing
  plan_count: 5
  slug: warm-io-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Warm API Rules
  rule_count: 71
  severity_counts:
    error: 67
    hint: 0
    info: 3
    warn: 1
  slug: warm-io-rules
score:
  band: strong
  composite: 60.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 20.4
      score: 19.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.69
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 81.3
    developer_ergonomics: 73.8
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 19.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Warm Authentication
  slug: warm-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Warm Domain Security
  slug: warm-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: warm-io-handoffs
  slug: warm-io-handoffs
  url: https://artifacts.apis.io/warm-io/skills/warm-io-handoffs.md
slug: warm-io
tags:
- Personal Finance
- Dashboards
- Banking
- Budgeting
- Artificial Intelligence
website: https://warm.io/
---
