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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/telewerken/security/telewerken-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/telewerken-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.telewerken.be/
- group: other
  title: ''
  type: Statistics
  url: https://www.telewerken.be/in-cijfers/telewerken-in-het-buitenland/
- group: other
  title: ''
  type: Government Resource
  url: https://werk.belgie.be/nl/themas/welzijn-op-het-werk/telewerk
- group: other
  title: ''
  type: Federal Public Service
  url: https://fedweb.belgium.be/nl/verlof_afwezigheid_en_werktijd/werktijd/telewerk
description: Telewerken.be is a Belgian information platform dedicated to remote work (telewerken), operated jointly by Vias Institute and the FOD Mobiliteit en Vervoer (Federal Public Service for Mobility and Transport). The platform provides comprehensive resources on Belgian telework legislation, regulations, employer obligations, employee rights, and telework statistics. Belgium's remote work framework is governed by Collective Bargaining Agreement No. 85 (CBA 85) and the Law of 5 March 2017 on feasible and workable work. The platform serves both employers and employees navigating Belgium's structured telework policy landscape.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/telewerken.png
json_schemas:
- name: Belgian Telework Policy
  property_count: 9
  slug: telewerken-policy
jsonld:
- class_count: 3
  name: Telewerken Context
  property_count: 5
  slug: telewerken-context
layout: provider
modified: '2026-05-03'
name: Telewerken
nav: Providers
network: true
overview: 'Telewerken is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Belgium, Government Resource, Policy, Remote Work, and Telework.


  The Telewerken catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Telewerken — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: telewerken-jsonschema-spectral-rules
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 13.3
      score: 5.7
      weight: 0.15
    base: 7.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.83
  coverage:
    artifact_dirs: 7
    catalog_earned: 35.3
    catalog_earned_first_party: 0.0
    catalog_gap: 79.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 9.8
    contract_quality: 7.9
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - belgium
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 6.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/telewerken/telewerken-2026-06-20T195045.png
security:
- kind: domain-security
  name: Telewerken Domain Security
  slug: telewerken-domain-security
  summary_line: TLSv1.3 · DMARC
slug: telewerken
tags:
- Belgium
- Government Resource
- Policy
- Remote Work
- Telework
- Work-Life Balance
website: https://www.telewerken.be/
---
