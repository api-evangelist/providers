---
access_model:
  confidence: low
  label: Enterprise · Requires approval
  onboarding: approval
  pricing: enterprise
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: The Portico Gateway is Heartland's primary payment processing API for card-not-present and ecommerce transactions, supporting authorization, capture, refund, void, recurring billing, tokenization, and
  name: Heartland Portico Gateway API
  slug: portico-api
- description: Heartland's Card Present APIs support both semi-integrated and fully-integrated EMV solutions for in-person payments, including terminal SDKs, P2PE, and PIN debit handling.
  name: Heartland Card Present API
  slug: card-present-api
- description: The Heartland Bill Pay API enables invoice and bill payment processing for merchants accepting recurring or one-time bill payments from customers across multiple channels.
  name: Heartland Bill Pay API
  slug: bill-pay-api
- description: The Heartland Gift and Loyalty API supports stored value cards, gift card issuance and redemption, and loyalty program integration for merchants.
  name: Heartland Gift and Loyalty API
  slug: gift-loyalty-api
- description: Heartland's Payroll APIs support employee payroll processing, tax filings, and HR integrations for small to mid-sized businesses.
  name: Heartland Payroll API
  slug: payroll-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/heartland-payment-systems/plans/heartland-payment-systems-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/heartland-payment-systems-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/heartland-payment-systems/rate-limits/heartland-payment-systems-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/heartland-payment-systems-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/heartland-payment-systems/finops/heartland-payment-systems-finops.yml
  title: ''
  type: FinOps
  url: finops/heartland-payment-systems-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.heartland.us/resources/blog
- group: auth
  href: https://artifacts.apis.io/heartland-payment-systems/security/heartland-payment-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heartland-payment-systems-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hps
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/heartland-payment-systems
- group: company
  title: ''
  type: Website
  url: https://www.heartland.us
- group: other
  title: ''
  type: ParentCompany
  url: https://www.globalpayments.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.globalpayments.com/heartland/getting-started/overview
- group: docs
  title: ''
  type: Documentation
  url: https://developer.globalpayments.com/heartland/getting-started/overview
- group: design
  title: ''
  type: Testing
  url: https://developer.globalpayments.com/heartland/Certification/Testing
- group: operate
  title: ''
  type: Support
  url: mailto:onlinepayments@heartland.us
- group: operate
  title: ''
  type: Contact
  url: mailto:integratormanagement@e-hps.com
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.globalpayments.com/llms.txt
created: '2025'
description: Heartland Payment Systems is a payment processing company offering payroll, customer engagement, point-of-sale, and other business solutions to merchants across the United States. Heartland is now a brand of Global Payments, and developer resources for Heartland integrations are published through the Global Payments developer portal. The platform supports online and in-person payments, bill pay, IoT/connected device payments, gift and loyalty, payroll, and PCI-validated point-to-point encryption.
finops:
- has_sources: true
  method: generated
  name: Heartland Payment Systems Finops
  primary_unit: transaction
  service_category: Payments
  slug: heartland-payment-systems-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/heartland-payment-systems.png
layout: provider
modified: '2026-10-06'
name: Heartland Payment Systems
nav: Providers
network: true
overview: 'Heartland Payment Systems is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Bill Pay, Card Present, Card Not Present, E-Commerce, and Payment Processing.


  Heartland Payment Systems'' developer surface includes engineering blog, documentation, support, and 12 more developer resources.'
plans:
- name: Heartland Payment Systems Plans Pricing
  plan_count: 1
  slug: heartland-payment-systems-plans-pricing
press:
- date: ''
  title: Cybersecurity Impact on Audits and Financial Statement ...
  url: https://www.researchgate.net/publication/344096444_Heartland_Payment_Systems_Cybersecurity_Impact_on_Audits_and_Financial_Statement_Contingencies
- date: ''
  title: Data Theft Hits the Heartland
  url: https://redmondmag.com/articles/2009/01/21/data-theft-hits-the-heartland.aspx?admgarea=BDNA
- date: ''
  title: Heartland Founder, Philanthropist, and Author Robert O. ...
  url: https://www.prnewswire.com/news-releases/heartland-founder-philanthropist-and-author-robert-o-carr-launches-beyond--an-employee-owned-pos-payments-lending-vending-integrated-hr-tools--services-company-300448840.html
- date: ''
  title: Heartland Adds ACH To Its Remote-Deposit Service
  url: https://www.americanbanker.com/payments/news/heartland-adds-ach-to-its-remote-deposit-service
- date: ''
  title: Liquid Payments' Integration with Heartland, a Global ...
  url: https://www.fintechfutures.com/press-releases/liquid-payments-integration-with-heartland-a-global-payments-company-is-good-news-for-healthcare-providers
random_paper: 35
rate_limits:
- limit_count: 1
  name: Heartland Payment Systems Rate Limits
  slug: heartland-payment-systems-rate-limits
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 19.5
      score: 2.0
      weight: 0.15
    base: 17.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.13
  coverage:
    artifact_dirs: 12
    catalog_earned: 42.0
    catalog_earned_first_party: 0.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 69.6
    operational_transparency: 9.5
  previous_composite: 15.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/heartland-payment-systems/heartland-payment-systems-2026-06-20T182615.png
security:
- kind: domain-security
  name: Heartland Payment Systems Domain Security
  slug: heartland-payment-systems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: heartland-payment-systems
tags:
- Bill Pay
- Card Present
- Card Not Present
- E-Commerce
- Payment Processing
- Payments
- Payroll
- Point-of-Sale
- Fortune 1000
website: https://www.heartland.us
---
