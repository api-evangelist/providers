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
- description: Cross‑border money‑transfer API documented on the company website.
  name: Pandaremit API
  slug: pandaremit-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/pandaremit/well-known/pandaremit-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pandaremit-security.txt
- group: auth
  href: https://artifacts.apis.io/pandaremit/well-known/pandaremit-edu-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pandaremit-edu-security.txt
- group: agent
  href: https://artifacts.apis.io/pandaremit/well-known/pandaremit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pandaremit-well-known.yml
- group: other
  href: https://artifacts.apis.io/pandaremit/hosts/pandaremit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pandaremit-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.pandaremit.com/zh/usa/register
- group: auth
  title: ''
  type: Security
  url: https://www.pandaremit.com/zh/security
- group: company
  title: ''
  type: Blog
  url: https://blog.pandaremit.com/
- group: auth
  href: https://artifacts.apis.io/pandaremit/security/pandaremit-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pandaremit-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pandaremit/security/pandaremit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pandaremit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pandaremit.com
coverage:
  checked: '2026-12-18'
  detail: No OpenAPI/AsyncAPI/GraphQL spec found on api.pandaremit.com despite probing common spec endpoints.
  evidence:
  - status: 0
    url: https://api.pandaremit.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: Panda Remit is a Singapore‑based fintech offering cross‑border money‑transfer services. It enables individuals and businesses to send funds internationally at low fees, supporting over 40 countries with real‑time exchange rates. The platform emphasizes security, compliance with local regulations, and partnerships with payment networks such as Alipay and Mastercard.
image: https://h2static.wotransfer.com/website/images/pc/icon/pandaRemitShare.png?4000
layout: provider
modified: '2026-12-18'
name: Pandaremit
nav: Providers
network: true
overview: 'Pandaremit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Money Transfer, Cross-Border Payments, and Singapore.


  Pandaremit''s developer surface includes signup flow, engineering blog, and 8 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.95
      facet: regulatory
      mean: 19.5
      score: 13.2
      weight: 0.15
    base: 8.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.69
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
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
  previous_composite: 7.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pandaremit Domain Security
  slug: pandaremit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Pandaremit Vulnerability Disclosure
  slug: pandaremit-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: pandaremit
tags:
- Fintech
- Money Transfer
- Cross-Border Payments
- Singapore
website: https://www.pandaremit.com
---
