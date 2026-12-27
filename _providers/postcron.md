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
  url: https://postcron.com
- group: company
  title: ''
  type: Blog
  url: https://postcron.com/en/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://postcron.com/en/blog/feed
- group: commercial
  title: ''
  type: Pricing
  url: https://postcron.com/en/pricing
- group: start
  title: ''
  type: SignUp
  url: https://postcron.com/app/
- group: operate
  title: ''
  type: HelpCenter
  url: https://postcron.com/en/faqs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://postcron.com/en/terms_conditions_privacy_policy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://postcron.com/en/terms_conditions_privacy_policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/postcron
- group: auth
  href: https://artifacts.apis.io/postcron/security/postcron-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postcron-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/postcron/llms/postcron-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/postcron-llms.txt
- group: commercial
  href: https://artifacts.apis.io/postcron/plans/postcron-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/postcron-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/postcron/rate-limits/postcron-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/postcron-rate-limits.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.postcron.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Postcron
- group: commercial
  href: https://artifacts.apis.io/postcron/terms/postcron-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/postcron-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/postcron/privacy/postcron-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/postcron-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/postcron/eligibility/postcron-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/postcron-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/postcron/ai-preferences/postcron-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/postcron-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/postcron/data-license/postcron-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/postcron-data-license.yml
coverage:
  checked: '2026-08-13'
  detail: Postcron ships only an end-user scheduling app — there is no developer portal, API reference, spec, SDK or webhook surface anywhere on postcron.com, and the two hosts that do answer (postcron.com/api/ and api.postcron.com/api/v1/) are the web app's own undocumented backends, which reject every unauthenticated call with "You need send a token".
  evidence:
  - status: 404
    url: https://postcron.com/en/api
  - status: 401
    url: https://postcron.com/api/
  - status: 404
    url: https://api.postcron.com/openapi.json
  - status: 404
    url: https://postcron.com/.well-known/agent-card.json
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Postcron is a social media scheduling and publishing tool that lets marketers, agencies, and small businesses plan, schedule, and automatically publish content across Instagram, Facebook, X (Twitter), LinkedIn, Pinterest, and TikTok from a single dashboard. It supports bulk uploading up to 1,000 posts from Excel or Google Docs, multi-account and team management, automatic image watermarking, a browser extension, and mobile apps for iOS and Android. Originally a Y Combinator / 500 Global-backed startup, Postcron is a consumer- and SMB-facing publishing product; it exposes an internal application API used by its own clients but does not publish a documented public developer API, OpenAPI specification, SDKs, or a developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/postcron.png
layout: provider
modified: '2026-08-13'
name: Postcron
nav: Providers
network: true
overview: 'Postcron is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social Media, Social Media Scheduling, Publishing, and Marketing.


  Postcron''s developer surface includes engineering blog, pricing, signup flow, documentation, and 16 more developer resources.'
plans:
- name: Postcron Plans Pricing
  plan_count: 0
  slug: postcron-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Postcron Rate Limits
  slug: postcron-rate-limits
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 17.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.12
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 17.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/postcron/postcron-2026-09-02T151826.png
security:
- kind: domain-security
  name: Postcron Domain Security
  slug: postcron-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: postcron
tags:
- Company
- Social Media
- Social Media Scheduling
- Publishing
- Marketing
- Content Management
- Software-as-a-Service
- Scheduling
- Automation
website: https://postcron.com
---
