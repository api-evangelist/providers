---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: AfterTom Coordinate Converter Agentic Access
  operation_count: 6
  slug: aftertom-com-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.aftertom.com
  baseurl_source: declared
  description: Converts one point or up to 100 points between coordinate systems identified by EPSG code and WGS84, lists the supported systems, and reports the monthly quota used by a key.
  name: AfterTom Coordinate Converter API
  slug: aftertom-coordinate-converter-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/aftertom-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aftertom-com/conventions/aftertom-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aftertom-com-conventions.yml
- group: agent
  href: https://artifacts.apis.io/aftertom-com/agentic-access/aftertom-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aftertom-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/aftertom-com/rate-limits/aftertom-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aftertom-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aftertom-com/plans/aftertom-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aftertom-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aftertom-com/rules/aftertom-com-rules.yml
  title: ''
  type: Spectral
  url: rules/aftertom-com-rules.yml
- group: design
  href: https://artifacts.apis.io/aftertom-com/json-ld/aftertom-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aftertom-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/aftertom-com/vocabulary/aftertom-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aftertom-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/aftertom-com/data-model/aftertom-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aftertom-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/aftertom-com/errors/aftertom-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/aftertom-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/aftertom-com/errors/aftertom-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aftertom-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aftertom-com/conformance/aftertom-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aftertom-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/aftertom-com/hosts/aftertom-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aftertom-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/aftertom-com/vendors/aftertom-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aftertom-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aftertom-com/authentication/aftertom-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aftertom-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aftertom-com/security/aftertom-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aftertom-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aftertom.com
- group: docs
  title: ''
  type: Documentation
  url: https://aftertom.com/api/en/
- group: docs
  title: ''
  type: APIReference
  url: https://aftertom.com/api/en/
- group: docs
  title: ''
  type: Documentation
  url: https://aftertom.com/guides/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aftertom.com/confidentialite/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aftertom.com/en/terms/
created: '2026-12-16'
description: AfterTom (aftertom.com) is a coordinate conversion site and API that converts points between national and projected coordinate systems (Lambert, UTM, British National Grid, RD New, Gauss-Kruger, RGF93, NAD83, Moroccan Lambert zones) and GPS WGS84 using proj4 and the official national shift grids. The REST API takes one point or a batch in JSON, authenticated with an X-API-Key header, with a free key tier; documentation is published in French and English.
image: https://aftertom.com/og.png
json_schemas:
- name: Conversion
  property_count: 11
  slug: aftertom-com-conversion
- name: System
  property_count: 4
  slug: aftertom-com-system
jsonld:
- class_count: 4
  name: Aftertom Com Context
  property_count: 16
  slug: aftertom-com-context
layout: provider
modified: '2026-12-16'
name: AfterTom Coordinate Converter
nav: Providers
network: true
overview: 'AfterTom Coordinate Converter publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Geospatial, Coordinate Conversion, GIS, and Mapping.


  The AfterTom Coordinate Converter catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AfterTom Coordinate Converter''s developer surface includes authentication, documentation, API reference, and 19 more developer resources.'
plans:
- name: AfterTom Coordinate Converter Plans Pricing
  plan_count: 1
  slug: aftertom-com-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 3
  name: AfterTom Coordinate Converter Rate Limits
  slug: aftertom-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: AfterTom Coordinate Converter API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: aftertom-com-rules
score:
  band: developing
  composite: 41.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.69
  coverage:
    artifact_dirs: 21
    catalog_earned: 79.8
    catalog_earned_first_party: 20.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 64.4
    developer_ergonomics: 29.7
    discoverability: 66.1
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: AfterTom Coordinate Converter Authentication
  slug: aftertom-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: AfterTom Coordinate Converter Domain Security
  slug: aftertom-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: convert-coordinates
  slug: aftertom-com-convert-coordinates
  url: https://artifacts.apis.io/aftertom-com/skills/aftertom-com-convert-coordinates.md
slug: aftertom-com
tags:
- Company
- Geospatial
- Coordinate Conversion
- GIS
- Mapping
- Geodesy
website: https://aftertom.com
---
