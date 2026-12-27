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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/emotorad/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/emotorad/llms/emotorad-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emotorad-llms.txt
- group: other
  href: https://artifacts.apis.io/emotorad/hosts/emotorad-hosts.yml
  title: ''
  type: Hosts
  url: hosts/emotorad-hosts.yml
- group: other
  href: https://artifacts.apis.io/emotorad/vendors/emotorad-vendors.yml
  title: ''
  type: Vendors
  url: vendors/emotorad-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.emotorad.com/legal/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.emotorad.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.emotorad.com/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.emotorad.com/news
- group: start
  title: ''
  type: Login
  url: https://www.emotorad.com/login
- group: auth
  href: https://artifacts.apis.io/emotorad/security/emotorad-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emotorad-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.emotorad.com
coverage:
  checked: '2026-12-01'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.emotorad.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Emotorad (INKODOP TECHNOLOGIES PRIVATE LIMITED) is an Indian electric‑mobility company founded in 2020 in Pune. It designs, manufactures and sells affordable electric cycles and e‑bikes across India and internationally, operating a gigafactory and a network of over 800 dealerships in 18+ countries. The firm emphasizes in‑house production, clean transportation, and community building, offering a range of models, financing options, and a dedicated service ecosystem.
image: https://cdn.emotorad.com/es/homepage/hero-spain-20260906.webp
layout: provider
modified: '2026-12-01'
name: Emotorad
nav: Providers
network: true
overview: 'Emotorad is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Electric Mobility, E-Bikes, Manufacturing, India, and Startups.


  Emotorad''s developer surface includes support and 10 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.77
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 10.9
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.8
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Emotorad Domain Security
  slug: emotorad-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: emotorad
tags:
- Electric Mobility
- E-Bikes
- Manufacturing
- India
- Startups
website: https://www.emotorad.com
---
