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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Fintent Agentic Access
  operation_count: 15
  slug: fintent-ai-agentic-access
  summary_line: 15 operations · 6 acting
api_count: 1
apis:
- baseURL: https://app.fintent.ai
  baseurl_source: declared
  description: The Public API from Fintent — 13 operation(s) for public.
  name: Fintent Public API
  slug: fintent-ai-public-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/fintent-ai/agentic-access/fintent-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fintent-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/fintent-ai/rules/fintent-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/fintent-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/fintent-ai/json-ld/fintent-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fintent-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/fintent-ai/vocabulary/fintent-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fintent-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fintent-ai/data-model/fintent-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fintent-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/fintent-ai/errors/fintent-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fintent-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fintent-ai/conformance/fintent-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fintent-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fintent-ai/llms/fintent-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fintent-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/fintent-ai/well-known/fintent-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fintent-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/fintent-ai/hosts/fintent-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fintent-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/fintent-ai/vendors/fintent-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fintent-ai-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://app.fintent.ai/api/docs
- group: auth
  href: https://artifacts.apis.io/fintent-ai/authentication/fintent-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fintent-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fintent-ai/security/fintent-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fintent-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fintent.ai/
created: '2026-11-08'
description: Fintent is a deal-sourcing platform that predicts which US companies are likely to be acquired, raise capital, or enter distress 6 to 24 months early. It combines predictive signals with company search, sector trends, and verified management contacts, serving private equity, investment banks, and corporate development teams.
image: https://fintent.ai/wp-content/uploads/2026/10/fintent-screeners-v5.webp
json_schemas:
- name: HistoryPoint
  property_count: 11
  slug: fintent-ai-history-point
jsonld:
- class_count: 2
  name: Fintent Ai Context
  property_count: 12
  slug: fintent-ai-context
layout: provider
modified: '2026-11-08'
name: Fintent
nav: Providers
network: true
overview: 'Fintent publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Public API. Tagged areas include Artificial Intelligence, M&A, Predictive Analytics, Deal Sourcing, and Private Equity.


  The Fintent catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fintent''s developer surface includes API reference, authentication, and 13 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Fintent API Rules
  rule_count: 46
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 3
  slug: fintent-ai-rules
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 15.1
      score: 10.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.43
  coverage:
    artifact_dirs: 19
    catalog_earned: 56.2
    catalog_earned_first_party: 0.0
    catalog_gap: 58.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 64.6
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 28.4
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
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Fintent Authentication
  slug: fintent-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Fintent Domain Security
  slug: fintent-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fintent-ai
tags:
- Artificial Intelligence
- M&A
- Predictive Analytics
- Deal Sourcing
- Private Equity
website: https://fintent.ai/
---
