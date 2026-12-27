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
  dimensions:
    agent_card: false
    agent_skills: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SentEdge Agentic Access
  operation_count: 9
  slug: sentedge-agentic-access
  summary_line: 9 operations
api_count: 1
apis:
- baseURL: https://www.sentedge.com/api
  baseurl_source: declared
  description: Historical and aggregated measurements.
  name: SentEdge Historical API
  slug: sentedge-historical-api
- baseURL: https://www.sentedge.com/api
  baseurl_source: declared
  description: Most recent interval measurements.
  name: SentEdge Latest API
  slug: sentedge-latest-api
- baseURL: https://www.sentedge.com/api
  baseurl_source: declared
  description: Sentiment measurements for the embeddable widget.
  name: SentEdge Widget API
  slug: sentedge-widget-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/sentedge/agentic-access/sentedge-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sentedge-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/sentedge/plans/sentedge-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sentedge-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sentedge/rules/sentedge-rules.yml
  title: ''
  type: Spectral
  url: rules/sentedge-rules.yml
- group: design
  href: https://artifacts.apis.io/sentedge/json-ld/sentedge-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sentedge-context.jsonld
- group: design
  href: https://artifacts.apis.io/sentedge/vocabulary/sentedge-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sentedge-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sentedge/data-model/sentedge-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sentedge-data-model.yml
- group: design
  href: https://artifacts.apis.io/sentedge/errors/sentedge-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sentedge-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sentedge/conformance/sentedge-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sentedge-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sentedge/llms/sentedge-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sentedge-llms.txt
- group: other
  href: https://artifacts.apis.io/sentedge/hosts/sentedge-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sentedge-hosts.yml
- group: other
  href: https://artifacts.apis.io/sentedge/vendors/sentedge-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sentedge-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sentedge.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sentedge.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.sentedge.com/login
- group: auth
  href: https://artifacts.apis.io/sentedge/authentication/sentedge-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sentedge-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sentedge/security/sentedge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sentedge-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sentedge.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.sentedge.com/documentation
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sentedge.com/pricing
- group: docs
  title: ''
  type: APIReference
  url: https://www.sentedge.com/api
created: '2026-12-14'
description: SentEdge provides cryptocurrency sentiment data through a public API, offering metrics that developers, analysts, and software businesses can integrate into their applications to gauge market sentiment. The platform aggregates crypto‑related content, processes it into sentiment scores, and supplies endpoints for real‑time and historical analysis, supporting use cases such as trading bots, market research, and portfolio monitoring.
jsonld:
- class_count: 2
  name: Sentedge Context
  property_count: 1
  slug: sentedge-context
layout: provider
modified: '2026-12-14'
name: SentEdge
nav: Providers
network: true
overview: 'SentEdge publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Historical API, Latest API, and Widget API. Tagged areas include Company, Cryptocurrency, Sentiment, and Data.


  The SentEdge catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SentEdge''s developer surface includes authentication, documentation, pricing, API reference, and 16 more developer resources.'
plans:
- name: SentEdge Plans Pricing
  plan_count: 5
  slug: sentedge-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: SentEdge API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: sentedge-rules
score:
  band: developing
  composite: 43.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    base: 42.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.32
  coverage:
    artifact_dirs: 20
    catalog_earned: 52.8
    catalog_earned_first_party: 12.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 64.4
    developer_ergonomics: 27.9
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: SentEdge Authentication
  slug: sentedge-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SentEdge Domain Security
  slug: sentedge-domain-security
  summary_line: TLSv1.3
slug: sentedge
tags:
- Company
- Cryptocurrency
- Sentiment
- Data
website: https://www.sentedge.com/
---
