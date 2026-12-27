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
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for InfinitePay digital account, card issuing and payment processing
  name: InfinitePay API
  slug: infinitepay-api
artifact_total: 3
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.infinitepay.io/legal/termos-de-uso
- group: auth
  href: https://artifacts.apis.io/infinitepay/security/infinitepay-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/infinitepay-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/infinitepay/llms/infinitepay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/infinitepay-llms.txt
- group: auth
  href: https://artifacts.apis.io/infinitepay/well-known/infinitepay-ajuda-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/infinitepay-ajuda-security.txt
- group: agent
  href: https://artifacts.apis.io/infinitepay/well-known/infinitepay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/infinitepay-well-known.yml
- group: other
  href: https://artifacts.apis.io/infinitepay/hosts/infinitepay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/infinitepay-hosts.yml
- group: other
  href: https://artifacts.apis.io/infinitepay/vendors/infinitepay-vendors.yml
  title: ''
  type: Vendors
  url: vendors/infinitepay-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.infinitepay.io/
- group: company
  title: ''
  type: Newsroom
  url: https://www.infinitepay.io/newsroom
- group: auth
  href: https://artifacts.apis.io/infinitepay/security/infinitepay-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/infinitepay-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/infinitepay/security/infinitepay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infinitepay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.infinitepay.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ajuda.infinitepay.io/pt-BR/
- group: operate
  title: ''
  type: Support
  url: https://www.infinitepay.io/sac/help-center
- group: company
  title: ''
  type: Blog
  url: https://www.infinitepay.io/blog
coverage:
  checked: '2026-12-14'
  detail: Developer portal provides HTML help pages but no machine‑readable OpenAPI or other contract was found.
  evidence:
  - status: 200
    url: https://www.infinitepay.io
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: Infinitepay provides a digital account, card‑issuing solutions, and payment processing services for businesses in Brazil. Their platform includes a mobile‑first card reader, online checkout, Pix payments, recurring billing, loans, and financial management tools. With over six million entrepreneurs using the service, Infinitepay aims to simplify commerce and financial operations through an integrated API ecosystem.
image: https://cdn.prod.website-files.com/65c1399ac999a342139b5069/6af4c4567af4f3834b427579_home-opgh-conta-1200.webp
layout: provider
modified: '2026-12-13'
name: Infinitepay
nav: Providers
network: true
overview: 'Infinitepay is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Payments, Brazil, and Digital Banking.


  Infinitepay''s developer surface includes support, engineering blog, and 13 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.32
      facet: regulatory
      mean: 19.5
      score: 17.4
      weight: 0.15
    base: 14.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.53
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 67.9
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Infinitepay Domain Security
  slug: infinitepay-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Infinitepay Vulnerability Disclosure
  slug: infinitepay-vulnerability-disclosure
  summary_line: no policy recorded
slug: infinitepay
tags:
- Fintech
- Payments
- Brazil
- Digital Banking
website: https://www.infinitepay.io
---
