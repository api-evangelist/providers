---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: na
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
  score: 19.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ArtificialWatch Agentic Access
  operation_count: 20
  slug: artificialwatch-agentic-access
  summary_line: 20 operations
api_count: 1
apis:
- baseURL: https://artificialwatch.com
  baseurl_source: declared
  description: The knowledge cutoff each lab publishes for its live models
  name: ArtificialWatch Cutoffs API
  slug: artificialwatch-cutoffs-api
- baseURL: https://artificialwatch.com
  baseurl_source: declared
  description: Composite indexes across public leaderboards
  name: ArtificialWatch Leaderboards API
  slug: artificialwatch-leaderboards-api
- baseURL: https://artificialwatch.com
  baseurl_source: declared
  description: Models whose weights anyone can download, with licence, size and rank
  name: ArtificialWatch Open Weights API
  slug: artificialwatch-open-weights-api
- baseURL: https://artificialwatch.com
  baseurl_source: declared
  description: First-party LLM API list prices
  name: ArtificialWatch Prices API
  slug: artificialwatch-prices-api
- baseURL: https://artificialwatch.com
  baseurl_source: declared
  description: The AI model release log
  name: ArtificialWatch Releases API
  slug: artificialwatch-releases-api
- baseURL: https://artificialwatch.com
  baseurl_source: declared
  description: Dated model shutdowns from the labs' own deprecation pages
  name: ArtificialWatch Retirements API
  slug: artificialwatch-retirements-api
- baseURL: https://artificialwatch.com
  baseurl_source: declared
  description: Anonymous models on OpenCode and the labs that claimed them
  name: ArtificialWatch Stealth API
  slug: artificialwatch-stealth-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/artificialwatch/agentic-access/artificialwatch-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/artificialwatch-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/artificialwatch/rules/artificialwatch-rules.yml
  title: ''
  type: Spectral
  url: rules/artificialwatch-rules.yml
- group: design
  href: https://artifacts.apis.io/artificialwatch/json-ld/artificialwatch-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/artificialwatch-context.jsonld
- group: design
  href: https://artifacts.apis.io/artificialwatch/vocabulary/artificialwatch-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/artificialwatch-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/artificialwatch/data-model/artificialwatch-data-model.yml
  title: ''
  type: DataModel
  url: data-model/artificialwatch-data-model.yml
- group: design
  href: https://artifacts.apis.io/artificialwatch/errors/artificialwatch-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/artificialwatch-problem-types.yml
- group: design
  href: https://artifacts.apis.io/artificialwatch/conformance/artificialwatch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/artificialwatch-conformance.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://artificialwatch.com/status
- group: company
  title: ''
  type: Newsroom
  url: https://artificialwatch.com/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://artificialwatch.com/releases
- group: agent
  href: https://artifacts.apis.io/artificialwatch/llms/artificialwatch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/artificialwatch-llms.txt
- group: other
  href: https://artifacts.apis.io/artificialwatch/hosts/artificialwatch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/artificialwatch-hosts.yml
- group: other
  href: https://artifacts.apis.io/artificialwatch/vendors/artificialwatch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/artificialwatch-vendors.yml
- group: auth
  href: https://artifacts.apis.io/artificialwatch/security/artificialwatch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/artificialwatch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://artificialwatch.com
- group: docs
  title: ''
  type: Documentation
  url: https://artificialwatch.com/data
- group: commercial
  title: ''
  type: TermsOfService
  url: https://artificialwatch.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://artificialwatch.com/privacy
coverage:
  checked: '2026-10-21'
  detail: Provider documentation is HTML only with no machine‑readable OpenAPI, GraphQL, AsyncAPI or other contract discovered.
  evidence:
  - status: 200
    url: https://artificialwatch.com/data
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-21'
description: ArtificialWatch is an independent third‑party monitor that tracks AI model releases across major labs. It sweeps provider APIs every 60 seconds and alerts users via email, push, SMS or phone call the moment a new model drops. The service offers a free tier with basic alerts and paid tiers adding instant Signal messages, automated calls, and team collaboration features. Data is provided as free key‑less JSON and CSV feeds under CC BY 4.0, including a Bench Index, Coding Index, release logs, model shutdown dates, and first‑party LLM API pricing.
image: https://artificialwatch.com/og-aw.png?v=4
json_schemas:
- name: Cutoffs
  property_count: 10
  slug: artificialwatch-cutoffs
- name: Index
  property_count: 9
  slug: artificialwatch-index
- name: LeadTime
  property_count: 9
  slug: artificialwatch-lead-time
- name: OpenWeights
  property_count: 12
  slug: artificialwatch-open-weights
- name: Retirements
  property_count: 10
  slug: artificialwatch-retirements
- name: StealthModels
  property_count: 11
  slug: artificialwatch-stealth-models
jsonld:
- class_count: 14
  name: Artificialwatch Context
  property_count: 75
  slug: artificialwatch-context
layout: provider
modified: '2026-10-21'
name: ArtificialWatch
nav: Providers
network: true
overview: 'ArtificialWatch publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Cutoffs API, Leaderboards API, Open Weights API, and 4 more. Tagged areas include AI MODEL DATA, Leaderboards, Benchmarks, RSS feed, and Open Data.


  The ArtificialWatch catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ArtificialWatch''s developer surface includes changelog, documentation, and 16 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: ArtificialWatch API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 2
  slug: artificialwatch-rules
score:
  band: developing
  composite: 40.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 13.3
      score: 15.4
      weight: 0.15
    base: 39.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.08
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 37.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 65.5
    developer_ergonomics: 9.3
    discoverability: 82.1
    operational_transparency: 28.6
  previous_composite: 40.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/artificialwatch/artificialwatch-2026-11-03T121132.png
security:
- kind: domain-security
  name: ArtificialWatch Domain Security
  slug: artificialwatch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: artificialwatch
tags:
- AI MODEL DATA
- Leaderboards
- Benchmarks
- RSS feed
- Open Data
website: https://artificialwatch.com
---
