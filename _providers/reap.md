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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for Reap's financial infrastructure.
  name: Reap API
  slug: reap-api-2
- baseURL: https://sg.sandbox.api.reap.global
  baseurl_source: declared
  description: Reap API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: Reap API
  slug: reap-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/reap/rules/reap-rules.yml
  title: ''
  type: Spectral
  url: rules/reap-rules.yml
- group: design
  href: https://artifacts.apis.io/reap/vocabulary/reap-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/reap-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/reap/changelog/reap-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/reap-changelog.yml
- group: design
  href: https://artifacts.apis.io/reap/conventions/reap-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/reap-conventions.yml
- group: design
  href: https://artifacts.apis.io/reap/conventions/reap-conventions.yml
  title: ''
  type: Conventions
  url: conventions/reap-conventions.yml
- group: start
  href: https://artifacts.apis.io/reap/sandbox/reap-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/reap-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/reap/authentication/reap-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reap-authentication.yml
- group: build
  href: https://artifacts.apis.io/reap/errors/reap-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/reap-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/reap/conformance/reap-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reap-conformance.yml
- group: agent
  href: https://artifacts.apis.io/reap/llms/reap-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reap-llms.txt
- group: other
  href: https://artifacts.apis.io/reap/a2a/reap-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/reap-a2a.yml
- group: agent
  href: https://artifacts.apis.io/reap/well-known/reap-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reap-well-known.yml
- group: other
  href: https://artifacts.apis.io/reap/hosts/reap-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/reap-hosts.yml
- group: other
  href: https://artifacts.apis.io/reap/vendors/reap-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/reap-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reap.global/terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.reap.global/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.reap.global/
- group: auth
  title: ''
  type: Security
  url: https://reap.global/tags/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reap.global/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://reap.global/resources/info/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://reap.global/resources/company/media
- group: start
  title: ''
  type: Login
  url: https://dashboard.reap.global/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.reap.global/changelog
- group: company
  title: ''
  type: Blog
  url: https://reap.global/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.reap.global/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.reap.global/
- group: docs
  href: https://docs.reap.global/api-reference/overview
  title: ''
  type: APIReference
  url: https://docs.reap.global/api-reference/overview?__hstc=17958374.291496b668c03eff469b8539184c13f0.1791167450100.1795175638463.1797839457774.39&__hssc=17958374.1.1797839457774&__hsfp=cb2bc515dd4e597c21911c276b8577fe&_gl=1*1wvbr22*_gcl_au*OTUwNTQ3MjE0LjE3OTExNjc0NDIuNTY0NjI0MDUuMTc5NzgzOTQ4Mi4xNzk3ODM5ODQ3*_ga*
- group: auth
  href: https://artifacts.apis.io/reap/security/reap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reap-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reap.global
coverage:
  checked: '2026-12-24'
  detail: API host https://api.reap.global returns 503 for common OpenAPI URLs, and no machine-readable spec is published on the docs site.
  evidence:
  - status: 503
    url: https://api.reap.global/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Reap provides global financial infrastructure powered by stablecoins, offering corporate Visa cards, cross‑border payments, treasury management, and embedded finance APIs for businesses of all sizes. The platform enables seamless crypto‑fiat transactions, expense management, and real‑time settlement, positioning itself as a modern alternative to traditional banking services.
image: https://cdn.prod.website-files.com/680aece1e09d2fc748dc309c/6ab1e918cbe672135c7b45bf_Generic%20OG_v3.jpg
layout: provider
modified: '2026-12-20'
name: Reap
nav: Providers
network: true
overview: 'Reap is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Stablecoins, and Payments.


  The Reap catalog on APIs.io includes 1 Spectral governance ruleset.


  Reap''s developer surface includes changelog, sandbox, authentication, support, pricing, engineering blog, getting-started guide, and 22 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Reap API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: reap-rules
score:
  band: thin
  composite: 35.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.55
      facet: regulatory
      mean: 19.5
      score: 23.2
      weight: 0.15
    base: 34.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.17
  coverage:
    artifact_dirs: 20
    catalog_earned: 32.8
    catalog_earned_first_party: 0.0
    catalog_gap: 82.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 53.5
    discoverability: 57.1
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 23.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Reap Authentication
  slug: reap-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Reap Domain Security
  slug: reap-domain-security
  summary_line: TLSv1.3 · DMARC
slug: reap
tags:
- Company
- Finance
- Stablecoins
- Payments
website: https://reap.global
---
