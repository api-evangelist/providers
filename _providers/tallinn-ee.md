---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Tallinn Agentic Access
  operation_count: 1
  slug: tallinn-ee-agentic-access
  summary_line: 1 operation
api_count: 2
apis:
- baseURL: https://avaandmed.tallinn.ee/avaandmed/api
  baseurl_source: declared
  description: The Data API from Tallinn — 1 operation(s) for data.
  name: Tallinn Data API
  slug: tallinn-ee-data-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/tallinn-ee/capabilities/tallinn-ee-capability-edges.yml
  title: Tallinn Business Capability Map
  type: CapabilityMap
  url: capabilities/tallinn-ee-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tallinn-ee/agentic-access/tallinn-ee-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tallinn-ee-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/tallinn-ee/rate-limits/tallinn-ee-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tallinn-ee-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/tallinn-ee/rules/tallinn-ee-rules.yml
  title: ''
  type: Spectral
  url: rules/tallinn-ee-rules.yml
- group: design
  href: https://artifacts.apis.io/tallinn-ee/json-ld/tallinn-ee-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tallinn-ee-context.jsonld
- group: design
  href: https://artifacts.apis.io/tallinn-ee/vocabulary/tallinn-ee-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tallinn-ee-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tallinn-ee/data-model/tallinn-ee-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tallinn-ee-data-model.yml
- group: design
  href: https://artifacts.apis.io/tallinn-ee/errors/tallinn-ee-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tallinn-ee-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tallinn-ee/conformance/tallinn-ee-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tallinn-ee-conformance.yml
- group: other
  href: https://artifacts.apis.io/tallinn-ee/hosts/tallinn-ee-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tallinn-ee-hosts.yml
- group: other
  href: https://artifacts.apis.io/tallinn-ee/vendors/tallinn-ee-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tallinn-ee-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tallinn-ee/security/tallinn-ee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tallinn-ee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tallinn.ee
- group: docs
  title: ''
  type: Documentation
  url: https://avaandmed.tallinn.ee/
- group: other
  title: ''
  type: DesignSystem
  url: https://design.tallinn.ee/
created: '2026-11-10'
description: The City of Tallinn (Tallinna linn), capital of Estonia, publishes municipal open data through the Avaandmed API at avaandmed.tallinn.ee, a universal read-only GET /data/ query endpoint over city datasets that are documented on the Estonian Open Data Portal, plus a public city design system at design.tallinn.ee.
jsonld:
- class_count: 2
  name: Tallinn Ee Context
  property_count: 4
  slug: tallinn-ee-context
layout: provider
modified: '2026-11-10'
name: Tallinn
nav: Providers
network: true
overview: 'Tallinn publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 1 API: Data API. Tagged areas include Government, Municipal, Open Data, Estonia, and Smart City.


  The Tallinn catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tallinn''s developer surface includes documentation and 14 more developer resources.'
random_paper: 1
rate_limits:
- limit_count: 2
  name: Tallinn Rate Limits
  slug: tallinn-ee-rate-limits
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Tallinn API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: tallinn-ee-rules
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 13.3
      score: 6.9
      weight: 0.15
    base: 27.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.16
  coverage:
    artifact_dirs: 18
    catalog_earned: 53.8
    catalog_earned_first_party: 8.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 55.6
    developer_ergonomics: 9.3
    discoverability: 62.5
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - estonia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Tallinn Domain Security
  slug: tallinn-ee-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tallinn-ee
tags:
- Government
- Municipal
- Open Data
- Estonia
- Smart City
- Public Sector
website: https://www.tallinn.ee
---
