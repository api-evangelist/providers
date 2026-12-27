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
    error_semantics: documented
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
  score: 5.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.pepper.inc/
- group: company
  title: ''
  type: Blog
  url: https://www.pepper.inc/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pepper.inc/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pepper.inc/privacy/
- group: start
  title: ''
  type: SignUp
  url: https://www.pepper.inc/book-a-demo/
- group: start
  title: ''
  type: Login
  url: https://www.pepper.inc/login/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/peppercontent
- group: auth
  href: https://artifacts.apis.io/pepper-content/security/pepper-content-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pepper-content-domain-security.yml
- group: design
  href: https://artifacts.apis.io/pepper-content/conventions/pepper-content-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pepper-content-conventions.yml
- group: design
  href: https://artifacts.apis.io/pepper-content/errors/pepper-content-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pepper-content-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pepper-content/lifecycle/pepper-content-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pepper-content-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pepper-content/conformance/pepper-content-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pepper-content-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/pepper-content/plans/pepper-content-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pepper-content-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pepper-content/rate-limits/pepper-content-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pepper-content-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/pepper-content/llms/pepper-content-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pepper-content-llms.txt
- group: commercial
  href: https://artifacts.apis.io/pepper-content/terms/pepper-content-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pepper-content-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pepper-content/privacy/pepper-content-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pepper-content-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pepper-content/eligibility/pepper-content-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pepper-content-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pepper-content/ai-preferences/pepper-content-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pepper-content-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pepper-content/data-license/pepper-content-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pepper-content-data-license.yml
coverage:
  checked: '2026-08-13'
  detail: Pepper's own API gateway at hub.peppercontent.io serves an openapi.json route for pepper-editor-service, but it answers 401 UnauthorizedException "Session Expired" to anyone without an active Pepper product session, and there is no developer portal, documentation page or signup anywhere on pepper.inc to obtain one.
  evidence:
  - status: 401
    url: https://hub.peppercontent.io/pepper-editor-service/openapi.json
  - status: 200
    url: https://hub.peppercontent.io/pepper-editor-service
  - status: 200
    url: https://platform.pepper.inc/openapi.json
  - status: 404
    url: https://www.pepper.inc/openapi.json
  reason: customer-only-docs
  state: gated
created: '2026-07-17'
description: Pepper (formerly Pepper Content, peppercontent.io, now pepper.inc) is a content-led growth platform that combines content strategy, AI technology, and a network of subject-matter-expert creators to help brands build predictable organic growth across search (SEO), generative-engine optimization (GEO), social, and creative. Its offerings span SEO/GEO visibility, expert-produced content (ebooks, whitepapers, blogs, thought leadership), creative and video production, and agentic AI workflows that automate content operations. The company reports serving 2,500+ brands including Amazon, Google, Atlassian, and HSBC. It is backed by Bessemer Venture Partners. Pepper runs a real first-party API gateway at hub.peppercontent.io (Kong 3.6.1) fronting a pepper-editor-service, a user-service and an atlas-service, and its openapi.json route exists but answers 401 "Session Expired" to anyone without a product session — so the contract is gated, not absent. Pepper publishes no developer portal,
  no documentation, no SDK, no pricing and no /.well-known discovery document; the only publicly documented integration surface is a single Zapier trigger, and access is granted through a sales demo.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pepper-content.png
layout: provider
modified: '2026-08-13'
name: Pepper Content
nav: Providers
network: true
overview: 'Pepper Content is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Content Marketing, SEO, and Generative Engine Optimization.


  Pepper Content''s developer surface includes engineering blog, signup flow, and 18 more developer resources.'
plans:
- name: Pepper Content Plans Pricing
  plan_count: 0
  slug: pepper-content-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Pepper Content Rate Limits
  slug: pepper-content-rate-limits
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 16.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.17
  coverage:
    artifact_dirs: 20
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 16.2
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pepper-content/pepper-content-2026-09-02T151021.png
security:
- kind: domain-security
  name: Pepper Content Domain Security
  slug: pepper-content-domain-security
  summary_line: TLSv1.3 · HSTS
slug: pepper-content
tags:
- Company
- Artificial Intelligence
- Content Marketing
- SEO
- Generative Engine Optimization
- Content Strategy
- Creative
- Marketing
- Content
- Platform
- Freelance
website: https://www.pepper.inc/
---
