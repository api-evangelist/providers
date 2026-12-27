---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://rankscience.com/
- group: company
  title: ''
  type: Blog
  url: https://www.rankscience.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.rankscience.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rankscience.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rankscience.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rankscience
- group: agent
  href: https://artifacts.apis.io/rankscience/llms/rankscience-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rankscience-llms.txt
- group: auth
  href: https://artifacts.apis.io/rankscience/security/rankscience-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rankscience-domain-security.yml
- group: design
  href: https://artifacts.apis.io/rankscience/lifecycle/rankscience-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rankscience-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/rankscience/plans/rankscience-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rankscience-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rankscience/rate-limits/rankscience-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rankscience-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rankscience/terms/rankscience-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rankscience-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rankscience/privacy/rankscience-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rankscience-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/rankscience/data-license/rankscience-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rankscience-data-license.yml
coverage:
  checked: '2026-08-13'
  detail: RankScience is now an SEO/AI-visibility services agency on a Webflow marketing site with no developer program; the platform-era hosts api.rankscience.com and dashboard.rankscience.com still resolve to Cloudflare but return 530 origin errors, and status.rankscience.com redirects to an inactive Statuspage.
  evidence:
  - status: 530
    url: https://api.rankscience.com/openapi.json
  - status: 404
    url: https://www.rankscience.com/openapi.json
  - status: 404
    url: https://www.rankscience.com/.well-known/agent-card.json
  - status: 200
    url: https://status.rankscience.com/
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: RankScience is a San Francisco based SEO and AI-visibility agency (RankScience LLC) that helps startups, SaaS companies, and enterprises grow search traffic through foundational and technical SEO, strategic content, and link building, alongside next-generation AI-search optimization services (Generative Engine Optimization, Large Language Model Optimization, and Answer Engine Optimization) for platforms like ChatGPT, Claude, and Perplexity. It began as a YC-backed SEO A/B testing platform and now operates as a services agency. RankScience does not currently publish a public developer API, SDKs, or API documentation; this profile captures its public web and AI-discovery surface (a published /llms.txt and domain security posture).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rankscience.png
layout: provider
modified: '2026-08-13'
name: RankScience
nav: Providers
network: true
overview: 'RankScience is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise Saas, SEO, AI Visibility, and Generative Engine Optimization.


  RankScience''s developer surface includes engineering blog, support, and 12 more developer resources.'
plans:
- name: RankScience Plans Pricing
  plan_count: 0
  slug: rankscience-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: RankScience Rate Limits
  slug: rankscience-rate-limits
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.28
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 12.3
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
screenshot: https://apis.io/screenshots/rankscience/rankscience-2026-09-02T152847.png
security:
- kind: domain-security
  name: RankScience Domain Security
  slug: rankscience-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rankscience
tags:
- Company
- Enterprise Saas
- SEO
- AI Visibility
- Generative Engine Optimization
- Content Marketing
- Marketing Agency
website: https://rankscience.com/
---
