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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/kema/security/kema-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kema-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kema.co
- group: company
  title: ''
  type: Blog
  url: https://kema.co/resources/blog
- group: operate
  title: ''
  type: Support
  url: https://kema.co/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://app.kema.co
- group: start
  title: ''
  type: Login
  url: https://app.kema.co
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kema.co/privacy-policy
- group: other
  href: https://artifacts.apis.io/kema/privacy/kema-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kema-privacy-policy.yml
created: '2026-07-17'
description: Kema (Kema FZ-LLC) is a UAE-based B2B fintech providing cash-flow and accounts-receivable tools for SMEs across the MENA region. Its platform combines invoice financing that advances up to 95% of invoice value, accounts-receivable automation with automated reminders, invoice tracking and reconciliation, and branded payment links delivered over email, WhatsApp and SMS that accept cards and wire transfers. Additional capabilities include practice-management tooling for accounting firms, recurring-payment automation, credit assessment and a real-time AR dashboard and analytics. Kema is backed by Speedinvest and reports 4,000+ companies transacting on its network.
image: https://cdn.prod.website-files.com/6746e9ebf538fac12100cc2a/67c59b0faab3a27ca338f18f_webclip.png
layout: provider
modified: '2026-07-19'
name: Kema
nav: Providers
network: true
overview: 'Kema is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Invoice Financing, and Accounts Receivable.


  Kema''s developer surface includes engineering blog, support, signup flow, and 5 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.97
      facet: regulatory
      mean: 19.5
      score: 6.4
      weight: 0.15
    base: 8.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.82
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
  previous_composite: 6.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kema/kema-2026-07-25T223603.png
security:
- kind: domain-security
  name: Kema Domain Security
  slug: kema-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kema
tags:
- Company
- Fintech
- Payments
- Invoice Financing
- Accounts Receivable
- B2B Payments
- Cash Flow
- Working Capital
- Payment Links
- MENA
- Small Business
website: https://kema.co
---
