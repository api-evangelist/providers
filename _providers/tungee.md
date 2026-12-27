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
- group: company
  title: ''
  type: Website
  url: https://www.tungee.com
- group: company
  title: ''
  type: Blog
  url: https://www.tungee.com/about/media-report/1/
- group: operate
  title: ''
  type: Support
  url: https://www.tungee.com/about/intro/#contact
- group: start
  title: ''
  type: SignUp
  url: https://www.tungee.com/register/
- group: start
  title: ''
  type: Login
  url: https://user.tungee.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tungee.com/services-agreement/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tungee.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/tungee/security/tungee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tungee-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/tungee/llms/tungee-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tungee-llms.txt
- group: commercial
  href: https://artifacts.apis.io/tungee/plans/tungee-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tungee-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tungee/rate-limits/tungee-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tungee-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tungee/terms/tungee-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tungee-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tungee/privacy/tungee-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tungee-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tungee/eligibility/tungee-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tungee-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tungee/ai-preferences/tungee-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tungee-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tungee/data-license/tungee-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tungee-data-license.yml
coverage:
  checked: '2026-08-14'
  detail: 'Tungee markets an open API on its CRM integration page ("API接口灵活调用 -- 提供灵活开放的数据和功能调用接口，0代码对接") but publishes no reference for it anywhere: no developer host resolves in DNS (api./open./openapi./docs./developer. tungee.com are all NXDOMAIN) and the only route to it is an authenticated tenant at user.tungee.com.'
  evidence:
  - status: 200
    url: https://www.tungee.com/solution/integrate/
  - status: 200
    url: https://www.tungee.com/sitemap-0.xml
  - status: 404
    url: https://www.tungee.com/.well-known/api-catalog
  - status: 404
    url: https://futern.com/openapi.json
  reason: customer-only-docs
  state: gated
created: '2026-07-17'
description: Tungee (Guangzhou Tungee Technology Co., Ltd., 探迹科技) is a Chinese AI sales-intelligence company backed by Qiming Venture Partners. Its Tungee AI Sales Cloud covers the full B2B sales cycle -- AI prospecting over a 300M+ company knowledge graph, inbound capture, outreach via call center, SMS, and email, and an AI CRM -- plus a Sales GPT agent line, a mobile app, and a DingTalk edition. The group also operates Futern, an international B2B leads product, and reports 50,000+ customers. Tungee publishes no public developer portal or API documentation.
image: https://cdn.tungee.com/warehouse/logo/T.png
layout: provider
modified: '2026-08-14'
name: Tungee
nav: Providers
network: true
overview: 'Tungee is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sales Intelligence, CRM, Lead Generation, and AI Agents.


  Tungee''s developer surface includes engineering blog, support, signup flow, and 13 more developer resources.'
plans:
- name: Tungee Plans Pricing
  plan_count: 0
  slug: tungee-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Tungee Rate Limits
  slug: tungee-rate-limits
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.47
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 14.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tungee/tungee-2026-09-02T164527.png
security:
- kind: domain-security
  name: Tungee Domain Security
  slug: tungee-domain-security
  summary_line: TLSv1.2
slug: tungee
tags:
- Company
- Sales Intelligence
- CRM
- Lead Generation
- AI Agents
- B2B Data
- China
website: https://www.tungee.com
---
