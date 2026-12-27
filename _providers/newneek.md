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
- group: commercial
  href: https://artifacts.apis.io/newneek/plans/newneek-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/newneek-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/newneek/rate-limits/newneek-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/newneek-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://newneek.co
- group: start
  title: ''
  type: SignUp
  url: https://newneek.co/subscribe
- group: operate
  title: ''
  type: Support
  url: https://newneek.co/help
- group: company
  title: ''
  type: Blog
  url: https://blog.naver.com/newneek_official
- group: commercial
  title: ''
  type: TermsOfService
  url: https://newneek.co/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://newneek.co/privacy-policy
- group: auth
  href: https://artifacts.apis.io/newneek/security/newneek-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/newneek-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/newneek
- group: agent
  href: https://artifacts.apis.io/newneek/llms/newneek-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/newneek-llms.txt
- group: commercial
  href: https://artifacts.apis.io/newneek/terms/newneek-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/newneek-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/newneek/privacy/newneek-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/newneek-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/newneek/eligibility/newneek-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/newneek-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/newneek/data-license/newneek-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/newneek-data-license.yml
coverage:
  checked: '2026-08-13'
  detail: Newneek is a Korean consumer newsletter and media app with no developer program at all — 26 discovery paths across five hosts all returned honest 404s, and its one live API origin (api.newneek.co, nginx, answers /health/) is an undocumented internal backend for the mobile and web apps that 404s every conventional spec path.
  evidence:
  - status: 404
    url: https://api.newneek.co/openapi.json
  - status: 404
    url: https://api.newneek.co/.well-known/agent-card.json
  - status: 404
    url: https://newneek.co/.well-known/security.txt
  - status: 404
    url: https://newneek.co/llms.txt
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: 'Newneek (뉴닉) is a South Korean knowledge and media platform that makes news and current events easy and fun to follow. Founded by Kim So-yeon and operated by Newneek Co., Ltd. from Seoul''s Mapo district, the company is best known for its conversational email newsletter delivered by the mascot "Gosuni," alongside a mobile app, a Slack news bot, and active social channels. Newneek is a consumer content brand rather than an API producer: it publishes no public developer portal, API documentation, or machine-readable API surface. It appears in the API Evangelist network as a 500 Global portfolio company, and this profile captures its identity and domain-security posture. Enrichment probes found no OpenAPI, well-known, OAuth, MCP, or webhook surface to harvest.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/newneek.png
layout: provider
modified: '2026-08-13'
name: Newneek
nav: Providers
network: true
overview: 'Newneek is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, Newsletters, News, and Content.


  Newneek''s developer surface includes signup flow, support, engineering blog, and 12 more developer resources.'
plans:
- name: Newneek Plans Pricing
  plan_count: 0
  slug: newneek-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Newneek Rate Limits
  slug: newneek-rate-limits
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 15.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.82
  coverage:
    artifact_dirs: 15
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
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 14.8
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
screenshot: https://apis.io/screenshots/newneek/newneek-2026-08-07T185122.png
security:
- kind: domain-security
  name: Newneek Domain Security
  slug: newneek-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: newneek
tags:
- Company
- Media
- Newsletters
- News
- Content
- Consumer
- South Korea
website: https://newneek.co
---
