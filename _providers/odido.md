---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Odido provides REST APIs for its telecom services, accessible via the developer portal. Access is restricted to active Odido customers and requires authentication.
  name: Odido Developer API
  slug: odido-developer-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/odido/well-known/odido-odido-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/odido-odido-security.txt
- group: auth
  title: ''
  type: Security
  url: https://assets.odido.nl/x/70e0c93ba2/responsible_disclosure.pdf
- group: auth
  href: https://artifacts.apis.io/odido/authentication/odido-authentication.yml
  title: ''
  type: Authentication
  url: authentication/odido-authentication.yml
- group: agent
  href: https://artifacts.apis.io/odido/llms/odido-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/odido-llms.txt
- group: auth
  href: https://artifacts.apis.io/odido/well-known/odido-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/odido-www-security.txt
- group: auth
  href: https://artifacts.apis.io/odido/well-known/odido-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/odido-security.txt
- group: agent
  href: https://artifacts.apis.io/odido/well-known/odido-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/odido-well-known.yml
- group: other
  href: https://artifacts.apis.io/odido/hosts/odido-hosts.yml
  title: ''
  type: Hosts
  url: hosts/odido-hosts.yml
- group: other
  href: https://artifacts.apis.io/odido/vendors/odido-vendors.yml
  title: ''
  type: Vendors
  url: vendors/odido-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.odido.nl/privacy
- group: start
  title: ''
  type: Login
  url: https://www.odido.nl/login
- group: company
  title: ''
  type: Blog
  url: https://www.odido.nl/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.odido.nl/get-started
- group: docs
  title: ''
  type: Documentation
  url: https://developer.odido.nl/
- group: auth
  href: https://artifacts.apis.io/odido/security/odido-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/odido-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/odido/security/odido-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/odido-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://odido.nl
coverage:
  detail: Developer portal states API access is restricted to active Odido customers and requires authentication.
  evidence:
  - status: 200
    url: https://developer.odido.nl/get-started
  reason: auth-required
  state: gated
created: '2026-12-14'
description: Odido is a Dutch telecommunications provider offering mobile, broadband (fiber and DSL), and TV services to consumers and businesses in the Netherlands. The company positions itself as a modern, digital‑first carrier with a focus on 5G mobile, high‑speed internet, and streaming TV bundles. It operates under the brand odido.nl, providing online ordering, account management via its app, and a range of plans for individuals, families, and enterprises. Odido emphasizes flexible contracts, eSIM support, and bundled offers such as Unlimited data plans and device discounts.
image: https://www.odido.nl/Assets/Lfwd/Images/open-graph-visual.png
layout: provider
modified: '2026-12-14'
name: Odido
nav: Providers
network: true
overview: 'Odido is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telecommunications, Mobile, Internet, and TV.


  Odido''s developer surface includes authentication, engineering blog, getting-started guide, documentation, and 13 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 20.4
      score: 19.8
      weight: 0.15
    base: 19.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.45
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Odido Authentication
  slug: odido-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Odido Domain Security
  slug: odido-domain-security
  summary_line: TLSv1.2 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Odido Vulnerability Disclosure
  slug: odido-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: odido
tags:
- Company
- Telecommunications
- Mobile
- Internet
- TV
- Netherlands
website: https://odido.nl
---
