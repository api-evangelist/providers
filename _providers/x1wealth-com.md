---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
- acting_count: 2
  human_in_the_loop: 0
  name: X1 Wealth Agentic Access
  operation_count: 2
  slug: x1wealth-com-agentic-access
  summary_line: 2 operations · 2 acting
api_count: 1
apis:
- baseURL: https://x1wealth.com
  baseurl_source: declared
  description: Public endpoints used by X1 marketing tools.
  name: X1 Wealth Public Tools API
  slug: x1wealth-com-public-tools-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/x1wealth-com/agentic-access/x1wealth-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/x1wealth-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/x1wealth-com/plans/x1wealth-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/x1wealth-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/x1wealth-com/rules/x1wealth-com-rules.yml
  title: ''
  type: Spectral
  url: rules/x1wealth-com-rules.yml
- group: design
  href: https://artifacts.apis.io/x1wealth-com/json-ld/x1wealth-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/x1wealth-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/x1wealth-com/vocabulary/x1wealth-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/x1wealth-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/x1wealth-com/data-model/x1wealth-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/x1wealth-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://x1wealth.com/security
- group: design
  href: https://artifacts.apis.io/x1wealth-com/errors/x1wealth-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/x1wealth-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/x1wealth-com/conformance/x1wealth-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/x1wealth-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/x1wealth-com/llms/x1wealth-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/x1wealth-com-llms.txt
- group: other
  href: https://artifacts.apis.io/x1wealth-com/hosts/x1wealth-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/x1wealth-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/x1wealth-com/vendors/x1wealth-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/x1wealth-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://x1wealth.com/security
- group: start
  title: ''
  type: Login
  url: https://app.x1wealth.com/sign-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/silverstein/
- group: company
  title: ''
  type: Blog
  url: https://x1wealth.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://x1wealth.com/connect
- group: docs
  title: ''
  type: APIReference
  url: https://x1wealth.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/x1wealth-com/security/x1wealth-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/x1wealth-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/x1wealth-com/security/x1wealth-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/x1wealth-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://x1wealth.com/
- group: docs
  title: ''
  type: Documentation
  url: https://x1wealth.com/features
- group: start
  title: ''
  type: DeveloperPortal
  url: https://x1wealth.com/company
- group: commercial
  title: ''
  type: Pricing
  url: https://x1wealth.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://x1wealth.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://x1wealth.com/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://x1wealth.com/legal/privacy-policy
created: '2026-11-28'
description: X1 Wealth Technologies offers an AI‑powered family office platform designed for households with complex financial lives. The service aggregates assets, documents, trusts and advisors into a single view, providing tools for tax, estate, investment and insurance management, while delivering a personalized digital experience for families and their professional teams.
image: https://x1wealth.com/images/story/homepage-share-v1.jpg
json_schemas:
- name: CashflowAnalyzerRequest
  property_count: 1
  slug: x1wealth-com-cashflow-analyzer-request
- name: PersonaResult
  property_count: 7
  slug: x1wealth-com-persona-result
- name: ScannerRequest
  property_count: 2
  slug: x1wealth-com-scanner-request
- name: ScannerResult
  property_count: 5
  slug: x1wealth-com-scanner-result
jsonld:
- class_count: 8
  name: X1Wealth Com Context
  property_count: 20
  slug: x1wealth-com-context
layout: provider
modified: '2026-11-28'
name: X1 Wealth
nav: Providers
network: true
overview: 'X1 Wealth publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Public Tools API. Tagged areas include WealthTech, Artificial Intelligence, Family Office, Financial Services, and Investment Management.


  The X1 Wealth catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  X1 Wealth''s developer surface includes engineering blog, getting-started guide, API reference, documentation, pricing, support, and 21 more developer resources.'
plans:
- name: X1 Wealth Plans Pricing
  plan_count: 11
  slug: x1wealth-com-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: X1 Wealth API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: x1wealth-com-rules
score:
  band: developing
  composite: 52.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.86
  coverage:
    artifact_dirs: 21
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 66.8
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: X1 Wealth Domain Security
  slug: x1wealth-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: X1 Wealth Trust Center
  slug: x1wealth-com-trust-center
  summary_line: SOC 2
slug: x1wealth-com
tags:
- WealthTech
- Artificial Intelligence
- Family Office
- Financial Services
- Investment Management
website: https://x1wealth.com/
---
