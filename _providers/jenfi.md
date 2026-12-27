---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/jenfi/security/jenfi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jenfi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jenfi.com/
- group: company
  title: ''
  type: About
  url: https://jenfi.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://jenfi.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://jenfi.com/feed/
- group: company
  title: ''
  type: Partners
  url: https://jenfi.com/partner-with-jenfi/
- group: start
  title: ''
  type: SignUp
  url: https://partners.jenfi.com/accounts/signup/
- group: start
  title: ''
  type: Login
  url: https://partners.jenfi.com/accounts/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jenfi.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jenfi.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jenfi-eng
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/jenfi/
- group: other
  title: ''
  type: X
  url: https://x.com/jenficapital
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/jenficapital/
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/jenfi
- group: agent
  href: https://artifacts.apis.io/jenfi/llms/jenfi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jenfi-llms.txt
- group: commercial
  href: https://artifacts.apis.io/jenfi/plans/jenfi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jenfi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/jenfi/rate-limits/jenfi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jenfi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jenfi/terms/jenfi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jenfi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jenfi/privacy/jenfi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jenfi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jenfi/eligibility/jenfi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jenfi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/jenfi/ai-preferences/jenfi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/jenfi-ai-preferences.yml
coverage:
  checked: '2026-08-23'
  detail: 'Jenfi markets "Embedded Financing — integrating our financing solutions" on https://jenfi.com/partner-with-jenfi/ but publishes no developer portal, reference or spec behind it: the page ends at "Speak with us to find out more" and a contact form, and the only integration surface, the b2b BNPL partner console, 302s to partners.jenfi.com/accounts/login/ and returns a real 404 on every spec, /.well-known/ and GraphQL/MCP path probed.'
  evidence:
  - status: 202
    url: https://jenfi.com/partner-with-jenfi/
  - status: 200
    url: https://partners.jenfi.com/
  - status: 404
    url: https://partners.jenfi.com/openapi.json
  - status: 404
    url: https://partners.jenfi.com/graphql
  - status: 404
    url: https://partners.jenfi.com/.well-known/agent-card.json
  - status: 404
    url: https://api.paidfi.com/openapi.json
  - status: 0
    url: https://app.jenfi.com/accounts/sign_in
  reason: sales-gate
  state: gated
created: '2026-08-23'
description: 'Jenfi is a Singapore-headquartered SME credit platform for digitally-enabled businesses in Southeast Asia, operating principally in Singapore and Vietnam. Founded in 2019 by Jeffrey Liu and Justin Louie and backed by Y Combinator, Monk''s Hill Ventures and Headline, it started with revenue-based financing — non-dilutive growth capital repaid as a percentage of monthly revenue rather than on a fixed schedule — and has since broadened into growth financing, working capital and supply-chain financing, alongside a B2B buy-now-pay-later product marketed as PaidFi ("b2b BNPL by Jenfi"). In May 2026 the company reported passing US$100 million in cumulative originations across more than 2,400 financings, from over 30,000 evaluated enquiries. Jenfi publishes no public developer portal, API reference, or machine-readable contract: its only integration surface is a login-gated partner console at partners.jenfi.com and a contact-sales "Embedded Financing" offer on its partner page.'
image: https://avatars.githubusercontent.com/u/50892604?s=200&v=4
layout: provider
modified: '2026-08-23'
name: Jenfi
nav: Providers
network: true
overview: 'Jenfi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Lending, and SME Finance.


  Jenfi''s developer surface includes engineering blog, signup flow, and 20 more developer resources.'
plans:
- name: Jenfi Plans Pricing
  plan_count: 0
  slug: jenfi-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Jenfi Rate Limits
  slug: jenfi-rate-limits
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.16
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    - vietnam
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 13.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jenfi/jenfi-2026-09-02T145938.png
security:
- kind: domain-security
  name: Jenfi Domain Security
  slug: jenfi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jenfi
tags:
- Company
- Financial Services
- Fintech
- Lending
- SME Finance
- Revenue-Based Financing
- Working Capital
- Supply Chain Finance
- Buy Now Pay Later
- Embedded Finance
- Southeast Asia
- Singapore
- Vietnam
website: https://jenfi.com/
---
