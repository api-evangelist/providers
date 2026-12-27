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
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'imho.run API as documented publicly: 7 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: imho.run API
  slug: imho-run-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/imho-run/capabilities/imho-run-capability-edges.yml
  title: imho.run Business Capability Map
  type: CapabilityMap
  url: capabilities/imho-run-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/imho-run/rules/imho-run-rules.yml
  title: ''
  type: Spectral
  url: rules/imho-run-rules.yml
- group: design
  href: https://artifacts.apis.io/imho-run/json-ld/imho-run-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/imho-run-context.jsonld
- group: design
  href: https://artifacts.apis.io/imho-run/vocabulary/imho-run-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/imho-run-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/imho-run/data-model/imho-run-data-model.yml
  title: ''
  type: DataModel
  url: data-model/imho-run-data-model.yml
- group: design
  href: https://artifacts.apis.io/imho-run/conformance/imho-run-conformance.yml
  title: ''
  type: Conformance
  url: conformance/imho-run-conformance.yml
- group: agent
  href: https://artifacts.apis.io/imho-run/llms/imho-run-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/imho-run-llms.txt
- group: other
  href: https://artifacts.apis.io/imho-run/a2a/imho-run-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/imho-run-a2a.yml
- group: agent
  href: https://artifacts.apis.io/imho-run/well-known/imho-run-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/imho-run-well-known.yml
- group: other
  href: https://artifacts.apis.io/imho-run/hosts/imho-run-hosts.yml
  title: ''
  type: Hosts
  url: hosts/imho-run-hosts.yml
- group: other
  href: https://artifacts.apis.io/imho-run/vendors/imho-run-vendors.yml
  title: ''
  type: Vendors
  url: vendors/imho-run-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://imho.run/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://imho.run/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://imho.run/developers
- group: auth
  href: https://artifacts.apis.io/imho-run/security/imho-run-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imho-run-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://imho.run/
coverage:
  checked: '2026-11-12'
  detail: The main website renders its content via JavaScript, preventing machine‑readable extraction of an API contract.
  evidence:
  - status: 200
    url: https://imho.run/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-12'
description: imho.run provides a free, ad‑free Steam game recommendation service. It lets users anchor favorite titles, swipe through personalized cards, and sign in with Steam to receive curated suggestions based on their library. The platform emphasizes privacy, no sponsorships, and aims to help gamers discover new experiences without cost.
image: https://imho.run/en/opengraph-image?0ff0ed69828feac6
json_schemas:
- name: GetApiAgentGameFactsResponse
  property_count: 8
  slug: imho-run-get-api-agent-game-facts-response
- name: GetApiAgentGamesLikeResponse
  property_count: 9
  slug: imho-run-get-api-agent-games-like-response
- name: GetApiAgentRecommendResponse
  property_count: 9
  slug: imho-run-get-api-agent-recommend-response
jsonld:
- class_count: 3
  name: Imho Run Context
  property_count: 13
  slug: imho-run-context
layout: provider
modified: '2026-11-12'
name: imho.run
nav: Providers
network: true
overview: 'imho.run is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Recommendations, Steam, and Free.


  The imho.run catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  imho.run''s developer surface includes API reference and 15 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: imho.run API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: imho-run-rules
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 22.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.28
  coverage:
    artifact_dirs: 20
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 23.3
    developer_ergonomics: 7.0
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.3
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/imho-run/imho-run-2026-12-08T220121.png
security:
- kind: domain-security
  name: imho.run Domain Security
  slug: imho-run-domain-security
  summary_line: TLSv1.3 · HSTS
slug: imho-run
tags:
- Company
- Gaming
- Recommendations
- Steam
- Free
website: https://imho.run/
---
