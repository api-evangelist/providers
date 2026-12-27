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
    agent_skills: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: NutriGraphAPI Agentic Access
  operation_count: 2
  slug: nutrigraphapi-com-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://api.nutrigraphapi.com/v1
  baseurl_source: declared
  description: Search products by name, or fetch one by barcode.
  name: NutriGraphAPI Products API
  slug: nutrigraphapi-com-products-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/nutrigraphapi-com/capabilities/nutrigraphapi-com-capability-edges.yml
  title: NutriGraphAPI Business Capability Map
  type: CapabilityMap
  url: capabilities/nutrigraphapi-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/nutrigraphapi-com/data-model/nutrigraphapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nutrigraphapi-com-data-model.yml
- group: agent
  href: https://artifacts.apis.io/nutrigraphapi-com/agentic-access/nutrigraphapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nutrigraphapi-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/nutrigraphapi-com/rules/nutrigraphapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/nutrigraphapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/nutrigraphapi-com/vocabulary/nutrigraphapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nutrigraphapi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nutrigraphapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nutrigraphapi-com/errors/nutrigraphapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nutrigraphapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nutrigraphapi-com/conformance/nutrigraphapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nutrigraphapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nutrigraphapi-com/llms/nutrigraphapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nutrigraphapi-com-llms.txt
- group: other
  href: https://artifacts.apis.io/nutrigraphapi-com/hosts/nutrigraphapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nutrigraphapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nutrigraphapi-com/vendors/nutrigraphapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nutrigraphapi-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NutriGraphAPI
- group: auth
  href: https://artifacts.apis.io/nutrigraphapi-com/security/nutrigraphapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nutrigraphapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nutrigraphapi.com
- group: docs
  title: ''
  type: Documentation
  url: https://nutrigraphapi.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://nutrigraphapi.com/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nutrigraphapi.com/nutrigraphapi-legal.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nutrigraphapi.com/nutrigraphapi-legal.html
created: '2026-12-04'
description: 'NutriGraphAPI provides a comprehensive food intelligence API covering over 6 million UPC-indexed packaged products. It offers two data layers: a scraped layer sourced directly from manufacturer sites and Amazon, and an AI‑analysed layer that enriches the raw data with real‑world certifications, per‑ingredient allergen trees, clean‑label fields, religious compliance indicators, and sustainability scores such as Nova, Eco, and Nutri. The API delivers detailed nutrition, allergen, ingredient, and sustainability information in sub‑150 ms responses, with free‑tier access and paid plans for higher volume.'
image: https://www.nutrigraphapi.com/og-image.png
json_schemas:
- name: LookupResponse
  property_count: 0
  slug: nutrigraphapi-com-lookup-response
- name: SearchResponse
  property_count: 0
  slug: nutrigraphapi-com-search-response
layout: provider
modified: '2026-12-04'
name: NutriGraphAPI
nav: Providers
network: true
overview: 'NutriGraphAPI publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Products API. Tagged areas include Food API, Nutrition Data, Allergen Data, Product Labels, and Sustainability.


  The NutriGraphAPI catalog on APIs.io includes 1 Spectral governance ruleset.


  NutriGraphAPI''s developer surface includes documentation, API reference, and 16 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: NutriGraphAPI API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: nutrigraphapi-com-rules
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 34.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.38
  coverage:
    artifact_dirs: 18
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 64.7
    developer_ergonomics: 22.6
    discoverability: 73.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: NutriGraphAPI Domain Security
  slug: nutrigraphapi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: search
  slug: nutrigraphapi-com-search
  url: https://artifacts.apis.io/nutrigraphapi-com/skills/nutrigraphapi-com-search.md
slug: nutrigraphapi-com
tags:
- Food API
- Nutrition Data
- Allergen Data
- Product Labels
- Sustainability
- Quality Scores
- CPG Analytics
website: https://nutrigraphapi.com
---
