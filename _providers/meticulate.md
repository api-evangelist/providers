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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 38.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Meticulate Agentic Access
  operation_count: 4
  slug: meticulate-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- baseURL: https://storefront.meticulate.ai
  baseurl_source: declared
  description: The agent_storefront API from Meticulate, for agent_storefront.
  name: Meticulate Agent Storefront API
  slug: meticulate-agent-storefront-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/meticulate/agentic-access/meticulate-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/meticulate-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/meticulate/rules/meticulate-rules.yml
  title: ''
  type: Spectral
  url: rules/meticulate-rules.yml
- group: design
  href: https://artifacts.apis.io/meticulate/json-ld/meticulate-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/meticulate-context.jsonld
- group: design
  href: https://artifacts.apis.io/meticulate/vocabulary/meticulate-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/meticulate-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/meticulate/data-model/meticulate-data-model.yml
  title: ''
  type: DataModel
  url: data-model/meticulate-data-model.yml
- group: design
  href: https://artifacts.apis.io/meticulate/errors/meticulate-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/meticulate-problem-types.yml
- group: design
  href: https://artifacts.apis.io/meticulate/conformance/meticulate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/meticulate-conformance.yml
- group: agent
  href: https://artifacts.apis.io/meticulate/llms/meticulate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meticulate-llms.txt
- group: agent
  href: https://artifacts.apis.io/meticulate/well-known/meticulate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/meticulate-well-known.yml
- group: other
  href: https://artifacts.apis.io/meticulate/hosts/meticulate-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/meticulate-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.meticulate.ai/
- group: auth
  href: https://artifacts.apis.io/meticulate/security/meticulate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meticulate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://meticulate.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://meticulate.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://meticulate.ai/terms
coverage:
  checked: '2026-12-22'
  detail: Docs host returns HTML for the OpenAPI endpoint, providing no machine‑readable contract.
  evidence:
  - status: 200
    url: https://docs.meticulate.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Meticulate provides a platform to map industrial accounts site by site, delivering visibility into known and missing sites, contact signals across 300K+ sites, and syncing data with your CRM. It helps organizations understand their industrial ecosystem, track changes, and enrich their customer data with actionable insights.
image: https://framerusercontent.com/assets/pJUGuiwEdZw8PHeglMndOY6yU8.png
jsonld:
- class_count: 4
  name: Meticulate Context
  property_count: 10
  slug: meticulate-context
layout: provider
modified: '2026-12-21'
name: Meticulate
nav: Providers
network: true
overview: 'Meticulate publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Agent Storefront API. Tagged areas include Company, Industrial, Data, CRM, and Analytics.


  The Meticulate catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Meticulate''s developer surface includes documentation and 14 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Meticulate API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: meticulate-rules
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.64
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.8
    catalog_earned_first_party: 0.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 56.6
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Meticulate Domain Security
  slug: meticulate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: meticulate
tags:
- Company
- Industrial
- Data
- CRM
- Analytics
website: https://meticulate.ai/
---
