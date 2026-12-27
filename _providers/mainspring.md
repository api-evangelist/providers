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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Mainspring Wealth Advisors provides a client portal and investment services but does not expose a public machine‑readable API specification.
  name: Mainspring API
  slug: mainspring-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/mainspring/llms/mainspring-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mainspring-llms.txt
- group: agent
  href: https://artifacts.apis.io/mainspring/well-known/mainspring-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mainspring-well-known.yml
- group: other
  href: https://artifacts.apis.io/mainspring/hosts/mainspring-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mainspring-hosts.yml
- group: other
  href: https://artifacts.apis.io/mainspring/vendors/mainspring-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mainspring-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://mainspringwa.com/team/jay-see/
- group: company
  title: ''
  type: Blog
  url: https://mainspringwa.com/blog/
- group: auth
  href: https://artifacts.apis.io/mainspring/security/mainspring-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mainspring-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mainspringwa.com
coverage:
  checked: '2026-12-14'
  detail: Mainspring Wealth Advisors offers client services but does not provide a public API surface.
  evidence:
  - status: 200
    url: https://mainspringwa.com
  reason: tenant-only
  state: none
created: '2026-12-14'
description: Mainspring Wealth Advisors is a registered investment advisory firm based in Washington state, offering wealth management and financial planning services to individuals, families, and business owners. The firm operates under the Raymond James Financial umbrella, providing access to investment products and advisory expertise while complying with FINRA and SIPC regulations. Their website presents detailed information about services, team members, locations, and compliance disclosures.
layout: provider
modified: '2026-12-14'
name: Mainspring Wealth Advisors
nav: Providers
network: true
overview: 'Mainspring Wealth Advisors is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Wealth Management, Financial Services, Investment Advisory, Washington, and Raymond James.


  Mainspring Wealth Advisors'' developer surface includes engineering blog and 7 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 6.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.48
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 62.5
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mainspring Wealth Advisors Domain Security
  slug: mainspring-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mainspring
tags:
- Wealth Management
- Financial Services
- Investment Advisory
- Washington
- Raymond James
website: https://mainspringwa.com
---
