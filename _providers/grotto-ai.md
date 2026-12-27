---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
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
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://grotto.ai/
- group: company
  title: ''
  type: Blog
  url: https://grotto.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://grotto.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://grotto.ai/privacy-policy
- group: auth
  href: https://artifacts.apis.io/grotto-ai/security/grotto-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/grotto-ai-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.grotto.ai/
- group: auth
  href: https://artifacts.apis.io/grotto-ai/security/grotto-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grotto-ai-domain-security.yml
- group: company
  title: ''
  type: About
  url: https://grotto.ai/about-us
- group: company
  title: ''
  type: Press
  url: https://grotto.ai/press
- group: other
  title: ''
  type: CaseStudies
  url: https://grotto.ai/use-cases/weidner
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/grotto
- group: operate
  title: ''
  type: Contact
  url: mailto:info@grotto.ai
- group: commercial
  href: https://artifacts.apis.io/grotto-ai/plans/grotto-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/grotto-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/grotto-ai/rate-limits/grotto-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/grotto-ai-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/grotto-ai/llms/grotto-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/grotto-ai-llms.txt
- group: commercial
  href: https://artifacts.apis.io/grotto-ai/terms/grotto-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/grotto-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/grotto-ai/privacy/grotto-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/grotto-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/grotto-ai/compliance/grotto-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/grotto-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/grotto-ai/eligibility/grotto-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/grotto-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/grotto-ai/ai-preferences/grotto-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/grotto-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/grotto-ai/data-license/grotto-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/grotto-ai-data-license.yml
coverage:
  checked: '2026-08-14'
  detail: Grotto sells a demo-led leasing-coaching product with no developer surface at all — its own sitemap.xml lists twelve marketing pages and nothing else, /docs, /api, /developers and /pricing all 404, no api./docs./developer. subdomain resolves in DNS, and the product itself runs as per-customer web-app tenants (demo.grotto.ai, a Solara Python app) that publish no endpoints, spec or webhook catalog.
  evidence:
  - status: 200
    url: https://grotto.ai/sitemap.xml
  - status: 404
    url: https://grotto.ai/developers
  - status: 404
    url: https://grotto.ai/openapi.json
  - status: 404
    url: https://grotto.ai/.well-known/agent-card.json
  - status: 404
    url: https://demo.grotto.ai/openapi.json
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Grotto AI is an AI sales-coaching platform purpose-built for the multifamily apartment leasing industry. Founded by former EvolutionIQ leaders Nick Deveau (CEO) and Ben Epstein (CTO), Grotto delivers real-time call guidance, tour and call coaching, and prospect-lifecycle support across email and text that help leasing agents handle objections, book tours, and convert more leads to recover net operating income and asset value. The platform works alongside multifamily systems such as Entrata, Funnel, and Yardi and is used by operators including Weidner Apartment Homes and Hillpointe. Grotto is SOC 2 Type II and ISO 27701 certified and Fair Housing compliant. It is backed by ICONIQ. Grotto does not publish a public developer API, SDK, or documentation surface; it is a demo-led enterprise SaaS product.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/grotto-ai.png
layout: provider
modified: '2026-08-14'
name: Grotto AI
nav: Providers
network: true
overview: 'Grotto AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Multifamily, Leasing, and Sales Coaching.


  Grotto AI''s developer surface includes engineering blog and 20 more developer resources.'
plans:
- name: Grotto AI Plans Pricing
  plan_count: 0
  slug: grotto-ai-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Grotto AI Rate Limits
  slug: grotto-ai-rate-limits
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 15.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.12
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 15.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/grotto-ai/grotto-ai-2026-07-25T220338.png
security:
- kind: domain-security
  name: Grotto AI Domain Security
  slug: grotto-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Grotto AI Trust Center
  slug: grotto-ai-trust-center
  summary_line: SOC 2 Type II, ISO 27701
slug: grotto-ai
tags:
- Company
- Artificial Intelligence
- Multifamily
- Leasing
- Sales Coaching
- PropTech
- Real Estate
- Conversation Intelligence
- Machine Learning
- Natural Language Processing
- Image Analysis
- Data Insights
website: https://grotto.ai/
---
