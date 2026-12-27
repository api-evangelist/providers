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
api_count: 1
apis:
- description: BBI Solutions provides APIs for product data and ordering as described in their developer resources.
  name: BBI Solutions API
  slug: bbi-solutions-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/bbisolutions/well-known/bbisolutions-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bbisolutions-well-known.yml
- group: other
  href: https://artifacts.apis.io/bbisolutions/hosts/bbisolutions-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bbisolutions-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bbisolutions.com/terms-policies-notices/
- group: operate
  title: ''
  type: Support
  url: https://bbisolutions.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bbisolutions.com/privacy-notice
- group: company
  title: ''
  type: Newsroom
  url: https://bbisolutions.com/insights/news/
- group: auth
  href: https://artifacts.apis.io/bbisolutions/security/bbisolutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bbisolutions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bbisolutions.com
coverage:
  checked: '2026-12-10'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on any discovered host.
  evidence:
  - status: 0
    url: https://api.bbisolutions.com/openapi.json
  - status: 404
    url: https://shop.bbisolutions.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-10'
description: BBI Solutions is a UK‑based life‑science reagents company with 70 years of experience providing native and recombinant proteins, antibodies and assay kits for IVD and research. Their mission is to enable scientists to translate ideas into reliable, life‑saving advances by delivering high‑quality, validated products and customized services. The company operates from Crumlin, Wales, and serves global biotech and pharmaceutical customers.
layout: provider
modified: '2026-12-10'
name: Bbisolutions
nav: Providers
network: true
overview: 'Bbisolutions is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Reagents, Antibody Development, In Vitro Diagnostics, Life Sciences, and Custom Manufacturing.


  Bbisolutions'' developer surface includes support and 7 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 12.1
      score: 11.3
      weight: 0.15
    base: 9.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.76
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 9.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bbisolutions Domain Security
  slug: bbisolutions-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bbisolutions
tags:
- Reagents
- Antibody Development
- In Vitro Diagnostics
- Life Sciences
- Custom Manufacturing
- Gold Conjugation
website: https://bbisolutions.com
---
