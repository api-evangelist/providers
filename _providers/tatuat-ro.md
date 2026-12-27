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
    operation_distinctiveness: na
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
  score: 15.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'tatuat.ro API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: tatuat.ro API
  slug: tatuat-ro-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/tatuat-ro/rules/tatuat-ro-rules.yml
  title: ''
  type: Spectral
  url: rules/tatuat-ro-rules.yml
- group: design
  href: https://artifacts.apis.io/tatuat-ro/vocabulary/tatuat-ro-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tatuat-ro-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tatuat-ro/conformance/tatuat-ro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tatuat-ro-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tatuat-ro/llms/tatuat-ro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tatuat-ro-llms.txt
- group: agent
  href: https://artifacts.apis.io/tatuat-ro/well-known/tatuat-ro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tatuat-ro-well-known.yml
- group: other
  href: https://artifacts.apis.io/tatuat-ro/hosts/tatuat-ro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tatuat-ro-hosts.yml
- group: other
  href: https://artifacts.apis.io/tatuat-ro/vendors/tatuat-ro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tatuat-ro-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://tatuat.ro/blog
- group: auth
  href: https://artifacts.apis.io/tatuat-ro/security/tatuat-ro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tatuat-ro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tatuat.ro/
coverage:
  checked: '2026-11-25'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 404
    url: https://api.tatuat.ro/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: tatuat.ro is a Romanian retailer specializing in tattoo equipment and consumables, offering machines, needles, cartridges, inks, after‑care products and body‑piercing supplies. Based in Sibiu, the company serves both professional tattoo artists and hobbyists, providing online ordering, in‑store pickup and nationwide delivery with a focus on quality and customer support.
image: https://oyibpeuxwobirvwoxuft.supabase.co/storage/v1/object/public/product-images/site/tatuat-social-sharing-1200x630.webp
layout: provider
modified: '2026-11-25'
name: tatuat.ro
nav: Providers
network: true
overview: 'tatuat.ro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The tatuat.ro catalog on APIs.io includes 1 Spectral governance ruleset.


  tatuat.ro''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: tatuat.ro API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: tatuat-ro-rules
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 11.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.16
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.8
    catalog_earned_first_party: 0.0
    catalog_gap: 82.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - romania
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: tatuat.ro Domain Security
  slug: tatuat-ro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tatuat-ro
tags:
- Company
website: https://tatuat.ro/
---
