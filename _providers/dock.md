---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.6
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: Dock's financial infrastructure API, branded Caradhras, covering card issuing and processing, digital accounts, transfers, Pix, bank slips and acquiring. The gateway is live at api.caradhras.io (AWS A
  name: Dock Caradhras API
  slug: caradhras
artifact_total: 5
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://dock.tech/feed/
- group: auth
  href: https://artifacts.apis.io/dock/security/dock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dock-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dock.tech/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.dock.tech/
- group: company
  title: ''
  type: Blog
  url: https://dock.tech/fluid/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dock-tech
- group: operate
  title: ''
  type: Support
  url: https://dock.tech/sac/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dock.tech/privacidade/politica-de-privacidade/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/dock-stock
- group: agent
  href: https://artifacts.apis.io/dock/llms/dock-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dock-llms.txt
- group: design
  href: https://artifacts.apis.io/dock/conformance/dock-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dock-conformance.yml
- group: auth
  href: https://artifacts.apis.io/dock/conformance/dock-conformance.yml
  title: ''
  type: Compliance
  url: conformance/dock-conformance.yml
- group: design
  href: https://artifacts.apis.io/dock/lifecycle/dock-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dock-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dock/conventions/dock-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dock-conventions.yml
- group: design
  href: https://artifacts.apis.io/dock/errors/dock-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dock-problem-types.yml
- group: build
  href: https://artifacts.apis.io/dock/packages/dock-packages.yml
  title: ''
  type: Packages
  url: packages/dock-packages.yml
- group: commercial
  href: https://artifacts.apis.io/dock/plans/dock-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dock-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dock/rate-limits/dock-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dock-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/dock/privacy/dock-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dock-privacy-policy.yml
coverage:
  checked: '2026-08-12'
  detail: Every path on Dock's developer hub developers.dock.tech 302s to the ReadMe dashboard login (dash.readme.com/to/dock-tech), and the formerly public Caradhras reference at lighthouse.dock.tech is now NXDOMAIN, so no OpenAPI or reference page is readable without a Dock-issued account.
  evidence:
  - status: 302
    url: https://developers.dock.tech/reference/
  - status: 0
    url: https://lighthouse.dock.tech/
  - status: 430
    url: https://api.caradhras.io/openapi.json
  - status: 200
    url: https://dock.tech/llms.txt
  reason: partner-login
  state: gated
created: '2026-08-12'
description: Dock is a Latin American financial technology infrastructure provider — formerly Conductor Technology — that delivers card issuing and processing, core banking, digital accounts and wallets, Pix instant payments, bank slips, acquiring, loyalty/benefits and transactional anti-fraud from a single cloud-native platform marketed as Dock One. Dock operates in Brazil as a payment institution regulated by the Banco Central do Brasil (bank code 301) and states that it serves more than 400 companies across 11 countries, processes roughly R$1.4 trillion in annual card volume and supports around 70 million active digital accounts. Its API estate is branded Caradhras and is reached through the api.caradhras.io gateway; the developer reference at developers.dock.tech is a private ReadMe hub that redirects anonymous visitors to a login, and the previously public Caradhras reference at lighthouse.dock.tech no longer resolves.
image: https://dock.tech/wp-content/uploads/2024/08/icone-dock.svg
layout: provider
modified: '2026-10-06'
name: Dock
nav: Providers
network: true
overview: 'Dock is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Banking, Payments, Cards, Card Issuing, and Banking as a Service.


  Dock''s developer surface includes engineering blog, support, and 17 more developer resources.'
plans:
- name: Dock Plans Pricing
  plan_count: 0
  slug: dock-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Dock Rate Limits
  slug: dock-rate-limits
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.05
      facet: regulatory
      mean: 19.5
      score: 12.5
      weight: 0.15
    base: 13.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.13
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.1
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 12.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dock/dock-2026-09-02T145254.png
security:
- kind: authentication
  name: Dock Authentication
  slug: dock-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Dock Domain Security
  slug: dock-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dock
tags:
- Banking
- Payments
- Cards
- Card Issuing
- Banking as a Service
- Financial Services
- Fintech
- Pix
- Digital Accounts
- Acquiring
- Fraud Prevention
- Embedded Finance
- Brazil
- Latin America
website: https://dock.tech/
---
