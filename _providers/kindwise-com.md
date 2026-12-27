---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
  score: 40.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Kindwise Agentic Access
  operation_count: 8
  slug: kindwise-com-agentic-access
  summary_line: 8 operations · 4 acting
api_count: 1
apis:
- baseURL: https://plant.id
  baseurl_source: declared
  description: The Health Assessment API from Kindwise — 1 operation(s) for health assessment.
  name: Kindwise Health Assessment API
  slug: kindwise-com-health-assessment-api
- baseURL: https://plant.id
  baseurl_source: declared
  description: The Identification API from Kindwise — 3 operation(s) for identification.
  name: Kindwise Identification API
  slug: kindwise-com-identification-api
- baseURL: https://plant.id
  baseurl_source: declared
  description: The Kb API from Kindwise — 2 operation(s) for kb.
  name: Kindwise Kb API
  slug: kindwise-com-kb-api
- baseURL: https://plant.id
  baseurl_source: declared
  description: The Usage Info API from Kindwise — 1 operation(s) for usage info.
  name: Kindwise Usage Info API
  slug: kindwise-com-usage-info-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/kindwise-com/capabilities/kindwise-com-capability-edges.yml
  title: Kindwise Business Capability Map
  type: CapabilityMap
  url: capabilities/kindwise-com-capability-edges.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kindwise.com/
- group: agent
  href: https://artifacts.apis.io/kindwise-com/agentic-access/kindwise-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kindwise-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/kindwise-com/plans/kindwise-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kindwise-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kindwise-com/rules/kindwise-com-rules.yml
  title: ''
  type: Spectral
  url: rules/kindwise-com-rules.yml
- group: design
  href: https://artifacts.apis.io/kindwise-com/json-ld/kindwise-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kindwise-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/kindwise-com/vocabulary/kindwise-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kindwise-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kindwise-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kindwise-com/data-model/kindwise-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kindwise-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/kindwise-com/errors/kindwise-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kindwise-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kindwise-com/conformance/kindwise-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kindwise-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kindwise-com/llms/kindwise-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kindwise-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/kindwise-com/well-known/kindwise-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kindwise-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/kindwise-com/hosts/kindwise-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kindwise-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kindwise-com/vendors/kindwise-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kindwise-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.kindwise.com/tags/security
- group: start
  title: ''
  type: Login
  url: https://admin.kindwise.com/login
- group: auth
  href: https://artifacts.apis.io/kindwise-com/authentication/kindwise-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kindwise-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kindwise-com/security/kindwise-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kindwise-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kindwise.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.kindwise.com/plant-id
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kindwise.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.kindwise.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kindwise.com/terms-and-conditions
created: '2026-11-13'
description: Kindwise, formerly FlowerChecker, provides AI‑powered identification APIs for plants, insects, mushrooms, and crops. Founded in 2014 by three Ph.D. students, the company offers services such as plant.id, plant.health, insect.id, mushroom.id, and crop.health, with free trial credits and custom enterprise plans. Their platform aims to bring nature closer to people through technology, supporting developers with documentation and pricing details.
json_schemas:
- name: Details
  property_count: 11
  slug: kindwise-com-details
- name: Identification
  property_count: 10
  slug: kindwise-com-identification
- name: SearchResults
  property_count: 3
  slug: kindwise-com-search-results
jsonld:
- class_count: 10
  name: Kindwise Com Context
  property_count: 49
  slug: kindwise-com-context
layout: provider
modified: '2026-11-13'
name: Kindwise
nav: Providers
network: true
overview: 'Kindwise publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Health Assessment API, Identification API, Kb API, and 1 more. Tagged areas include Artificial Intelligence, Identification, Plant, Insect, and Mushroom.


  The Kindwise catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kindwise''s developer surface includes documentation, authentication, API reference, pricing, engineering blog, and 19 more developer resources.'
plans:
- name: Kindwise Plans Pricing
  plan_count: 6
  slug: kindwise-com-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Kindwise API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: kindwise-com-rules
score:
  band: developing
  composite: 43.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.91
      facet: regulatory
      mean: 15.1
      score: 21.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.79
  coverage:
    artifact_dirs: 24
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 66.6
    developer_ergonomics: 27.3
    discoverability: 69.6
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kindwise-com/kindwise-com-2026-12-08T222812.png
security:
- kind: authentication
  name: Kindwise Authentication
  slug: kindwise-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Kindwise Domain Security
  slug: kindwise-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
skill_count: 1
skills:
- name: kindwise-com-identify-plant
  slug: kindwise-com-identify-plant
  url: https://artifacts.apis.io/kindwise-com/skills/kindwise-com-identify-plant.md
slug: kindwise-com
tags:
- Artificial Intelligence
- Identification
- Plant
- Insect
- Mushroom
- Agriculture
website: https://kindwise.com/
---
