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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Store API reference page (no public contract discovered)
  name: Store API
  slug: store-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/ac-milan/llms/ac-milan-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ac-milan-llms.txt
- group: agent
  href: https://artifacts.apis.io/ac-milan/well-known/ac-milan-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ac-milan-well-known.yml
- group: other
  href: https://artifacts.apis.io/ac-milan/hosts/ac-milan-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ac-milan-hosts.yml
- group: other
  href: https://artifacts.apis.io/ac-milan/vendors/ac-milan-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ac-milan-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.acmilan.com/it/note-legali-e-utilizzo
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.acmilan.com/it/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.acmilan.com/it/news/articoli/ultime
- group: start
  title: ''
  type: Login
  url: https://identity.acmilan.com/s/login/ForgotPassword?expid=enchatbot&language=en_US
- group: other
  title: ''
  type: Leadership
  url: https://www.acmilan.com/en/club/management
- group: docs
  title: ''
  type: Documentation
  url: https://help.acmilan.com/
- group: auth
  href: https://artifacts.apis.io/ac-milan/security/ac-milan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ac-milan-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://acmilan.com
coverage:
  checked: '2026-12-08'
  detail: Store API docs are rendered via JavaScript and no machine‑readable spec was found.
  evidence:
  - status: 404
    url: https://store.acmilan.com/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-08'
description: AC Milan is a professional football club based in Milan, Italy, competing in Serie A. The club’s official website provides news, match highlights, player profiles, ticketing information, and a store for merchandise. It showcases recent season updates, video highlights, and official statements, reflecting a vibrant online presence for fans and stakeholders.
layout: provider
modified: '2026-12-08'
name: Ac Milan
nav: Providers
network: true
overview: 'Ac Milan is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sports, Football, Italy, and Serie A.


  Ac Milan''s developer surface includes documentation and 11 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 13.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.01
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  previous_composite: 14.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ac-milan/ac-milan-2026-12-08T090839.png
security:
- kind: domain-security
  name: Ac Milan Domain Security
  slug: ac-milan-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ac-milan
tags:
- Company
- Sports
- Football
- Italy
- Serie A
website: https://acmilan.com
---
