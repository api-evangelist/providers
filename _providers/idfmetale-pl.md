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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 4.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/idfmetale-pl/security/idfmetale-pl-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/idfmetale-pl-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/idfmetale-pl/llms/idfmetale-pl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/idfmetale-pl-llms.txt
- group: auth
  href: https://artifacts.apis.io/idfmetale-pl/well-known/idfmetale-pl-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/idfmetale-pl-security.txt
- group: agent
  href: https://artifacts.apis.io/idfmetale-pl/well-known/idfmetale-pl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/idfmetale-pl-well-known.yml
- group: other
  href: https://artifacts.apis.io/idfmetale-pl/hosts/idfmetale-pl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/idfmetale-pl-hosts.yml
- group: other
  href: https://artifacts.apis.io/idfmetale-pl/vendors/idfmetale-pl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/idfmetale-pl-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://idfmetale.pl/pl/blog
- group: auth
  href: https://artifacts.apis.io/idfmetale-pl/security/idfmetale-pl-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/idfmetale-pl-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/idfmetale-pl/security/idfmetale-pl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/idfmetale-pl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://idfmetale.pl/
coverage:
  checked: '2026-11-12'
  detail: No public API documentation or machine‑readable contract discovered.
  evidence:
  - status: 404
    url: https://idfmetale.pl/docs
  reason: no-developer-program
  state: none
created: '2026-11-12'
description: IDF Metale is a Polish company offering physical gold and silver investment products, backed by LBMA-certified minting, guaranteed buyback, insured delivery, and a network of branches in Katowice, Warsaw, and Krakow. With over 21 years on the market, they provide secure precious metal investments for individuals and institutions.
image: https://idfmetale.pl/opengraph-image.jpg?opengraph-image.080vp6attueur.jpg
layout: provider
modified: '2026-11-12'
name: IDF Metale
nav: Providers
network: true
overview: 'IDF Metale is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Investment, Precious Metals, and Poland.


  IDF Metale''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 8.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.2
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - poland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/idfmetale-pl/idfmetale-pl-2026-12-08T215848.png
security:
- kind: domain-security
  name: IDF Metale Domain Security
  slug: idfmetale-pl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: IDF Metale Vulnerability Disclosure
  slug: idfmetale-pl-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: idfmetale-pl
tags:
- Company
- Finance
- Investment
- Precious Metals
- Poland
website: https://idfmetale.pl/
---
