---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Plant Guide Agentic Access
  operation_count: 15
  slug: plantguide-ae-agentic-access
  summary_line: 15 operations
api_count: 1
apis:
- baseURL: https://plantguide.ae
  baseurl_source: declared
  description: The Dubai gardening API from Plant Guide — 15 operation(s) for dubai gardening.
  name: Plant Guide Dubai gardening API
  slug: plantguide-ae-dubai-gardening-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/plantguide-ae/agentic-access/plantguide-ae-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/plantguide-ae-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/plantguide-ae/plans/plantguide-ae-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plantguide-ae-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/plantguide-ae/rules/plantguide-ae-rules.yml
  title: ''
  type: Spectral
  url: rules/plantguide-ae-rules.yml
- group: design
  href: https://artifacts.apis.io/plantguide-ae/json-ld/plantguide-ae-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/plantguide-ae-context.jsonld
- group: design
  href: https://artifacts.apis.io/plantguide-ae/vocabulary/plantguide-ae-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/plantguide-ae-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/plantguide-ae/data-model/plantguide-ae-data-model.yml
  title: ''
  type: DataModel
  url: data-model/plantguide-ae-data-model.yml
- group: design
  href: https://artifacts.apis.io/plantguide-ae/errors/plantguide-ae-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/plantguide-ae-problem-types.yml
- group: design
  href: https://artifacts.apis.io/plantguide-ae/conformance/plantguide-ae-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plantguide-ae-conformance.yml
- group: agent
  href: https://artifacts.apis.io/plantguide-ae/llms/plantguide-ae-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plantguide-ae-llms.txt
- group: agent
  href: https://artifacts.apis.io/plantguide-ae/well-known/plantguide-ae-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/plantguide-ae-well-known.yml
- group: other
  href: https://artifacts.apis.io/plantguide-ae/hosts/plantguide-ae-hosts.yml
  title: ''
  type: Hosts
  url: hosts/plantguide-ae-hosts.yml
- group: other
  href: https://artifacts.apis.io/plantguide-ae/vendors/plantguide-ae-vendors.yml
  title: ''
  type: Vendors
  url: vendors/plantguide-ae-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://plantguide.ae/guides
- group: docs
  title: ''
  type: APIReference
  url: https://plantguide.ae/llms.txt
- group: auth
  href: https://artifacts.apis.io/plantguide-ae/security/plantguide-ae-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plantguide-ae-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plantguide.ae/
created: '2026-11-21'
description: Garden & pool care in Dubai offering garden care packages from AED 500/month, including pool services, free 3D planner, designer, and build services for irrigation, lighting, lawns and planting. Plant Guide provides comprehensive garden and pool maintenance solutions for residential and commercial clients in the UAE, focusing on sustainable landscaping and water-efficient designs.
image: https://plantguide.ae/opengraph-image?88473ddadd59cb04
jsonld:
- class_count: 1
  name: Plantguide Ae Context
  property_count: 1
  slug: plantguide-ae-context
layout: provider
modified: '2026-11-21'
name: Plant Guide
nav: Providers
network: true
overview: 'Plant Guide publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Dubai gardening API. Tagged areas include Gardening, Landscaping, Pool Care, United Arab Emirates, and Sustainable.


  The Plant Guide catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Plant Guide''s developer surface includes documentation, API reference, and 14 more developer resources.'
plans:
- name: Plant Guide Plans Pricing
  plan_count: 5
  slug: plantguide-ae-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Plant Guide API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: plantguide-ae-rules
score:
  band: thin
  composite: 31.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.58
      facet: regulatory
      mean: 15.1
      score: 4.6
      weight: 0.15
    base: 33.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.94
  coverage:
    artifact_dirs: 18
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 56.5
    developer_ergonomics: 16.3
    discoverability: 83.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Plant Guide Domain Security
  slug: plantguide-ae-domain-security
  summary_line: TLSv1.3
slug: plantguide-ae
tags:
- Gardening
- Landscaping
- Pool Care
- United Arab Emirates
- Sustainable
website: https://plantguide.ae/
---
