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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 28.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: SavePropTax Agentic Access
  operation_count: 4
  slug: saveproptax-com-agentic-access
  summary_line: 4 operations · 3 acting
api_count: 1
apis:
- baseURL: https://saveproptax.com
  baseurl_source: declared
  description: The Agent API from SavePropTax — 4 operation(s) for agent.
  name: SavePropTax Agent API
  slug: saveproptax-com-agent-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/saveproptax-com/agentic-access/saveproptax-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/saveproptax-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/saveproptax-com/plans/saveproptax-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/saveproptax-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/saveproptax-com/rules/saveproptax-com-rules.yml
  title: ''
  type: Spectral
  url: rules/saveproptax-com-rules.yml
- group: design
  href: https://artifacts.apis.io/saveproptax-com/json-ld/saveproptax-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/saveproptax-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/saveproptax-com/vocabulary/saveproptax-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/saveproptax-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/saveproptax-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/saveproptax-com/data-model/saveproptax-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/saveproptax-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/saveproptax-com/errors/saveproptax-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/saveproptax-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/saveproptax-com/conformance/saveproptax-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/saveproptax-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/saveproptax-com/llms/saveproptax-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/saveproptax-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/saveproptax-com/well-known/saveproptax-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/saveproptax-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/saveproptax-com/hosts/saveproptax-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/saveproptax-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/saveproptax-com/vendors/saveproptax-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/saveproptax-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://saveproptax.com/pricing.html
- group: auth
  href: https://artifacts.apis.io/saveproptax-com/security/saveproptax-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saveproptax-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://saveproptax.com/
created: '2026-11-23'
description: SavePropTax, operated by Madrone Technologies, Inc., offers a software service that helps California homeowners lower their property tax when their home’s assessed value drops. By pulling public parcel data and comparable sales, the service prepares a review request for the county assessor, charging $29 only if a filing is made. The team emphasizes fairness, transparency, and a free initial check, serving 18 California counties.
jsonld:
- class_count: 2
  name: Saveproptax Com Context
  property_count: 4
  slug: saveproptax-com-context
layout: provider
modified: '2026-11-23'
name: SavePropTax
nav: Providers
network: true
overview: 'SavePropTax publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Agent API. Tagged areas include Property Tax, Real Estate, California, Software-as-a-Service, and Homeowners.


  The SavePropTax catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SavePropTax''s developer surface includes pricing and 15 more developer resources.'
plans:
- name: SavePropTax Plans Pricing
  plan_count: 1
  slug: saveproptax-com-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: SavePropTax API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: saveproptax-com-rules
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.87
  coverage:
    artifact_dirs: 19
    catalog_earned: 48.8
    catalog_earned_first_party: 8.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 57.7
    developer_ergonomics: 1.7
    discoverability: 71.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: SavePropTax Domain Security
  slug: saveproptax-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: saveproptax-com-file-property-tax
  slug: saveproptax-com-file-property-tax
  url: https://artifacts.apis.io/saveproptax-com/skills/saveproptax-com-file-property-tax.md
slug: saveproptax-com
tags:
- Property Tax
- Real Estate
- California
- Software-as-a-Service
- Homeowners
website: https://saveproptax.com/
---
