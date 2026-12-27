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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 1
  name: Tarabut Agentic Access
  operation_count: 37
  slug: tarabut-agentic-access
  summary_line: 37 operations · 8 acting · 1 human-in-the-loop
api_count: 12
apis:
- baseURL: https://oauth.tarabutgateway.io/sandbox
  baseurl_source: declared
  description: The Access Token API from Tarabut, for access token.
  name: Tarabut Access Token API
  slug: tarabut-access-token-api
- baseURL: https://api.sau.sandbox.tarabutgateway.io
  baseurl_source: spec
  description: The Balance Insights API from Tarabut, for balance insights.
  name: Tarabut Balance Insights API
  slug: tarabut-balance-insights-api
- baseURL: https://api.sau.sandbox.tarabutgateway.io
  baseurl_source: spec
  description: The Categorisation API from Tarabut, for categorisation.
  name: Tarabut Categorisation API
  slug: tarabut-categorisation-api
- baseURL: https://api.sau.sandbox.tarabutgateway.io
  baseurl_source: spec
  description: The Connect API from Tarabut, for connect.
  name: Tarabut Connect API
  slug: tarabut-connect-api
- baseURL: https://api.sau.sandbox.tarabutgateway.io
  baseurl_source: spec
  description: The default API from Tarabut, for default.
  name: Tarabut Default API
  slug: tarabut-default-api
- baseURL: https://api.sau.sandbox.tarabutgateway.io
  baseurl_source: spec
  description: The Income Insights API from Tarabut, for income insights.
  name: Tarabut Income Insights API
  slug: tarabut-income-insights-api
- baseURL: https://api.sau.sandbox.tarabutgateway.io
  baseurl_source: spec
  description: The Risk API from Tarabut, for risk.
  name: Tarabut Risk API
  slug: tarabut-risk-api
- baseURL: https://api.sau.sandbox.tarabutgateway.io
  baseurl_source: spec
  description: The Salary Check API from Tarabut, for salary check.
  name: Tarabut Salary Check API
  slug: tarabut-salary-check-api
- baseURL: https://api.sau.sandbox.tarabutgateway.io
  baseurl_source: spec
  description: The Spending Insights API from Tarabut, for spending insights.
  name: Tarabut Spending Insights API
  slug: tarabut-spending-insights-api
- baseURL: https://api.sau.sandbox.tarabutgateway.io
  baseurl_source: spec
  description: The Transaction Insights API from Tarabut, for transaction insights.
  name: Tarabut Transaction Insights API
  slug: tarabut-transaction-insights-api
- baseURL: https://api.sau.sandbox.tarabutgateway.io
  baseurl_source: spec
  description: The Verification API from Tarabut, for verification.
  name: Tarabut Verification API
  slug: tarabut-verification-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/tarabut/agentic-access/tarabut-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tarabut-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tarabut/rules/tarabut-rules.yml
  title: ''
  type: Spectral
  url: rules/tarabut-rules.yml
- group: design
  href: https://artifacts.apis.io/tarabut/vocabulary/tarabut-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tarabut-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tarabut/errors/tarabut-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tarabut-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tarabut/conformance/tarabut-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tarabut-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tarabut/llms/tarabut-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tarabut-llms.txt
- group: other
  href: https://artifacts.apis.io/tarabut/hosts/tarabut-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tarabut-hosts.yml
- group: other
  href: https://artifacts.apis.io/tarabut/vendors/tarabut-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tarabut-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tarabut.com/docs/getting-started-with-tarabut
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tarabut.com/
- group: auth
  href: https://artifacts.apis.io/tarabut/authentication/tarabut-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tarabut-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.tarabut.com
- group: auth
  href: https://artifacts.apis.io/tarabut/security/tarabut-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tarabut-domain-security.yml
coverage:
  checked: '2026-12-21'
  detail: The provider's website redirects to an error page and offers no developer documentation or API specifications.
  evidence:
  - status: 307
    url: https://tarabut.com
  reason: no-developer-program
  state: none
created: '2026-12-20'
description: Tarabut is the leading open banking platform in the MENA region, operating in Saudi Arabia, Bahrain, and the United Arab Emirates. It enables financial institutions and fintechs to securely share banking data, embed finance services, and unlock new opportunities through APIs that provide account information, transaction history, and payment initiation. The company focuses on compliance, security, and a developer‑friendly experience, offering comprehensive documentation, sandbox environments, and support for integration partners across the Middle East.
layout: provider
modified: '2026-12-20'
name: Tarabut
nav: Providers
network: true
overview: 'Tarabut publishes 12 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Access Token API, Balance Insights API, Categorisation API, and 8 more. Tagged areas include Company.


  The Tarabut catalog on APIs.io includes 1 Spectral governance ruleset.


  Tarabut''s developer surface includes getting-started guide, documentation, authentication, and 10 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Tarabut API Rules
  rule_count: 48
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 3
  slug: tarabut-rules
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.94
  coverage:
    artifact_dirs: 17
    catalog_earned: 28.8
    catalog_earned_first_party: 0.0
    catalog_gap: 86.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 32.6
    discoverability: 48.2
    operational_transparency: 0.0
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
      total: 11
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Tarabut Authentication
  slug: tarabut-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Tarabut Domain Security
  slug: tarabut-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tarabut
tags:
- Company
website: https://www.tarabut.com
---
