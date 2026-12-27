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
- description: The US Arctic Research Commission (USARC) is an independent federal agency that advises the President and Congress on domestic and international Arctic research policy. The Commission establishes nati
  name: US Arctic Research Commission
  slug: us-arctic-research-commission
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/us-arctic-research-commission/plans/us-arctic-research-commission-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/us-arctic-research-commission-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/us-arctic-research-commission/rate-limits/us-arctic-research-commission-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/us-arctic-research-commission-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/us-arctic-research-commission/finops/us-arctic-research-commission-finops.yml
  title: ''
  type: FinOps
  url: finops/us-arctic-research-commission-finops.yml
- group: auth
  href: https://artifacts.apis.io/us-arctic-research-commission/security/us-arctic-research-commission-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/us-arctic-research-commission-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/us-arctic-research-commission
created: '2024-11-21'
description: The US Arctic Research Commission is an independent agency that provides recommendations and advice to the President and Congress on Arctic research and policy. The Commission works to promote research that improves our understanding of the Arctic environment and its impact on global climate change, as well as the Arctic's role in national security and economic development. The Commission publishes research goals, working group resources, and policy documents at arctic.gov.
examples:
- key_count: 12
  name: US Arctic Research Commission Research Priority Example
  slug: us-arctic-research-commission-research-priority-example
finops:
- has_sources: false
  method: generated
  name: US Arctic Research Commission Finops
  primary_unit: request
  service_category: API
  slug: us-arctic-research-commission-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/us-arctic-research-commission.png
json_schemas:
- name: Arctic Research Priority
  property_count: 10
  slug: us-arctic-research-commission-research-priority
json_structures:
- name: US Arctic Research Commission Research Priority Structure
  property_count: 0
  slug: us-arctic-research-commission-research-priority-structure
jsonld:
- class_count: 24
  name: Us Arctic Research Commission Context
  property_count: 4
  slug: us-arctic-research-commission-context
layout: provider
modified: '2026-05-03'
name: US Arctic Research Commission
nav: Providers
network: true
overview: 'US Arctic Research Commission is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Arctic Research, Federal Government, Climate Change, Research Policy, and Advisory Commission.


  The US Arctic Research Commission catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
plans:
- name: US Arctic Research Commission Plans Pricing
  plan_count: 3
  slug: us-arctic-research-commission-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 5
  name: US Arctic Research Commission Rate Limits
  slug: us-arctic-research-commission-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: US Arctic Research Commission — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: us-arctic-research-commission-jsonschema-spectral-rules
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.63
      facet: regulatory
      mean: 13.3
      score: 9.1
      weight: 0.15
    base: 18.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.57
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/us-arctic-research-commission/us-arctic-research-commission-2026-06-20T200552.png
security:
- kind: domain-security
  name: US Arctic Research Commission Domain Security
  slug: us-arctic-research-commission-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: us-arctic-research-commission
tags:
- Arctic Research
- Federal Government
- Climate Change
- Research Policy
- Advisory Commission
- Arctic
- Environmental Science
---
