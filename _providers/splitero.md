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
- group: auth
  href: https://artifacts.apis.io/splitero/security/splitero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/splitero-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.splitero.com/
- group: company
  title: ''
  type: Blog
  url: https://www.splitero.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.splitero.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.splitero.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.splitero.com/terms-of-use
- group: start
  title: ''
  type: Login
  url: https://my.splitero.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SpliteroInc
- group: agent
  href: https://artifacts.apis.io/splitero/well-known/splitero-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/splitero-well-known.yml
- group: agent
  href: https://artifacts.apis.io/splitero/llms/splitero-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/splitero-llms.txt
- group: commercial
  href: https://artifacts.apis.io/splitero/plans/splitero-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/splitero-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/splitero/rate-limits/splitero-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/splitero-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/splitero/terms/splitero-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/splitero-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/splitero/privacy/splitero-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/splitero-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/splitero/eligibility/splitero-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/splitero-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/splitero/data-license/splitero-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/splitero-data-license.yml
coverage:
  checked: '2026-08-29'
  detail: Splitero sells a consumer home equity investment through an authenticated web application at my.splitero.com; api.splitero.com, developers.splitero.com and docs.splitero.com do not resolve in DNS, and the only machine-readable document anywhere on the estate is the JWKS of its Stytch login tenant.
  evidence:
  - status: 403
    url: https://www.splitero.com/openapi.json
  - status: 404
    url: https://www.splitero.com/.well-known/api-catalog
  - status: 404
    url: https://www.splitero.com/.well-known/agent-card.json
  - status: 404
    url: https://www.splitero.com/llms.txt
  - status: 200
    url: https://my.splitero.com/openapi.json
  - status: 200
    url: https://auth.splitero.com/.well-known/jwks.json
  - status: 400
    url: https://auth.splitero.com/.well-known/openid-configuration
  reason: no-developer-program
  state: none
created: '2026-08-29'
description: 'Splitero is a San Diego, California fintech founded in 2021 by Michael Gifford and David Zvaifler that originates Home Equity Investments (HEIs) — a lump sum of cash, up to $500,000, paid to a homeowner today in exchange for a share of the home''s future value, with no monthly payments, no income requirement, credit scores accepted from 500, and terms of up to 30 years. The company operates a consumer application and servicing portal at my.splitero.com, funds its originations through institutional capital commitments (including a $350M facility led by Blue Owl Capital), and has expanded into a licensed residential brokerage, Splitero Homes. Splitero is an end-user consumer finance product: it publishes no developer portal, no public API, no SDKs and no machine-readable contract of any kind.'
image: https://www.splitero.com/apple-touch-icon.png
layout: provider
modified: '2026-08-29'
name: Splitero
nav: Providers
network: true
overview: 'Splitero is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Real Estate, and Home Equity.


  Splitero''s developer surface includes engineering blog, support, and 14 more developer resources.'
plans:
- name: Splitero Plans Pricing
  plan_count: 0
  slug: splitero-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: Splitero Rate Limits
  slug: splitero-rate-limits
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 14.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.44
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 14.4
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
screenshot: https://apis.io/screenshots/splitero/splitero-2026-09-02T160516.png
security:
- kind: domain-security
  name: Splitero Domain Security
  slug: splitero-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: splitero
tags:
- Company
- Financial Services
- Fintech
- Real Estate
- Home Equity
- Lending
- Mortgage
- Consumer Finance
website: https://www.splitero.com/
---
