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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: fAlpha Agentic Access
  operation_count: 16
  slug: falpha-ai-agentic-access
  summary_line: 16 operations
api_count: 1
apis:
- baseURL: https://api.falpha.ai
  baseurl_source: declared
  description: The Account API from fAlpha — 2 operation(s) for account.
  name: fAlpha Account API
  slug: falpha-ai-account-api
- baseURL: https://api.falpha.ai
  baseurl_source: declared
  description: The Discovery API from fAlpha — 2 operation(s) for discovery.
  name: fAlpha Discovery API
  slug: falpha-ai-discovery-api
- baseURL: https://api.falpha.ai
  baseurl_source: declared
  description: The Events API from fAlpha — 1 operation(s) for events.
  name: fAlpha Events API
  slug: falpha-ai-events-api
- baseURL: https://api.falpha.ai
  baseurl_source: declared
  description: The Health API from fAlpha — 1 operation(s) for health.
  name: fAlpha Health API
  slug: falpha-ai-health-api
- baseURL: https://api.falpha.ai
  baseurl_source: declared
  description: The News API from fAlpha — 1 operation(s) for news.
  name: fAlpha News API
  slug: falpha-ai-news-api
- baseURL: https://api.falpha.ai
  baseurl_source: declared
  description: The Signals API from fAlpha — 9 operation(s) for signals.
  name: fAlpha Signals API
  slug: falpha-ai-signals-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/falpha-ai/capabilities/falpha-ai-capability-edges.yml
  title: fAlpha Business Capability Map
  type: CapabilityMap
  url: capabilities/falpha-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/falpha-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/falpha-ai/agentic-access/falpha-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/falpha-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/falpha-ai/plans/falpha-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/falpha-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/falpha-ai/rules/falpha-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/falpha-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/falpha-ai/json-ld/falpha-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/falpha-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/falpha-ai/vocabulary/falpha-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/falpha-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/falpha-ai/data-model/falpha-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/falpha-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/falpha-ai/errors/falpha-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/falpha-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/falpha-ai/conformance/falpha-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/falpha-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/falpha-ai/llms/falpha-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/falpha-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/falpha-ai/well-known/falpha-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/falpha-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/falpha-ai/well-known/falpha-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/falpha-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/falpha-ai/hosts/falpha-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/falpha-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://falpha.ai/terms
- group: auth
  title: ''
  type: Security
  url: https://falpha.ai/security
- group: build
  title: ''
  type: SDKs
  url: https://falpha.ai/sdk
- group: commercial
  title: ''
  type: Pricing
  url: https://falpha.ai/pricing
- group: docs
  title: ''
  type: APIReference
  url: https://api.falpha.ai/docs
- group: auth
  href: https://artifacts.apis.io/falpha-ai/authentication/falpha-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/falpha-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/falpha-ai/security/falpha-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/falpha-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/falpha-ai/security/falpha-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/falpha-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://falpha.ai/
created: '2026-11-07'
description: fAlpha validates trade ideas before capital is committed, providing quantitative models that return expected impact, quality, confidence and drivers for each name. The platform offers independent pre‑trade validation, combining AI‑driven analytics with financial expertise to help investors make informed decisions.
image: https://falpha.ai/logo192.png
json_schemas:
- name: account_response
  property_count: 6
  slug: falpha-ai-account-response
- name: articles_list_response
  property_count: 4
  slug: falpha-ai-articles-list-response
- name: available_tickers_response
  property_count: 1
  slug: falpha-ai-available-tickers-response
- name: events_response
  property_count: 5
  slug: falpha-ai-events-response
- name: screener_response
  property_count: 11
  slug: falpha-ai-screener-response
- name: sectors_response
  property_count: 1
  slug: falpha-ai-sectors-response
- name: signal
  property_count: 11
  slug: falpha-ai-signal
- name: usage_response
  property_count: 8
  slug: falpha-ai-usage-response
jsonld:
- class_count: 23
  name: Falpha Ai Context
  property_count: 82
  slug: falpha-ai-context
layout: provider
modified: '2026-11-07'
name: fAlpha
nav: Providers
network: true
overview: 'fAlpha publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Discovery API, Events API, and 3 more. Tagged areas include Finance, Artificial Intelligence, Trading, Validation, and Analytics.


  The fAlpha catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  fAlpha''s developer surface includes pricing, API reference, authentication, and 20 more developer resources.'
plans:
- name: fAlpha Plans Pricing
  plan_count: 3
  slug: falpha-ai-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: fAlpha API Rules
  rule_count: 61
  severity_counts:
    error: 54
    hint: 0
    info: 3
    warn: 4
  slug: falpha-ai-rules
score:
  band: developing
  composite: 44.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.11
      facet: regulatory
      mean: 20.6
      score: 28.0
      weight: 0.15
    base: 43.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.93
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 70.9
    developer_ergonomics: 31.9
    discoverability: 73.2
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: fAlpha Authentication
  slug: falpha-ai-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: fAlpha Domain Security
  slug: falpha-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: fAlpha Vulnerability Disclosure
  slug: falpha-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: falpha-ai
tags:
- Finance
- Artificial Intelligence
- Trading
- Validation
- Analytics
website: https://falpha.ai/
---
