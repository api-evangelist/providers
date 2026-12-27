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
    agentic_commerce: self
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
    operation_distinctiveness: na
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
  score: 21.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SuntekStore Agentic Access
  operation_count: 1
  slug: suntekstore-com-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Catalog of products for AI agents and shopping assistants.
  name: SuntekStore Catalog API
  slug: suntekstore-catalog-api
- baseURL: https://suntekstore.com
  baseurl_source: declared
  description: The Products.json API from SuntekStore — 1 operation(s) for products.json.
  name: SuntekStore Products.json API
  slug: suntekstore-com-products-json-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/suntekstore-com/capabilities/suntekstore-com-capability-edges.yml
  title: SuntekStore Business Capability Map
  type: CapabilityMap
  url: capabilities/suntekstore-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/suntekstore-com/vocabulary/suntekstore-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/suntekstore-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/suntekstore-com/data-model/suntekstore-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/suntekstore-com-data-model.yml
- group: agent
  href: https://artifacts.apis.io/suntekstore-com/agentic-access/suntekstore-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/suntekstore-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/suntekstore-com/rules/suntekstore-com-rules.yml
  title: ''
  type: Spectral
  url: rules/suntekstore-com-rules.yml
- group: design
  href: https://artifacts.apis.io/suntekstore-com/errors/suntekstore-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/suntekstore-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/suntekstore-com/conformance/suntekstore-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/suntekstore-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/suntekstore-com/llms/suntekstore-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/suntekstore-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/suntekstore-com/well-known/suntekstore-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/suntekstore-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/suntekstore-com/hosts/suntekstore-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/suntekstore-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://suntekstore.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://suntekstore.com/privacy/
- group: start
  title: ''
  type: GettingStarted
  url: https://suntekstore.com/guides/bil-what-pool-cue-rack-should-i-get/
- group: docs
  title: ''
  type: APIReference
  url: https://suntekstore.com/guides/
- group: auth
  href: https://artifacts.apis.io/suntekstore-com/security/suntekstore-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/suntekstore-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://suntekstore.com/
created: '2026-11-26'
description: SuntekStore is a US‑based online store operated by SPERO INTERNATIONAL INC, launched in 2026. It offers hard‑to‑find specialty parts and tools for hobbyists and professionals, ships free worldwide, and provides a 30‑day return policy. The catalog includes electronics, mechanical components, and outdoor gear, all sourced from global suppliers and fulfilled from a warehouse in China.
layout: provider
modified: '2026-11-26'
name: SuntekStore
nav: Providers
network: true
overview: 'SuntekStore publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Products.json API, and 1 more. Tagged areas include E-Commerce, Retail, Hardware, Tools, and Parts.


  The SuntekStore catalog on APIs.io includes 1 Spectral governance ruleset.


  SuntekStore''s developer surface includes getting-started guide, API reference, and 14 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: SuntekStore API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: suntekstore-com-rules
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 32.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.65
  coverage:
    artifact_dirs: 17
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 49.3
    developer_ergonomics: 18.6
    discoverability: 69.6
    operational_transparency: 0.0
  previous_composite: 32.7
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
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: SuntekStore Domain Security
  slug: suntekstore-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: suntekstore-com
tags:
- E-Commerce
- Retail
- Hardware
- Tools
- Parts
website: https://suntekstore.com/
---
