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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: KentekenKompas Agentic Access
  operation_count: 28
  slug: kentekenkompas-nl-agentic-access
  summary_line: 28 operations
api_count: 1
apis:
- baseURL: https://api.kentekenkompas.nl
  baseurl_source: declared
  description: Stable direct answers from the canonical knowledgebundle.
  name: KentekenKompas Answers API
  slug: kentekenkompas-nl-answers-api
- baseURL: https://api.kentekenkompas.nl
  baseurl_source: declared
  description: Machine entrypoints and API identity.
  name: KentekenKompas Discovery API
  slug: kentekenkompas-nl-discovery-api
- baseURL: https://api.kentekenkompas.nl
  baseurl_source: declared
  description: Fail-closed fuel-price source status.
  name: KentekenKompas Fuel API
  slug: kentekenkompas-nl-fuel-api
- baseURL: https://api.kentekenkompas.nl
  baseurl_source: declared
  description: Validated model-level public knowledge.
  name: KentekenKompas Models API
  slug: kentekenkompas-nl-models-api
- baseURL: https://api.kentekenkompas.nl
  baseurl_source: declared
  description: Public source and SOURCE_GROUP records.
  name: KentekenKompas Provenance API
  slug: kentekenkompas-nl-provenance-api
- baseURL: https://api.kentekenkompas.nl
  baseurl_source: declared
  description: Deterministic lexical and intent-aware discovery; no embeddings or AI confidence.
  name: KentekenKompas Search API
  slug: kentekenkompas-nl-search-api
- baseURL: https://api.kentekenkompas.nl
  baseurl_source: declared
  description: Dutch vehicle terminology.
  name: KentekenKompas Terms API
  slug: kentekenkompas-nl-terms-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/kentekenkompas-nl/capabilities/kentekenkompas-nl-capability-edges.yml
  title: KentekenKompas Business Capability Map
  type: CapabilityMap
  url: capabilities/kentekenkompas-nl-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kentekenkompas-nl/agentic-access/kentekenkompas-nl-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kentekenkompas-nl-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/kentekenkompas-nl/rules/kentekenkompas-nl-rules.yml
  title: ''
  type: Spectral
  url: rules/kentekenkompas-nl-rules.yml
- group: design
  href: https://artifacts.apis.io/kentekenkompas-nl/json-ld/kentekenkompas-nl-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kentekenkompas-nl-context.jsonld
- group: design
  href: https://artifacts.apis.io/kentekenkompas-nl/vocabulary/kentekenkompas-nl-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kentekenkompas-nl-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kentekenkompas-nl/data-model/kentekenkompas-nl-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kentekenkompas-nl-data-model.yml
- group: operate
  href: https://artifacts.apis.io/kentekenkompas-nl/changelog/kentekenkompas-nl-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kentekenkompas-nl-changelog.yml
- group: design
  href: https://artifacts.apis.io/kentekenkompas-nl/errors/kentekenkompas-nl-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kentekenkompas-nl-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kentekenkompas-nl/conformance/kentekenkompas-nl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kentekenkompas-nl-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kentekenkompas-nl/llms/kentekenkompas-nl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kentekenkompas-nl-llms.txt
- group: other
  href: https://artifacts.apis.io/kentekenkompas-nl/hosts/kentekenkompas-nl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kentekenkompas-nl-hosts.yml
- group: other
  href: https://artifacts.apis.io/kentekenkompas-nl/vendors/kentekenkompas-nl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kentekenkompas-nl-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kentekenkompas.nl/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://kentekenkompas.nl/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://kentekenkompas.nl/developers/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://kentekenkompas.nl/developers/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://kentekenkompas.nl/developers/api-reference
- group: auth
  href: https://artifacts.apis.io/kentekenkompas-nl/security/kentekenkompas-nl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kentekenkompas-nl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kentekenkompas.nl/
created: '2026-11-13'
description: KentekenKompas provides free vehicle data lookup tools for the Dutch market, offering license‑plate checks, APK status, fuel costs, tax calculations and comparison guides. All data is sourced from public registries and presented without requiring user accounts, ensuring privacy while delivering comprehensive automotive information to consumers and businesses.
image: https://kentekenkompas.nl/images/4-3-web-banner-kentekenkompas.webp
json_schemas:
- name: Comparison
  property_count: 12
  slug: kentekenkompas-nl-comparison
- name: DirectAnswer
  property_count: 12
  slug: kentekenkompas-nl-direct-answer
- name: KnowledgeEnvelope
  property_count: 9
  slug: kentekenkompas-nl-knowledge-envelope
- name: Meta
  property_count: 22
  slug: kentekenkompas-nl-meta
- name: ModelKnowledge
  property_count: 23
  slug: kentekenkompas-nl-model-knowledge
- name: SearchResult
  property_count: 13
  slug: kentekenkompas-nl-search-result
jsonld:
- class_count: 18
  name: Kentekenkompas Nl Context
  property_count: 90
  slug: kentekenkompas-nl-context
layout: provider
modified: '2026-11-13'
name: KentekenKompas
nav: Providers
network: true
overview: 'KentekenKompas publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Answers API, Discovery API, Fuel API, and 4 more. Tagged areas include Company, Automotive, Data, Netherlands, and Vehicles.


  The KentekenKompas catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  KentekenKompas'' developer surface includes changelog, getting-started guide, API reference, and 16 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: KentekenKompas API Rules
  rule_count: 45
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 2
  slug: kentekenkompas-nl-rules
score:
  band: thin
  composite: 37.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 15.1
      score: 9.4
      weight: 0.15
    base: 38.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.55
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 37.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 22.0
    contract_quality: 70.1
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/kentekenkompas-nl/kentekenkompas-nl-2026-12-08T222632.png
security:
- kind: domain-security
  name: KentekenKompas Domain Security
  slug: kentekenkompas-nl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kentekenkompas-nl
tags:
- Company
- Automotive
- Data
- Netherlands
- Vehicles
website: https://kentekenkompas.nl/
---
