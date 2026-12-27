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
- group: company
  title: ''
  type: Website
  url: https://www.clear.co/
- group: company
  title: ''
  type: Blog
  url: https://www.clear.co/blog
- group: start
  title: ''
  type: Login
  url: https://my.clearbanc.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clear.co/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clear.co/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clearbanc
- group: operate
  title: ''
  type: StatusPage
  url: https://status.clear.co/
- group: design
  href: https://artifacts.apis.io/clearbanc/lifecycle/clearbanc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clearbanc-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/clearbanc/llms/clearbanc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clearbanc-llms.txt
- group: auth
  href: https://artifacts.apis.io/clearbanc/security/clearbanc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clearbanc-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/clearbanc/terms/clearbanc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clearbanc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clearbanc/privacy/clearbanc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clearbanc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clearbanc/eligibility/clearbanc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clearbanc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clearbanc/ai-preferences/clearbanc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clearbanc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/clearbanc/data-license/clearbanc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clearbanc-data-license.yml
coverage:
  checked: '2026-08-09'
  detail: 'Clearco runs a real partner API — api.clearbanc.com answers 403 "RBAC: access denied" on every path, and its developer documentation host docs.clearbanc.com returns a Cloudflare Access SSO interstitial for the root and for /openapi.json, /swagger.json, /api-docs and /.well-known/*, so no contract, reference or auth description is readable without a partner identity.'
  evidence:
  - status: 403
    url: https://docs.clearbanc.com/
  - status: 403
    url: https://docs.clearbanc.com/openapi.json
  - status: 403
    url: https://api.clearbanc.com/openapi.json
  - status: 404
    url: https://www.clear.co/developers
  - status: 200
    url: https://www.clear.co/llms.txt
  reason: partner-login
  state: gated
created: '2026-08-09'
description: Clearco (formerly Clearbanc) is a Toronto-based fintech that provides non-dilutive, revenue-based working capital to ecommerce and direct-to-consumer brands. Founders connect the sales, advertising and banking platforms they already run on — Shopify, Amazon, Stripe, PayPal, Square, BigCommerce — and Clearco underwrites from that data, funding inventory and marketing spend as a cash advance or as invoice funding, in as little as 24 hours, without equity dilution. The company was founded in 2015 as Clearbanc, rebranded to Clearco in 2021, and reports having deployed more than $3.3 billion to over 10,000 businesses.
image: https://cdn.prod.website-files.com/65fde10e62e6a7603e9221cc/660190120ed591c2ca6658f4_clearco-logo-black.png
layout: provider
modified: '2026-08-09'
name: Clearco
nav: Providers
network: true
overview: 'Clearco is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Financial Services, Fintech, and Lending.


  Clearco''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 17.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.13
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clearbanc/clearbanc-2026-10-11T184306.png
security:
- kind: domain-security
  name: Clearco Domain Security
  slug: clearbanc-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: clearbanc
tags:
- Company
- Finance
- Financial Services
- Fintech
- Lending
- Working Capital
- Revenue-Based Financing
- Invoice Funding
- E-Commerce
website: https://www.clear.co/
---
