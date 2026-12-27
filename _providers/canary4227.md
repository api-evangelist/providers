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
api_count: 1
apis:
- description: Hospitality management platform API
  name: Canary API
  slug: canary-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://security.canarytechnologies.com/
- group: agent
  href: https://artifacts.apis.io/canary4227/llms/canary4227-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/canary4227-llms.txt
- group: agent
  href: https://artifacts.apis.io/canary4227/well-known/canary4227-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/canary4227-well-known.yml
- group: other
  href: https://artifacts.apis.io/canary4227/hosts/canary4227-hosts.yml
  title: ''
  type: Hosts
  url: hosts/canary4227-hosts.yml
- group: other
  href: https://artifacts.apis.io/canary4227/vendors/canary4227-vendors.yml
  title: ''
  type: Vendors
  url: vendors/canary4227-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.canarytechnologies.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.canarytechnologies.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.canarytechnologies.com/press
- group: start
  title: ''
  type: Login
  url: https://www.canarytechnologies.com/login/
- group: company
  title: ''
  type: Blog
  url: https://www.canarytechnologies.com/blog
- group: auth
  href: https://artifacts.apis.io/canary4227/security/canary4227-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/canary4227-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/canary4227/security/canary4227-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/canary4227-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.canarytechnologies.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.canarytechnologies.com/company
- group: commercial
  title: ''
  type: Pricing
  url: https://www.canarytechnologies.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://www.canarytechnologies.com/company
- group: commercial
  href: https://artifacts.apis.io/canary4227/terms/canary4227-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/canary4227-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/canary4227/privacy/canary4227-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/canary4227-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/canary4227/eligibility/canary4227-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/canary4227-eligibility.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 401
    url: https://api.canarytechnologies.com/mcp
  - status: 200
    url: https://www.canarytechnologies.com
  - status: 403
    url: https://equityzen.com/company/canary4227
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-06'
description: Canary4227 is an AI‑powered investment analyst platform that provides software and data to help sophisticated investors make better decisions. Founded in 2022 and based in Wilmington, DE, the company offers tools for valuation, cap table analysis, revenue insights, and risk assessment, targeting accredited investors and institutional partners. Through its partnership with EquityZen, Canary enables private market access to pre‑IPO shares, delivering comprehensive analytics and research to support portfolio diversification and growth.
image: https://dioguwdgf472v.cloudfront.net/media/logos/equityinvest/Company/canary4227_logo-9df4b364785464a9.jpg
layout: provider
modified: '2026-10-06'
name: Canary4227
nav: Providers
network: true
overview: 'Canary4227 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Investment, Artificial Intelligence, and Analytics.


  Canary4227''s developer surface includes engineering blog, documentation, pricing, getting-started guide, and 15 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.19
      facet: regulatory
      mean: 15.1
      score: 16.4
      weight: 0.15
    base: 24.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.62
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 24.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/canary4227/canary4227-2026-11-03T123108.png
security:
- kind: domain-security
  name: Canary4227 Domain Security
  slug: canary4227-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Canary4227 Trust Center
  slug: canary4227-trust-center
  summary_line: SOC 2, PCI DSS
slug: canary4227
tags:
- Company
- Finance
- Investment
- Artificial Intelligence
- Analytics
- Private-Market
website: https://www.canarytechnologies.com
---
