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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 48
  human_in_the_loop: 2
  name: Kova Agentic Access
  operation_count: 90
  slug: kovatools-com-agentic-access
  summary_line: 90 operations · 48 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://kovatools.com/api/v1
  baseurl_source: declared
  description: The Authentication API from Kova — 2 operation(s) for authentication.
  name: Kova Authentication API
  slug: kovatools-com-authentication-api
- baseURL: https://kovatools.com/api/v1
  baseurl_source: declared
  description: The Briefs API from Kova — 2 operation(s) for briefs.
  name: Kova Briefs API
  slug: kovatools-com-briefs-api
- baseURL: https://kovatools.com/api/v1
  baseurl_source: declared
  description: The Journal API from Kova — 9 operation(s) for journal.
  name: Kova Journal API
  slug: kovatools-com-journal-api
- baseURL: https://kovatools.com/api/v1
  baseurl_source: declared
  description: The Portfolio API from Kova — 7 operation(s) for portfolio.
  name: Kova Portfolio API
  slug: kovatools-com-portfolio-api
- baseURL: https://kovatools.com/api/v1
  baseurl_source: declared
  description: The Simulations API from Kova — 2 operation(s) for simulations.
  name: Kova Simulations API
  slug: kovatools-com-simulations-api
- baseURL: https://kovatools.com/api/v1
  baseurl_source: declared
  description: The Strategies API from Kova — 2 operation(s) for strategies.
  name: Kova Strategies API
  slug: kovatools-com-strategies-api
- baseURL: https://kovatools.com/api/v1
  baseurl_source: declared
  description: The Strategy Intelligence API from Kova — 10 operation(s) for strategy intelligence.
  name: Kova Strategy Intelligence API
  slug: kovatools-com-strategy-intelligence-api
- baseURL: https://kovatools.com/api/v1
  baseurl_source: declared
  description: The Versions API from Kova — 3 operation(s) for versions.
  name: Kova Versions API
  slug: kovatools-com-versions-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/kovatools-com/capabilities/kovatools-com-capability-edges.yml
  title: Kova Business Capability Map
  type: CapabilityMap
  url: capabilities/kovatools-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kovatools-com/agentic-access/kovatools-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kovatools-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/kovatools-com/plans/kovatools-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kovatools-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kovatools-com/rules/kovatools-com-rules.yml
  title: ''
  type: Spectral
  url: rules/kovatools-com-rules.yml
- group: design
  href: https://artifacts.apis.io/kovatools-com/json-ld/kovatools-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kovatools-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/kovatools-com/vocabulary/kovatools-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kovatools-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kovatools-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kovatools-com/data-model/kovatools-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kovatools-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/kovatools-com/errors/kovatools-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kovatools-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kovatools-com/conformance/kovatools-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kovatools-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kovatools-com/llms/kovatools-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kovatools-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/kovatools-com/well-known/kovatools-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kovatools-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/kovatools-com/hosts/kovatools-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kovatools-com-hosts.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://kovatools.com/agents
- group: auth
  href: https://artifacts.apis.io/kovatools-com/authentication/kovatools-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kovatools-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kovatools-com/security/kovatools-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kovatools-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kovatools.com/
- group: docs
  title: ''
  type: Documentation
  url: https://kovatools.com/api/docs
- group: docs
  title: ''
  type: APIReference
  url: https://kovatools.com/api/openapi.yaml
- group: commercial
  title: ''
  type: Pricing
  url: https://kovatools.com/pricing
- group: other
  title: ''
  type: SignIn
  url: https://kovatools.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kovatools.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kovatools.com/terms
created: '2026-11-14'
description: Kova provides a portfolio alignment platform for agentic investors, allowing them to define investment strategies, upload portfolio data, and receive alignment scores against their goals. The service offers a persistent strategy layer, real-time market data enrichment, and actionable insights without executing trades, focusing on transparency and control for investors.
image: https://kovatools.com/social/kova-card-20260608.png
json_schemas:
- name: ExplorerComparison
  property_count: 6
  slug: kovatools-com-explorer-comparison
- name: ExplorerMemory
  property_count: 6
  slug: kovatools-com-explorer-memory
- name: ExplorerOverview
  property_count: 7
  slug: kovatools-com-explorer-overview
- name: JournalEntry
  property_count: 25
  slug: kovatools-com-journal-entry
- name: StrategyIntelligence
  property_count: 9
  slug: kovatools-com-strategy-intelligence
- name: StrategyResponseResult
  property_count: 3
  slug: kovatools-com-strategy-response-result
jsonld:
- class_count: 39
  name: Kovatools Com Context
  property_count: 144
  slug: kovatools-com-context
layout: provider
modified: '2026-11-14'
name: Kova
nav: Providers
network: true
overview: 'Kova publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Authentication API, Briefs API, Journal API, and 5 more. Tagged areas include Finance, Investment, Portfolio, Alignment, and Software-as-a-Service.


  The Kova catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kova''s developer surface includes getting-started guide, authentication, documentation, API reference, pricing, and 18 more developer resources.'
plans:
- name: Kova Plans Pricing
  plan_count: 2
  slug: kovatools-com-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Kova API Rules
  rule_count: 49
  severity_counts:
    error: 39
    hint: 0
    info: 3
    warn: 7
  slug: kovatools-com-rules
score:
  band: developing
  composite: 44.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.08
  coverage:
    artifact_dirs: 23
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 70.2
    developer_ergonomics: 41.3
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kovatools-com/kovatools-com-2026-12-08T223415.png
security:
- kind: authentication
  name: Kova Authentication
  slug: kovatools-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Kova Domain Security
  slug: kovatools-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: kovatools-com-create-and-retrieve-strategy
  slug: kovatools-com-create-and-retrieve-strategy
  url: https://artifacts.apis.io/kovatools-com/skills/kovatools-com-create-and-retrieve-strategy.md
- name: kovatools-com-manage-strategy-versions
  slug: kovatools-com-manage-strategy-versions
  url: https://artifacts.apis.io/kovatools-com/skills/kovatools-com-manage-strategy-versions.md
- name: kovatools-com-run-and-fetch-simulation
  slug: kovatools-com-run-and-fetch-simulation
  url: https://artifacts.apis.io/kovatools-com/skills/kovatools-com-run-and-fetch-simulation.md
slug: kovatools-com
tags:
- Finance
- Investment
- Portfolio
- Alignment
- Software-as-a-Service
- Artificial Intelligence
website: https://kovatools.com/
---
