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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Dock's financial infrastructure API, branded Caradhras, covering card issuing and processing, digital accounts, transfers, Pix, bank slips and acquiring. The gateway is live at api.caradhras.io (AWS A
  name: Dock Caradhras API
  slug: caradhras
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/dock/lifecycle/dock-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/dock-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dock.tech/
- group: other
  href: https://artifacts.apis.io/dock/hosts/dock-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dock-hosts.yml
- group: build
  href: https://artifacts.apis.io/dock/integrations/dock-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/dock-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dock/vendors/dock-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dock-vendors.yml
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
- group: docs
  title: ''
  type: APIReference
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
- group: docs
  title: ''
  type: Documentation
  url: https://developers.dock.tech/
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


  Dock''s developer surface includes API reference, engineering blog, support, documentation, and 21 more developer resources.'
plans:
- name: Dock Plans Pricing
  plan_count: 0
  slug: dock-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Dock Rate Limits
  slug: dock-rate-limits
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 19.5
      score: 20.7
      weight: 0.15
    base: 19.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.39
  coverage:
    artifact_dirs: 21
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
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 19.4
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: BR
      standard: lgpd
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
