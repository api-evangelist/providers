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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/wibond/hosts/wibond-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wibond-hosts.yml
- group: build
  href: https://artifacts.apis.io/wibond/integrations/wibond-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/wibond-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/wibond/vendors/wibond-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wibond-vendors.yml
- group: build
  href: https://artifacts.apis.io/wibond/packages/wibond-packages.yml
  title: ''
  type: SDKs
  url: packages/wibond-packages.yml
- group: build
  href: https://artifacts.apis.io/wibond/packages/wibond-packages.yml
  title: ''
  type: Packages
  url: packages/wibond-packages.yml
- group: start
  title: ''
  type: Login
  url: https://portal.wibond.co/
- group: auth
  href: https://artifacts.apis.io/wibond/security/wibond-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wibond-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wibond.co/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wibond.co/politica-de-privacidad-de-datos
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.wibond.co/politica-de-privacidad-de-datos
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/itwibond
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wibond/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@wibondco
coverage:
  checked: '2026-12-24'
  detail: Wibond sells its wallet, payments and lending modules as a white-label platform delivered "sin necesidad de desarrollo" through demos and an SSO-only operations portal (portal.wibond.co), with no developer docs, API reference or llms.txt on www.wibond.co; the only API trace is its old BNPL plugins' payment-link calls to api.wibond.com.ar, whose root now answers 503.
  evidence:
  - status: 200
    url: https://www.wibond.co/
  - status: 200
    url: https://portal.wibond.co/
  - status: 404
    url: https://www.wibond.co/llms.txt
  - status: 503
    url: https://api.wibond.com.ar/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: 'Wibond is an Argentine (Córdoba) white-label fintech infrastructure company, backed by Y Combinator, that lets platforms embed financial services for their riders, restaurants, suppliers and merchants without building them: a Wallet module (CVU digital accounts, transfers, Mastercard prepaid cards, yield on balances, bill payments), a Payments module (payment links, checkout as a service, interoperable QR, SmartPOS) and a Lending module (direct SME credit and receivables advances). It operates as a payment service provider under BCRA rules. It began as a buy-now-pay-later checkout ("Pagá en cuotas con Wibond") and published Magento and WooCommerce payment plugins for it, but documents no public developer API.'
layout: provider
modified: '2026-12-24'
name: Wibond
nav: Providers
network: true
overview: 'Wibond is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Payments and Lending.


  Wibond''s developer surface includes YouTube channel and 12 more developer resources.'
plans:
- name: Wibond Plans Pricing
  plan_count: 0
  slug: wibond-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Wibond Rate Limits
  slug: wibond-rate-limits
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 9.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.96
  coverage:
    artifact_dirs: 9
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 35.7
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wibond Domain Security
  slug: wibond-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wibond
tags:
- Payments
- Lending
website: https://www.wibond.co/
---
