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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 2
  name: InferSports Agentic Access
  operation_count: 53
  slug: infersports-dev-agentic-access
  summary_line: 53 operations · 22 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.infersports.dev
  baseurl_source: declared
  description: The convert API from InferSports — 2 operation(s) for convert.
  name: InferSports Convert API
  slug: infersports-dev-convert-api
- baseURL: https://api.infersports.dev
  baseurl_source: declared
  description: The events API from InferSports — 8 operation(s) for events.
  name: InferSports Events API
  slug: infersports-dev-events-api
- baseURL: https://api.infersports.dev
  baseurl_source: declared
  description: The mcp API from InferSports — 18 operation(s) for mcp.
  name: InferSports MCP API
  slug: infersports-dev-mcp-api
- baseURL: https://api.infersports.dev
  baseurl_source: declared
  description: The metadata API from InferSports — 4 operation(s) for metadata.
  name: InferSports Metadata API
  slug: infersports-dev-metadata-api
- baseURL: https://api.infersports.dev
  baseurl_source: declared
  description: The odds API from InferSports — 1 operation(s) for odds.
  name: InferSports Odds API
  slug: infersports-dev-odds-api
- baseURL: https://api.infersports.dev
  baseurl_source: declared
  description: The ops API from InferSports — 2 operation(s) for ops.
  name: InferSports Ops API
  slug: infersports-dev-ops-api
- baseURL: https://api.infersports.dev
  baseurl_source: declared
  description: The platform API from InferSports — 13 operation(s) for platform.
  name: InferSports Platform API
  slug: infersports-dev-platform-api
- baseURL: https://api.infersports.dev
  baseurl_source: declared
  description: The resolve API from InferSports — 3 operation(s) for resolve.
  name: InferSports Resolve API
  slug: infersports-dev-resolve-api
- baseURL: https://api.infersports.dev
  baseurl_source: declared
  description: The results API from InferSports — 2 operation(s) for results.
  name: InferSports Results API
  slug: infersports-dev-results-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/infersports-dev/capabilities/infersports-dev-capability-edges.yml
  title: InferSports Business Capability Map
  type: CapabilityMap
  url: capabilities/infersports-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/infersports-dev/agentic-access/infersports-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/infersports-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/infersports-dev/plans/infersports-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/infersports-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/infersports-dev/rules/infersports-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/infersports-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/infersports-dev/json-ld/infersports-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/infersports-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/infersports-dev/vocabulary/infersports-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/infersports-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/infersports-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/infersports-dev/data-model/infersports-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/infersports-dev-data-model.yml
- group: operate
  href: https://artifacts.apis.io/infersports-dev/changelog/infersports-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/infersports-dev-changelog.yml
- group: auth
  href: https://artifacts.apis.io/infersports-dev/authentication/infersports-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/infersports-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/infersports-dev/errors/infersports-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/infersports-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/infersports-dev/conformance/infersports-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/infersports-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/infersports-dev/llms/infersports-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/infersports-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/infersports-dev/hosts/infersports-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/infersports-dev-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://infersports.dev/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://infersports.dev/status
- group: start
  title: ''
  type: Sandbox
  url: https://infersports.dev/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://infersports.dev/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://infersports.dev/pricing
- group: start
  title: ''
  type: Login
  url: https://infersports.dev/login
- group: docs
  title: ''
  type: Documentation
  url: https://docs.infersports.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://infersports.dev/changelog
- group: auth
  href: https://artifacts.apis.io/infersports-dev/security/infersports-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infersports-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://infersports.dev/
created: '2026-11-12'
description: 'infersports-dev is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
json_schemas:
- name: CompareLinesResult
  property_count: 17
  slug: infersports-dev-compare-lines-result
- name: CompareProbResult
  property_count: 22
  slug: infersports-dev-compare-prob-result
- name: FindValueResult
  property_count: 12
  slug: infersports-dev-find-value-result
- name: MatchInfoResult
  property_count: 13
  slug: infersports-dev-match-info-result
- name: OpeningLineResult
  property_count: 11
  slug: infersports-dev-opening-line-result
- name: ScoreProbResult
  property_count: 17
  slug: infersports-dev-score-prob-result
jsonld:
- class_count: 99
  name: Infersports Dev Context
  property_count: 157
  slug: infersports-dev-context
layout: provider
modified: '2026-11-12'
name: InferSports
nav: Providers
network: true
overview: 'InferSports publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Convert API, Events API, MCP API, and 6 more. Tagged areas include Odds API, Asian handicap, Developer Tools, and Real-Time Data.


  The InferSports catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  InferSports'' developer surface includes changelog, authentication, sandbox, pricing, documentation, API reference, and 18 more developer resources.'
plans:
- name: InferSports Plans Pricing
  plan_count: 4
  slug: infersports-dev-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: InferSports API Rules
  rule_count: 45
  severity_counts:
    error: 37
    hint: 0
    info: 3
    warn: 5
  slug: infersports-dev-rules
score:
  band: developing
  composite: 45.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.72
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 12.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 58.1
    developer_ergonomics: 36.6
    discoverability: 51.8
    operational_transparency: 28.6
  previous_composite: 45.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/infersports-dev/infersports-dev-2026-12-08T220435.png
security:
- kind: authentication
  name: InferSports Authentication
  slug: infersports-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: InferSports Domain Security
  slug: infersports-dev-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: infersports-dev-signup-flow
  slug: infersports-dev-signup-flow
  url: https://artifacts.apis.io/infersports-dev/skills/infersports-dev-signup-flow.md
slug: infersports-dev
tags:
- Odds API
- Asian handicap
- Developer Tools
- Real-Time Data
website: https://infersports.dev/
---
