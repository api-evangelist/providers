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
- description: Public API documentation host for GXS Bank, providing information on services and integration.
  name: GXS API
  slug: gxs-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/gxs-com/llms/gxs-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gxs-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/gxs-com/well-known/gxs-com-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gxs-com-help-security.txt
- group: agent
  href: https://artifacts.apis.io/gxs-com/well-known/gxs-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gxs-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gxs-com/hosts/gxs-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gxs-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gxs-com/vendors/gxs-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gxs-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gxs.com.sg/terms-of-use
- group: auth
  title: ''
  type: Security
  url: https://www.gxs.com.sg/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.gxs.com.sg/media
- group: other
  title: ''
  type: Leadership
  url: https://www.gxs.com.sg/leadership
- group: company
  title: ''
  type: Blog
  url: https://www.gxs.com.sg/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.gxs.com.sg/GXS_Invest/Auto-Invest/How_many_Auto-Invest_schedules_can_I_setup%3F
- group: docs
  title: ''
  type: Documentation
  url: https://help.gxs.com.sg/
- group: auth
  href: https://artifacts.apis.io/gxs-com/security/gxs-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gxs-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gxs.com.sg
created: '2026-12-13'
description: GXS Bank Pte. Ltd. is a Singapore‑based digital bank owned by Grab and Singtel, offering everyday consumers and small businesses daily interest on deposits, instant cashback, flexible loan products, and a range of savings and investment options. The bank aims to make banking simpler, more accessible, and better integrated with digital lifestyles, leveraging modern fintech solutions to provide transparent pricing, quick account opening, and innovative financial services across the region.
image: https://cdn.prod.website-files.com/6361d54daaadd91c364a9c51/6aa36a67738e9b15c0fe2f40_Open%20Graph%20Image-02%201.png
layout: provider
modified: '2026-12-13'
name: GXS Bank
nav: Providers
network: true
overview: 'GXS Bank is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Banking, Fintech, Digital Bank, Singapore, and Grab.


  GXS Bank''s developer surface includes engineering blog, getting-started guide, documentation, and 11 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.42
      facet: regulatory
      mean: 20.4
      score: 10.9
      weight: 0.15
    base: 15.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.03
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 78.6
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 10.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: GXS Bank Domain Security
  slug: gxs-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gxs-com
tags:
- Banking
- Fintech
- Digital Bank
- Singapore
- Grab
- Singtel
website: https://www.gxs.com.sg
---
