---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.3
  scored_at: '2026-12-26'
api_count: 4
apis:
- baseURL: https://chempirical.com/api
  baseurl_source: declared
  description: The Chempirical (Nitramine) API API from Chempirical — 1 operation(s) for chempirical (nitramine) api.
  name: Chempirical Chempirical (Nitramine) API
  slug: chempirical-chempirical-nitramine-api-api
- baseURL: https://chempirical.com/api
  baseurl_source: declared
  description: The Molecule Svg API from Chempirical — 1 operation(s) for molecule svg.
  name: Chempirical Molecule Svg API
  slug: chempirical-molecule-svg-api
- baseURL: https://chempirical.com/api
  baseurl_source: declared
  description: The Molecules API from Chempirical — 1 operation(s) for molecules.
  name: Chempirical Molecules API
  slug: chempirical-molecules-api
- baseURL: https://chempirical.com/api
  baseurl_source: declared
  description: The Reactions API from Chempirical — 2 operation(s) for reactions.
  name: Chempirical Reactions API
  slug: chempirical-reactions-api
artifact_total: 15
common:
- group: operate
  href: https://artifacts.apis.io/chempirical/rate-limits/chempirical-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chempirical-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chempirical/plans/chempirical-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chempirical-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/chempirical/rules/chempirical-rules.yml
  title: ''
  type: Spectral
  url: rules/chempirical-rules.yml
- group: design
  href: https://artifacts.apis.io/chempirical/json-ld/chempirical-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/chempirical-context.jsonld
- group: design
  href: https://artifacts.apis.io/chempirical/vocabulary/chempirical-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chempirical-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/chempirical/data-model/chempirical-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chempirical-data-model.yml
- group: design
  href: https://artifacts.apis.io/chempirical/conventions/chempirical-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chempirical-conventions.yml
- group: design
  href: https://artifacts.apis.io/chempirical/conformance/chempirical-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chempirical-conformance.yml
- group: other
  href: https://artifacts.apis.io/chempirical/hosts/chempirical-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chempirical-hosts.yml
- group: auth
  href: https://artifacts.apis.io/chempirical/security/chempirical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chempirical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chempirical.com
- group: docs
  title: ''
  type: Documentation
  url: https://chempirical.com/api/
- group: company
  title: ''
  type: Blog
  url: https://chempirical.com/blog/
- group: start
  title: ''
  type: Login
  url: https://chempirical.com/auth/login
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://chempirical.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-09'
description: Chempirical (operated as Nitramine per the submission) publishes free tools for chemists and a free, keyless, read-only JSON API at chempirical.com/api covering compounds (names, formula, SMILES/InChI identifiers, molar mass, density, melting and boiling points, Antoine constants, azeotropes), substructure and similarity search, structure SVGs, reactions with participants and reaction scaling. CORS is open; the docs ask for a few requests per second.
image: https://chempirical.com/og-image.png
json_schemas:
- name: GetApiApiidResponse
  property_count: 1
  slug: chempirical-get-api-apiid-response
- name: GetApiMoleculeSvg50782Response
  property_count: 1
  slug: chempirical-get-api-molecule-svg50782-response
- name: GetApiMoleculesMoleculeidResponse
  property_count: 3
  slug: chempirical-get-api-molecules-moleculeid-response
- name: GetApiReactionsHenryNitroaldolResponse
  property_count: 1
  slug: chempirical-get-api-reactions-henry-nitroaldol-response
- name: GetApiReactionsHenryNitroaldolScaleResponse
  property_count: 1
  slug: chempirical-get-api-reactions-henry-nitroaldol-scale-response
- name: PostApiMoleculesMoleculeidResponse
  property_count: 3
  slug: chempirical-post-api-molecules-moleculeid-response
jsonld:
- class_count: 7
  name: Chempirical Context
  property_count: 9
  slug: chempirical-context
layout: provider
modified: '2026-10-09'
name: Chempirical
nav: Providers
network: true
overview: 'Chempirical is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Chempirical (Nitramine) API, Molecule Svg API, Molecules API, and 1 more. Tagged areas include Company, Chemistry, Compounds, Reactions, and Science.


  The Chempirical catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Chempirical''s developer surface includes documentation, engineering blog, and 12 more developer resources.'
plans:
- name: Chempirical Plans Pricing
  plan_count: 1
  slug: chempirical-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 1
  name: Chempirical Rate Limits
  slug: chempirical-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Chempirical API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: chempirical-rules
score:
  band: emerging
  composite: 24.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.8
      facet: regulatory
      mean: 13.3
      score: 8.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.68
  coverage:
    artifact_dirs: 19
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 24.3
    developer_ergonomics: 11.6
    discoverability: 71.4
    operational_transparency: 19.0
  previous_composite: 24.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 5
      marker_coverage: 100.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/chempirical/chempirical-2026-10-11T102859.png
security:
- kind: domain-security
  name: Chempirical Domain Security
  slug: chempirical-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: chempirical
tags:
- Company
- Chemistry
- Compounds
- Reactions
- Science
- Open Data
- JSON:API
website: https://chempirical.com
---
