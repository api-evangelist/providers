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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/credit-mutuel-arkea/hosts/credit-mutuel-arkea-hosts.yml
  title: ''
  type: Hosts
  url: hosts/credit-mutuel-arkea-hosts.yml
- group: auth
  href: https://artifacts.apis.io/credit-mutuel-arkea/security/credit-mutuel-arkea-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/credit-mutuel-arkea-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arkea.com/
- group: operate
  title: ''
  type: Support
  url: https://help.arkea.com/
created: '2026-11-24'
description: Crédit Mutuel Arkéa is a French cooperative banking and insurance group (Crédit Mutuel de Bretagne, Crédit Mutuel du Sud-Ouest and subsidiaries), publishing group information at cm-arkea.com and a user assistance site at help.arkea.com. Inferred hosts api.arkea.com and api.cm-arkea.com answered 403 to anonymous GraphQL/MCP discovery paths in pre-flight; no public API documentation or machine-readable contract was found. On 2026-11-04 the group announced it had been the victim of a cyberattack.
image: https://www.cm-arkea.com/arkea/banque/upload/docs/image/png/2026-11/header_victoire_damien_seguin_rdr_2026.png
layout: provider
modified: '2026-11-24'
name: Crédit Mutuel Arkéa
nav: Providers
network: true
overview: 'Crédit Mutuel Arkéa is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Banking, Financial Services, Insurance, and France.


  Crédit Mutuel Arkéa''s developer surface includes support and 3 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.89
      facet: regulatory
      mean: 16.6
      score: 4.0
      weight: 0.15
    base: 5.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.87
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 4.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Crédit Mutuel Arkéa Domain Security
  slug: credit-mutuel-arkea-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: credit-mutuel-arkea
tags:
- Company
- Banking
- Financial Services
- Insurance
- France
- Cooperative Banking
website: https://arkea.com/
---
