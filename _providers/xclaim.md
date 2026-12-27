---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/xclaim/plans/xclaim-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xclaim-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/xclaim/hosts/xclaim-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/xclaim-hosts.yml
- group: other
  href: https://artifacts.apis.io/xclaim/vendors/xclaim-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/xclaim-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.x-claim.com/pricing
- group: auth
  href: https://artifacts.apis.io/xclaim/security/xclaim-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xclaim-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.x-claim.com/
- group: company
  title: ''
  type: About
  url: https://www.x-claim.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.x-claim.com/news
- group: operate
  title: ''
  type: Support
  url: https://www.x-claim.com/help/home
- group: operate
  title: ''
  type: FAQ
  url: https://www.x-claim.com/faqs
- group: operate
  title: ''
  type: Contact
  url: https://www.x-claim.com/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://exchange.x-claim.com/claim-onboarding
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.x-claim.com/policies/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.x-claim.com/policies/privacy-notice
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/xclaiminc/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/XCLAIMINC
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/xclaim
created: '2026-12-25'
description: Xclaim (Xclaim Inc.) runs an online marketplace for buying and selling bankruptcy claims. Claim holders, including creditors of failed crypto platforms such as FTX and claimants in mass-tort and class settlements, can list their claims and cash out, while institutional buyers bid on them through the Xclaim exchange. The company publishes claim pricing data, diligence and education resources, and a knowledge base. It has no public developer API documented on its site.
image: https://cdn.prod.website-files.com/62418e706ee58cc1fe6acd74/67453611b4f0e9ac326a2bf7_Xclaim%20Logo.svg
layout: provider
modified: '2026-12-25'
name: Xclaim
nav: Providers
network: true
overview: 'Xclaim is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Bankruptcy Claims, Marketplace, Claims Trading, and Cryptocurrency.


  Xclaim''s developer surface includes pricing, engineering blog, support, FAQ, signup flow, and 12 more developer resources.'
plans:
- name: Xclaim Plans Pricing
  plan_count: 2
  slug: xclaim-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.19
      facet: regulatory
      mean: 16.6
      score: 8.7
      weight: 0.15
    base: 16.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.68
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Xclaim Domain Security
  slug: xclaim-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: xclaim
tags:
- Company
- Bankruptcy Claims
- Marketplace
- Claims Trading
- Cryptocurrency
- Financial Services
- Legal Tech
website: https://www.x-claim.com/
---
