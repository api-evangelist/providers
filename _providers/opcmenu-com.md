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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: 独行录 Agentic Access
  operation_count: 21
  slug: opcmenu-com-agentic-access
  summary_line: 21 operations
api_count: 1
apis:
- baseURL: https://api.opcmenu.com
  baseurl_source: declared
  description: 人才目录：按职业找人（机判职业闭集，chip 按人数下发，无需鉴权）
  name: 独行录 人才 API
  slug: opcmenu-com-default-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/opcmenu-com/agentic-access/opcmenu-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/opcmenu-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/opcmenu-com/rules/opcmenu-com-rules.yml
  title: ''
  type: Spectral
  url: rules/opcmenu-com-rules.yml
- group: design
  href: https://artifacts.apis.io/opcmenu-com/json-ld/opcmenu-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/opcmenu-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/opcmenu-com/vocabulary/opcmenu-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/opcmenu-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/opcmenu-com/data-model/opcmenu-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/opcmenu-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/opcmenu-com/errors/opcmenu-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/opcmenu-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/opcmenu-com/conformance/opcmenu-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opcmenu-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/opcmenu-com/llms/opcmenu-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opcmenu-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/opcmenu-com/well-known/opcmenu-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opcmenu-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/opcmenu-com/hosts/opcmenu-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/opcmenu-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://opcmenu.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opcmenu.com/privacy
- group: auth
  href: https://artifacts.apis.io/opcmenu-com/security/opcmenu-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opcmenu-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opcmenu.com/
created: '2026-11-19'
description: 'opcmenu-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
json_schemas:
- name: ParkCard
  property_count: 15
  slug: opcmenu-com-park-card
- name: PersonHit
  property_count: 10
  slug: opcmenu-com-person-hit
- name: ProjectCard
  property_count: 5
  slug: opcmenu-com-project-card
- name: ServiceProductCard
  property_count: 12
  slug: opcmenu-com-service-product-card
- name: SignupActivityCard
  property_count: 16
  slug: opcmenu-com-signup-activity-card
- name: SignupActivityDetail
  property_count: 28
  slug: opcmenu-com-signup-activity-detail
jsonld:
- class_count: 29
  name: Opcmenu Com Context
  property_count: 101
  slug: opcmenu-com-context
layout: provider
modified: '2026-11-19'
name: 独行录
nav: Providers
network: true
overview: '独行录 publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: 人才 API. Tagged areas include Company.


  The 独行录 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: 独行录 API Rules
  rule_count: 53
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 6
  slug: opcmenu-com-rules
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 32.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.62
  coverage:
    artifact_dirs: 18
    catalog_earned: 50.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 64.9
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.6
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
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: 独行录 Domain Security
  slug: opcmenu-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: opcmenu-com
tags:
- Company
website: https://opcmenu.com/
---
