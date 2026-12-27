---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
api_count: 2
apis:
- description: Jack's Disbursement API pays out IDR to Indonesian bank accounts and e-wallets (BCA, BNI, BRI, Mandiri, GoPay, OVO, DANA and others) in real time, 24/7, from a business banking account held in the cus
  name: Jack Disbursement API
  slug: jack-disbursement-api
- description: Jack's FX & Disbursement API converts a foreign-currency balance (USD, SGD, SAR, MYR, EUR, GBP, HKD or AUD) to IDR at the live rate and disburses it to an Indonesian bank or e-wallet in a single reque
  name: Jack FX & Disbursement API
  slug: jack-fx-disbursement-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/transfez/hosts/transfez-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/transfez-hosts.yml
- group: other
  href: https://artifacts.apis.io/transfez/vendors/transfez-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/transfez-vendors.yml
- group: auth
  href: https://artifacts.apis.io/transfez/security/transfez-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transfez-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.itsjack.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.transfez.com/en/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.transfez.com/en/service-agreement
- group: operate
  title: ''
  type: Support
  url: https://www.transfez.com/en/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.transfez.com/en/faq
coverage:
  checked: '2026-12-24'
  detail: Jack, the Transfez Group's B2B arm, markets a Disbursement API and an FX & Disbursement API but every API page routes to 'Talk to us', with documentation and sandbox issued only after account opening and KYC; no public reference, spec or API host is published, and the linked business.itsjack.com and fxmonitor.itsjack.com hosts do not resolve.
  evidence:
  - status: 200
    url: https://www.itsjack.com/api-solutions/api-disbursement
  - status: 200
    url: https://www.itsjack.com/api-solutions/api-fx-disburse
  - status: 404
    url: https://www.itsjack.com/llms.txt
  reason: sales-gate
  state: gated
created: '2026-12-24'
description: 'Transfez (PT Indo Koala Remittance) is a Bank Indonesia-licensed money transfer company based in Jakarta, offering international remittances from Indonesia for individuals through transfez.com. Its B2B payments arm, Jack (itsjack.com, ''Part of the Transfez Group''), sells Indonesian payment infrastructure to businesses: a Disbursement API that pays out to Indonesian banks and e-wallets in real time from a business account in the customer''s own name, and an FX & Disbursement API that converts foreign currency to IDR and disburses in a single call. API documentation and a sandbox are provided only after a sales conversation and KYC onboarding.'
image: https://www.itsjack.com/images/og-default.png
layout: provider
modified: '2026-12-24'
name: Transfez
nav: Providers
network: true
overview: 'Transfez is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Remittances, Disbursements, and Foreign Exchange.


  Transfez''s developer surface includes support and 7 more developer resources.'
plans:
- name: Transfez Plans Pricing
  plan_count: 0
  slug: transfez-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Transfez Rate Limits
  slug: transfez-rate-limits
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 19.5
      score: 11.9
      weight: 0.15
    base: 11.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.77
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Transfez Domain Security
  slug: transfez-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: transfez
tags:
- Company
- Payments
- Remittances
- Disbursements
- Foreign Exchange
- Indonesia
- Fintech
- Payouts
website: https://www.itsjack.com
---
