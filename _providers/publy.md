---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
- group: company
  title: ''
  type: Website
  url: https://publy.co
- group: commercial
  title: ''
  type: TermsOfService
  url: https://publy.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://publy.co/policy
- group: operate
  title: ''
  type: Support
  url: https://publy.co/support/customer-service
- group: auth
  href: https://artifacts.apis.io/publy/security/publy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/publy-domain-security.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://publy.co/free-trial
- group: start
  title: ''
  type: SignUp
  url: https://publy.co/signup
- group: commercial
  href: https://artifacts.apis.io/publy/plans/publy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/publy-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/publy/llms/publy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/publy-llms.txt
- group: commercial
  href: https://artifacts.apis.io/publy/terms/publy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/publy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/publy/privacy/publy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/publy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/publy/eligibility/publy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/publy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/publy/ai-preferences/publy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/publy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/publy/data-license/publy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/publy-data-license.yml
coverage:
  checked: '2026-08-13'
  detail: PUBLY ships only a Korean consumer career-membership web/app product — publy.co returns hard 404s for /openapi.json, /graphql, /apis.json and every /.well-known/ path, api./docs./developer. subdomains do not resolve at all, and robots.txt exposes only an undocumented internal app backend (Disallow /api/**), so there is no developer program to profile.
  evidence:
  - status: 404
    url: https://publy.co/openapi.json
  - status: 404
    url: https://publy.co/.well-known/agent-card.json
  - status: 404
    url: https://publy.co/.well-known/security.txt
  - status: 200
    url: https://publy.co/robots.txt
  - status: 200
    url: https://publy.co/free-trial
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: PUBLY is a Korean career-development and content membership platform operated by NEWNEEK Co., Ltd. (뉴닉). It offers a subscription-based Career Membership giving working professionals access to curated career content, series, templates and job-transition guides, personalized daily recommendations by career stage, an AI feature (Perdy, beta), and a newsletter. It was surfaced as a portfolio company of 500 Global and added to the API Evangelist network; PUBLY publishes a consumer web product and does not expose a public developer API, so this profile carries identity and security-posture signal only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/publy.png
layout: provider
modified: '2026-08-13'
name: PUBLY
nav: Providers
network: true
overview: 'PUBLY is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Content, Media, Careers, and Membership.


  PUBLY''s developer surface includes support, pricing, signup flow, and 11 more developer resources.'
plans:
- name: PUBLY Plans Pricing
  plan_count: 2
  slug: publy-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 20.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.11
  coverage:
    artifact_dirs: 13
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 19.1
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
screenshot: https://apis.io/screenshots/publy/publy-2026-09-02T152315.png
security:
- kind: domain-security
  name: PUBLY Domain Security
  slug: publy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: publy
tags:
- Company
- Content
- Media
- Careers
- Membership
- Subscription
- Newsletters
- Professional Development
- South Korea
website: https://publy.co
---
