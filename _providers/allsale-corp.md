---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- group: operate
  href: https://artifacts.apis.io/allsale-corp/rate-limits/allsale-corp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/allsale-corp-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/allsale-corp/security/allsale-corp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/allsale-corp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://allsale.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://allsale.ai/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://brand.allsale.ai/signup
- group: start
  title: ''
  type: Login
  url: https://brand.allsale.ai/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://allsale.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://allsale.ai/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:sale@allsale.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ALLSALE-Corp
- group: commercial
  href: https://artifacts.apis.io/allsale-corp/plans/allsale-corp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/allsale-corp-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/allsale-corp/llms/allsale-corp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/allsale-corp-llms.txt
- group: commercial
  href: https://artifacts.apis.io/allsale-corp/terms/allsale-corp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/allsale-corp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/allsale-corp/privacy/allsale-corp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/allsale-corp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/allsale-corp/eligibility/allsale-corp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/allsale-corp-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/allsale-corp/ai-preferences/allsale-corp-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/allsale-corp-ai-preferences.yml
coverage:
  checked: '2026-08-13'
  detail: ALLSALE sells API access only as an unpriced bullet inside its custom-priced Enterprise tier ("White-label / API / custom workflows", "Custom API integrations") with no developer portal, reference or spec anywhere — allsale.ai/docs and allsale.ai/api both 404, and every /openapi.json, /graphql, /mcp and /.well-known/* path on all six ALLSALE-operated hosts 404s.
  evidence:
  - status: 200
    url: https://allsale.ai/#pricing
  - status: 404
    url: https://allsale.ai/docs
  - status: 404
    url: https://allsale.ai/api
  - status: 404
    url: https://www.allsale.ai/openapi.json
  - status: 404
    url: https://brand.allsale.ai/api/openapi.json
  - status: 404
    url: https://www.allsale.ai/.well-known/agent-card.json
  reason: sales-gate
  state: gated
created: '2026-07-17'
description: ALLSALE Corp. operates ALLSALE, a TikTok Shop growth and creator-marketing automation platform for consumer brands. It runs three AI agents — a Creator Discovery Agent that finds and engages relevant TikTok creators, a Budget Optimization Agent that recommends budget allocation and commission adjustments, and a Performance Analyst Agent that tracks GMV and predicts results — automating the full workflow from creator discovery and outreach through performance tracking and ROI analysis. The company is a 500 Global portfolio company and reports 100K+ creators engaged and $50M+ in customer revenue generated across its brand clients. Plans run from a $399/month Starter tier to a $599/month Pro tier, with custom Enterprise pricing offering unlimited messaging, multi-brand support, and white-label options.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/allsale-corp.png
layout: provider
modified: '2026-08-13'
name: ALLSALE
nav: Providers
network: true
overview: 'ALLSALE is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, TikTok Shop, Creator Marketing, Influencer Marketing, and Social Commerce.


  ALLSALE''s developer surface includes pricing, signup flow, support, and 13 more developer resources.'
plans:
- name: ALLSALE Plans Pricing
  plan_count: 3
  slug: allsale-corp-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: ALLSALE Rate Limits
  slug: allsale-corp-rate-limits
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 18.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.48
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 17.5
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
screenshot: https://apis.io/screenshots/allsale-corp/allsale-corp-2026-07-25T195716.png
security:
- kind: domain-security
  name: ALLSALE Domain Security
  slug: allsale-corp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: allsale-corp
tags:
- Company
- TikTok Shop
- Creator Marketing
- Influencer Marketing
- Social Commerce
- E-Commerce
- Marketing Automation
- AI Agents
website: https://allsale.ai
---
