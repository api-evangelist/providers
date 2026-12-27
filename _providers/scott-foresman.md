---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Savvas Learning Company (formerly Pearson K12 Learning) is the successor brand to Scott Foresman and over 100 other Pearson K-12 imprints. Savvas provides digital learning platforms, curriculum conten
  name: Savvas Learning Company
  slug: savvas-learning
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/scott-foresman/plans/scott-foresman-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scott-foresman-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/scott-foresman/rate-limits/scott-foresman-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/scott-foresman-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/scott-foresman/finops/scott-foresman-finops.yml
  title: ''
  type: FinOps
  url: finops/scott-foresman-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.savvas.com/company/learn-about-savvas/newsroom
- group: auth
  href: https://artifacts.apis.io/scott-foresman/security/scott-foresman-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scott-foresman-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pearson-scott-foresman
created: '2026-05-02'
description: Scott Foresman was a leading elementary educational publisher for PreK through Grade 6 across all subject areas. Founded in 1896, the company became part of Pearson PLC in 1996. In 2019, Pearson spun off its U.S.-based K-12 courseware business, which was rebranded as Savvas Learning Company in 2020. Scott Foresman's iconic educational content — including the "Dick and Jane" reading series and basal reading programs — now lives under the Savvas Learning brand. No public developer API is currently available.
examples:
- key_count: 13
  name: Scott Foresman Educational Content Example
  slug: scott-foresman-educational-content-example
finops:
- has_sources: false
  method: generated
  name: Scott Foresman Finops
  primary_unit: request
  service_category: API
  slug: scott-foresman-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/scott-foresman.png
json_schemas:
- name: Scott Foresman Educational Content
  property_count: 13
  slug: scott-foresman-educational-content
json_structures:
- name: Scott Foresman Educational Content Structure
  property_count: 0
  slug: scott-foresman-educational-content-structure
jsonld:
- class_count: 0
  name: Scott Foresman Context
  property_count: 11
  slug: scott-foresman-context
layout: provider
modified: '2026-10-06'
name: Scott Foresman
nav: Providers
network: true
overview: 'Scott Foresman is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Publishing, K-12, E-Learning, and Textbooks.


  The Scott Foresman catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Scott Foresman''s developer surface includes engineering blog and 5 more developer resources.'
plans:
- name: Scott Foresman Plans Pricing
  plan_count: 3
  slug: scott-foresman-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 5
  name: Scott Foresman Rate Limits
  slug: scott-foresman-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Scott Foresman — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: scott-foresman-jsonschema-spectral-rules
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.39
      facet: regulatory
      mean: 18.4
      score: 9.1
      weight: 0.15
    base: 18.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.26
  coverage:
    artifact_dirs: 14
    catalog_earned: 54.7
    catalog_earned_first_party: 0.0
    catalog_gap: 60.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 29.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 17.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/scott-foresman/scott-foresman-2026-06-20T193546.png
security:
- kind: domain-security
  name: Scott Foresman Domain Security
  slug: scott-foresman-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scott-foresman
tags:
- Education
- Publishing
- K-12
- E-Learning
- Textbooks
---
