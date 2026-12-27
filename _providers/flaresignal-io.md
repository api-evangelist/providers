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
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: FlareSignal Agentic Access
  operation_count: 163
  slug: flaresignal-io-agentic-access
  summary_line: 163 operations · 3 acting
api_count: 1
apis:
- baseURL: https://flaresignal.io/
  baseurl_source: declared
  description: Machine API providing access to FlareSignal capabilities
  name: FlareSignal Machine API
  slug: flaresignal-machine-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/flaresignal-io/agentic-access/flaresignal-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flaresignal-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/flaresignal-io/rules/flaresignal-io-rules.yml
  title: ''
  type: Spectral
  url: rules/flaresignal-io-rules.yml
- group: design
  href: https://artifacts.apis.io/flaresignal-io/json-ld/flaresignal-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flaresignal-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/flaresignal-io/vocabulary/flaresignal-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flaresignal-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/flaresignal-io/data-model/flaresignal-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flaresignal-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/flaresignal-io/conventions/flaresignal-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/flaresignal-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/flaresignal-io/conventions/flaresignal-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flaresignal-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/flaresignal-io/errors/flaresignal-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flaresignal-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flaresignal-io/conformance/flaresignal-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flaresignal-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flaresignal-io/llms/flaresignal-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flaresignal-io-llms.txt
- group: other
  href: https://artifacts.apis.io/flaresignal-io/a2a/flaresignal-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/flaresignal-io-a2a.yml
- group: other
  href: https://artifacts.apis.io/flaresignal-io/hosts/flaresignal-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flaresignal-io-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://flaresignal.io/support/
- group: start
  title: ''
  type: Login
  url: https://flaresignal.io/login/
- group: auth
  href: https://artifacts.apis.io/flaresignal-io/security/flaresignal-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flaresignal-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flaresignal.io/
created: '2026-11-08'
description: FlareSignal provides a real‑time intelligence platform that aggregates and visualises live on‑chain data for the Flare network and its assets (FLR, SGB, FXRP, etc.). The service offers dashboards, API endpoints and analytics to monitor price, validator activity, token supply, and other ecosystem metrics, enabling developers and traders to build data‑driven applications.
json_schemas:
- name: MachineResponse
  property_count: 11
  slug: flaresignal-io-machine-response
jsonld:
- class_count: 16
  name: Flaresignal Io Context
  property_count: 106
  slug: flaresignal-io-context
layout: provider
modified: '2026-11-08'
name: FlareSignal
nav: Providers
network: true
overview: 'FlareSignal is listed with 1 API on the [APIs.io](https://apis.io/) network: Machine API. Tagged areas include Intelligence, Blockchain, Market Data, Wallet Alerts, and XRPFi.


  The FlareSignal catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FlareSignal''s developer surface includes support and 15 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: FlareSignal API Rules
  rule_count: 44
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 4
  slug: flaresignal-io-rules
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.28
      facet: regulatory
      mean: 20.6
      score: 5.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.57
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.2
    catalog_earned_first_party: 0.0
    catalog_gap: 57.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 57.5
    developer_ergonomics: 2.3
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.6
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/flaresignal-io/flaresignal-io-2026-12-08T205807.png
security:
- kind: domain-security
  name: FlareSignal Domain Security
  slug: flaresignal-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: flaresignal-io
tags:
- Intelligence
- Blockchain
- Market Data
- Wallet Alerts
- XRPFi
website: https://flaresignal.io/
---
