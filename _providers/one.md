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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.onepay.com
- group: start
  title: OnePay Developers (authentication-gated)
  type: DeveloperPortal
  url: https://developer.onepay.com
- group: operate
  title: Help Center
  type: Support
  url: https://help.onepay.com
- group: company
  title: ''
  type: Blog
  url: https://www.onepay.com/blog
- group: operate
  title: OnePay Status
  type: StatusPage
  url: https://status.onepay.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.onepay.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.onepay.com/legal/privacy-policies
- group: commercial
  title: ''
  type: Licenses
  url: https://www.onepay.com/legal/licenses
- group: company
  title: ''
  type: Careers
  url: https://www.onepay.com/careers
- group: auth
  href: https://artifacts.apis.io/one/security/one-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/one-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/one/terms/one-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/one-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/one/privacy/one-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/one-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/one/eligibility/one-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/one-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/one/ai-preferences/one-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/one-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/one/data-license/one-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/one-data-license.yml
created: '2026-07-17'
description: OnePay (formerly One / One Finance) is a Walmart-backed consumer fintech that delivers a single mobile app combining banking, high-yield savings, a CashRewards debit card, a credit-building card, buy-now-pay-later, investing, cryptocurrency trading, and tax filing. Banking services are provided through partner banks Coastal Community Bank and Lead Bank (Members FDIC). The product is consumer-facing with no public developer API; a partner/developer portal exists behind authentication at developer.onepay.com. Originally surfaced as a portfolio company of Obvious Ventures and added to the API Evangelist network as a lead for enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/one.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.onepay.com over HTTP.
  name: One MCP Server
  slug: one
modified: '2026-07-20'
name: One
nav: Providers
network: true
overview: 'One is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Banking, Payments, and Consumer Finance.


  One''s developer surface includes support, engineering blog, and 13 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 20.4
      score: 8.7
      weight: 0.15
    base: 17.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.19
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 58.3
    operational_transparency: 19.0
  previous_composite: 16.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/one/one-2026-08-07T190237.png
security:
- kind: domain-security
  name: One Domain Security
  slug: one-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: one
tags:
- Company
- Fintech
- Banking
- Payments
- Consumer Finance
- Neobank
- Investing
- Cryptocurrency
website: https://www.onepay.com
---
