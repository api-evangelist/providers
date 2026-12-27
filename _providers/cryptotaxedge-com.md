---
access_model:
  confidence: high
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
  - rate-limits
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
    cli: false
    consent_identity: signal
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
    openapi_examples: verified
    operation_distinctiveness: na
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
  score: 48.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: cryptotaxedge-com Agentic Access
  operation_count: 1
  slug: cryptotaxedge-com-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://app.cryptotaxedge.com
  baseurl_source: declared
  description: The Classify API from cryptotaxedge-com — 1 operation(s) for classify.
  name: cryptotaxedge-com Classify API
  phrasing_intents:
  - id: classifyTransaction
    intent: Classify a single transaction hash
    question: How do I get the tax treatment of one Ethereum transaction?
  phrasing_ops: 1
  slug: cryptotaxedge-com-classify-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/cryptotaxedge-com/agentic-access/cryptotaxedge-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cryptotaxedge-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cryptotaxedge-com/rate-limits/cryptotaxedge-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cryptotaxedge-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cryptotaxedge-com/plans/cryptotaxedge-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cryptotaxedge-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cryptotaxedge-com/rules/cryptotaxedge-com-rules.yml
  title: ''
  type: Spectral
  url: rules/cryptotaxedge-com-rules.yml
- group: design
  href: https://artifacts.apis.io/cryptotaxedge-com/json-ld/cryptotaxedge-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cryptotaxedge-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/cryptotaxedge-com/vocabulary/cryptotaxedge-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cryptotaxedge-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cryptotaxedge-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cryptotaxedge-com/data-model/cryptotaxedge-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cryptotaxedge-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/cryptotaxedge-com/components/cryptotaxedge-com-components.yml
  title: ''
  type: Components
  url: components/cryptotaxedge-com-components.yml
- group: auth
  href: https://artifacts.apis.io/cryptotaxedge-com/authentication/cryptotaxedge-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cryptotaxedge-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/cryptotaxedge-com/errors/cryptotaxedge-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cryptotaxedge-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cryptotaxedge-com/conformance/cryptotaxedge-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cryptotaxedge-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cryptotaxedge-com/llms/cryptotaxedge-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cryptotaxedge-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/cryptotaxedge-com/well-known/cryptotaxedge-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cryptotaxedge-com-security.txt
- group: agent
  href: https://artifacts.apis.io/cryptotaxedge-com/well-known/cryptotaxedge-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cryptotaxedge-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/cryptotaxedge-com/hosts/cryptotaxedge-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cryptotaxedge-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cryptotaxedge-com/vendors/cryptotaxedge-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cryptotaxedge-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://cryptotaxedge.com/security
- group: auth
  href: https://artifacts.apis.io/cryptotaxedge-com/security/cryptotaxedge-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cryptotaxedge-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cryptotaxedge-com/security/cryptotaxedge-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cryptotaxedge-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cryptotaxedge.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cryptotaxedge.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://cryptotaxedge.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://dashboard.cryptotaxedge.com/api/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://cryptotaxedge.com/docs
- group: operate
  title: ''
  type: Support
  url: mailto:hello@cryptotaxedge.com
- group: company
  title: ''
  type: Blog
  url: https://cryptotaxedge.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sturs49
- group: commercial
  title: ''
  type: Pricing
  url: https://cryptotaxedge.com/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.cryptotaxedge.com/settings#api
created: '2026-10-30'
description: CryptoTaxEdge provides a digital-asset tax classification API that transforms on-chain transaction data into tax-ready categories and treatments. It offers an AI-driven classification engine with confidence scores and reasoning, supporting over 100 blockchains and thousands of protocol rules. The service is available via a REST API and an MCP server, with free tier limits and paid plans for higher volume. Documentation, pricing, and a public OpenAPI spec are hosted on the company site.
finops:
- has_sources: true
  method: derived
  name: cryptotaxedge-com Finops
  primary_unit: ''
  service_category: ''
  slug: cryptotaxedge-com-finops
  template: true
image: https://cryptotaxedge.com/logo.png
json_schemas:
- name: Classification
  property_count: 14
  slug: cryptotaxedge-com-classification
- name: Policy
  property_count: 2
  slug: cryptotaxedge-com-policy
jsonld:
- class_count: 5
  name: Cryptotaxedge Com Context
  property_count: 28
  slug: cryptotaxedge-com-context
layout: provider
modified: '2026-10-30'
name: cryptotaxedge-com
nav: Providers
network: true
overview: 'cryptotaxedge-com publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Classify API. Tagged areas include Company, Finance, Tax, Cryptocurrency, and Accounting.


  The cryptotaxedge-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  cryptotaxedge-com''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 23 more developer resources.'
plans:
- name: cryptotaxedge-com Plans Pricing
  plan_count: 5
  slug: cryptotaxedge-com-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 1
  name: cryptotaxedge-com Rate Limits
  slug: cryptotaxedge-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: cryptotaxedge-com API Rules
  rule_count: 17
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 1
  slug: cryptotaxedge-com-rules
score:
  band: strong
  composite: 55.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.11
  coverage:
    artifact_dirs: 39
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 74.8
    developer_ergonomics: 62.1
    discoverability: 83.9
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cryptotaxedge-com/cryptotaxedge-com-2026-11-03T125714.png
security:
- kind: authentication
  name: cryptotaxedge-com Authentication
  slug: cryptotaxedge-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: cryptotaxedge-com Domain Security
  slug: cryptotaxedge-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: cryptotaxedge-com Vulnerability Disclosure
  slug: cryptotaxedge-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: classify-transaction
  slug: cryptotaxedge-com-classify-transaction
  url: https://artifacts.apis.io/cryptotaxedge-com/skills/cryptotaxedge-com-classify-transaction.md
slug: cryptotaxedge-com
tags:
- Company
- Finance
- Tax
- Cryptocurrency
- Accounting
website: https://cryptotaxedge.com/
---
