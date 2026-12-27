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
    error_semantics: verified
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
  score: 27.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: VaultVision Agentic Access
  operation_count: 7
  slug: vaultvision-tech-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://vaultvision.tech
  baseurl_source: declared
  description: Service freshness and protocol coverage
  name: VaultVision Health API
  slug: vaultvision-tech-health-api
- baseURL: https://vaultvision.tech
  baseurl_source: declared
  description: Current model rankings; not recommendations or promises of future performance
  name: VaultVision Rankings API
  slug: vaultvision-tech-rankings-api
- baseURL: https://vaultvision.tech
  baseurl_source: declared
  description: Rule-based changes for research context; not trade instructions
  name: VaultVision Signals API
  slug: vaultvision-tech-signals-api
- baseURL: https://vaultvision.tech
  baseurl_source: declared
  description: Observed vault records with VaultVision research fields
  name: VaultVision Vaults API
  slug: vaultvision-tech-vaults-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/vaultvision-tech/capabilities/vaultvision-tech-capability-edges.yml
  title: VaultVision Business Capability Map
  type: CapabilityMap
  url: capabilities/vaultvision-tech-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/vaultvision-tech/agentic-access/vaultvision-tech-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vaultvision-tech-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/vaultvision-tech/rules/vaultvision-tech-rules.yml
  title: ''
  type: Spectral
  url: rules/vaultvision-tech-rules.yml
- group: design
  href: https://artifacts.apis.io/vaultvision-tech/json-ld/vaultvision-tech-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vaultvision-tech-context.jsonld
- group: design
  href: https://artifacts.apis.io/vaultvision-tech/vocabulary/vaultvision-tech-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vaultvision-tech-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vaultvision-tech/data-model/vaultvision-tech-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vaultvision-tech-data-model.yml
- group: design
  href: https://artifacts.apis.io/vaultvision-tech/conventions/vaultvision-tech-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vaultvision-tech-conventions.yml
- group: design
  href: https://artifacts.apis.io/vaultvision-tech/errors/vaultvision-tech-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vaultvision-tech-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vaultvision-tech/conformance/vaultvision-tech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vaultvision-tech-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vaultvision-tech/llms/vaultvision-tech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vaultvision-tech-llms.txt
- group: other
  href: https://artifacts.apis.io/vaultvision-tech/hosts/vaultvision-tech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vaultvision-tech-hosts.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://vaultvision.tech/developers#agents
- group: auth
  href: https://artifacts.apis.io/vaultvision-tech/security/vaultvision-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vaultvision-tech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vaultvision.tech/
- group: docs
  title: ''
  type: Documentation
  url: https://vaultvision.tech/developers
- group: docs
  title: ''
  type: APIReference
  url: https://vaultvision.tech/openapi.json
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vaultvision.tech/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vaultvision.tech/terms
- group: operate
  title: ''
  type: Support
  url: https://vaultvision.tech/support
- group: company
  title: ''
  type: Blog
  url: https://vaultvision.tech/blog
created: '2026-11-27'
description: VaultVision provides independent analytics and risk intelligence for Hyperliquid vaults. It offers live public evidence, research dashboards, rankings, and risk assessments without custody or execution. Users can explore vault performance, drawdown, TVL, and whale flow through a transparent, data‑driven interface, receiving email updates and free research newsletters.
image: https://vaultvision.tech/og-image.png?v=2
json_schemas:
- name: HealthResponse
  property_count: 4
  slug: vaultvision-tech-health-response
- name: RankingResponse
  property_count: 3
  slug: vaultvision-tech-ranking-response
- name: Signal
  property_count: 11
  slug: vaultvision-tech-signal
- name: VaultCard
  property_count: 34
  slug: vaultvision-tech-vault-card
- name: VaultDetail
  property_count: 40
  slug: vaultvision-tech-vault-detail
jsonld:
- class_count: 12
  name: Vaultvision Tech Context
  property_count: 86
  slug: vaultvision-tech-context
layout: provider
modified: '2026-11-27'
name: VaultVision
nav: Providers
network: true
overview: 'VaultVision publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Health API, Rankings API, Signals API, and 1 more. Tagged areas include Finance, Analytics, Cryptocurrency, DeFi, and Risk Management.


  The VaultVision catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  VaultVision''s developer surface includes getting-started guide, documentation, API reference, support, engineering blog, and 15 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: VaultVision API Rules
  rule_count: 47
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 1
  slug: vaultvision-tech-rules
score:
  band: developing
  composite: 39.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 39.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.77
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 37.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 63.3
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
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
  name: VaultVision Domain Security
  slug: vaultvision-tech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vaultvision-tech
tags:
- Finance
- Analytics
- Cryptocurrency
- DeFi
- Risk Management
website: https://vaultvision.tech/
---
