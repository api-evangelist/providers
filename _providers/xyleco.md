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
  href: https://artifacts.apis.io/xyleco/hosts/xyleco-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/xyleco-hosts.yml
- group: auth
  href: https://artifacts.apis.io/xyleco/security/xyleco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xyleco-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.xyleco.com/
- group: operate
  title: ''
  type: Support
  url: https://www.xyleco.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.xyleco.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.xyleco.com/privacy-policy
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/xyleco
coverage:
  checked: '2026-12-25'
  detail: Xyleco is a plant-biomass processing company whose Joomla marketing site (www.xyleco.com) links only what-we-do, products, who-we-are, contact and legal pages; no developer, docs or API page exists, api.xyleco.com, developer.xyleco.com and docs.xyleco.com do not resolve, and preflight contract discovery found no OpenAPI, AsyncAPI, GraphQL or MCP surface.
  evidence:
  - status: 200
    url: https://www.xyleco.com/
  - status: 404
    url: https://www.xyleco.com/sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-12-25'
description: Xyleco describes itself as the world's leading expert in using plant biomass as a resource for humanity. Its patented Natural Force technology overcomes cellulosic recalcitrance cleanly and cost-effectively, freeing the sugars in non-food plant biomass, mainly glucose and xylose, so they can be turned into sweeteners, degradable plastics such as PLA, fuels such as ethanol, and chemical feedstocks for industrial and consumer products. The company does not publish a public API, developer portal or documentation.
image: https://www.xyleco.com/images/logos/Xyleco-Logo.svg
layout: provider
modified: '2026-12-25'
name: Xyleco
nav: Providers
network: true
overview: 'Xyleco is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biomass, Biotechnology, Cellulosic Sugars, and Renewable Chemicals.


  Xyleco''s developer surface includes support and 6 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 13.2
      score: 7.2
      weight: 0.15
    base: 9.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.26
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Xyleco Domain Security
  slug: xyleco-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: xyleco
tags:
- Company
- Biomass
- Biotechnology
- Cellulosic Sugars
- Renewable Chemicals
- Bioplastics
- Biofuels
- Sustainability
website: https://www.xyleco.com/
---
