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
    agent_card: flavored
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Parametrix Agentic Access
  operation_count: 5
  slug: parametrix-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://www.parametrix.com/wp-json
  baseurl_source: declared
  description: API for Parametrix services.
  name: Parametrix API
  slug: parametrix-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/parametrix/agentic-access/parametrix-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/parametrix-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/parametrix/rules/parametrix-rules.yml
  title: ''
  type: Spectral
  url: rules/parametrix-rules.yml
- group: design
  href: https://artifacts.apis.io/parametrix/json-ld/parametrix-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/parametrix-context.jsonld
- group: design
  href: https://artifacts.apis.io/parametrix/vocabulary/parametrix-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/parametrix-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/parametrix/data-model/parametrix-data-model.yml
  title: ''
  type: DataModel
  url: data-model/parametrix-data-model.yml
- group: design
  href: https://artifacts.apis.io/parametrix/errors/parametrix-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/parametrix-problem-types.yml
- group: design
  href: https://artifacts.apis.io/parametrix/conformance/parametrix-conformance.yml
  title: ''
  type: Conformance
  url: conformance/parametrix-conformance.yml
- group: agent
  href: https://artifacts.apis.io/parametrix/llms/parametrix-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parametrix-llms.txt
- group: other
  href: https://artifacts.apis.io/parametrix/a2a/parametrix-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/parametrix-a2a.yml
- group: agent
  href: https://artifacts.apis.io/parametrix/well-known/parametrix-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/parametrix-well-known.yml
- group: other
  href: https://artifacts.apis.io/parametrix/hosts/parametrix-hosts.yml
  title: ''
  type: Hosts
  url: hosts/parametrix-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: http://www.parametrix.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.parametrix.com/news/lidia-pilecky-pe-joins-parametrix/
- group: other
  title: ''
  type: Leadership
  url: https://www.parametrix.com/leadership
- group: auth
  href: https://artifacts.apis.io/parametrix/security/parametrix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parametrix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.parametrix.com
created: '2026-12-18'
description: Parametrix is a consulting and engineering firm focused on resilient infrastructure, livable communities, and habitat restoration. They partner with clients to create sustainable, thriving communities, offering services in climate change resiliency, electrical engineering, environmental grants, and more. The company emphasizes employee ownership, inclusion, and forward‑looking projects across the United States.
image: https://www.parametrix.com/wp-content/uploads/2023/06/Idaho-16-credit-Idaho-Airships-edited-scaled.jpg
json_schemas:
- name: Content
  property_count: 8
  slug: parametrix-content
- name: SearchResult
  property_count: 5
  slug: parametrix-search-result
jsonld:
- class_count: 4
  name: Parametrix Context
  property_count: 14
  slug: parametrix-context
layout: provider
modified: '2026-12-18'
name: Parametrix
nav: Providers
network: true
overview: 'Parametrix is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Consulting, Engineering, Sustainability, Climate-Resilience, and Infrastructure.


  The Parametrix catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Parametrix API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: parametrix-rules
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 21.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.45
  coverage:
    artifact_dirs: 19
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 40.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 22.0
    contract_quality: 25.0
    developer_ergonomics: 0.0
    discoverability: 87.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.4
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
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Parametrix Domain Security
  slug: parametrix-domain-security
  summary_line: TLSv1.3 · DMARC
slug: parametrix
tags:
- Consulting
- Engineering
- Sustainability
- Climate-Resilience
- Infrastructure
website: https://www.parametrix.com
---
