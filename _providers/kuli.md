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
  href: https://artifacts.apis.io/kuli/plans/kuli-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kuli-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kuli/rate-limits/kuli-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kuli-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/kuli/security/kuli-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kuli-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kuli.one
- group: company
  title: ''
  type: About
  url: https://kuli.one/about
- group: company
  title: ''
  type: Blog
  url: https://kuli.one/blog
- group: operate
  title: ''
  type: Contact
  url: https://kuli.one/contact
- group: operate
  title: ''
  type: Support
  url: https://kuli.one/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kuli.one/termsandconditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kuli.one/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kuliai
- group: other
  title: ''
  type: Glossary
  url: https://kuli.one/glossary
- group: build
  title: ''
  type: Tools
  url: https://kuli.one/tools
- group: agent
  href: https://artifacts.apis.io/kuli/llms/kuli-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kuli-llms.txt
coverage:
  checked: '2026-08-13'
  detail: Kuli ships only an end-user application — its sitemap's 66 URLs are marketing, blog, glossary and calculator pages with no developer, API or documentation entry, and the api/developer/developers/docs/mcp subdomains of kuli.one do not resolve at all; the one real HTTP API found, the Kuli Discovery app's own FastAPI backend, has its automatic /openapi.json and /docs deliberately disabled in production and answers 401 to anyone without an app session.
  evidence:
  - status: 200
    url: https://kuli.one/openapi.json
  - status: 200
    url: https://kuli.one/sitemap.xml
  - status: 404
    url: https://kuli-discovery-backend-prod.livelyocean-00d2887a.westeurope.azurecontainerapps.io/openapi.json
  - status: 401
    url: https://kuli-discovery-backend-prod.livelyocean-00d2887a.westeurope.azurecontainerapps.io/api/settings/profile
  - status: 200
    url: https://kuli.one/.well-known/agent-card.json
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Kuli is an AI agent for influencer marketing, built for consumer brands. It runs the full creator marketing lifecycle end to end — discovery, vetting, outreach, and reporting — so a small marketing team ships like a much larger one. Unlike platforms that filter creators on metadata such as follower counts and engagement rates, Kuli's agent watches actual creator videos frame by frame across TikTok and Instagram, assessing brand safety, content style, audience signals, and brand fit, then drafts personalized outreach in the brand's own voice and reports campaign ROI on a schedule. Founded in 2025 and headquartered in Levallois-Perret, Paris, Kuli is a Y Combinator company. As of this profile Kuli publishes no public API, developer portal, or SDKs — its only machine-readable surface is an llms.txt.
image: https://framerusercontent.com/assets/aUo3Rkr9XBqPsT5tjDnjU2NPzI.png
layout: provider
modified: '2026-08-13'
name: Kuli
nav: Providers
network: true
overview: 'Kuli is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Influencer Marketing, Marketing, Artificial Intelligence, and Creator Economy.


  Kuli''s developer surface includes engineering blog, support, tooling, and 11 more developer resources.'
plans:
- name: Kuli Plans Pricing
  plan_count: 0
  slug: kuli-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Kuli Rate Limits
  slug: kuli-rate-limits
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 10.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.73
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 9.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kuli/kuli-2026-07-25T224328.png
security:
- kind: domain-security
  name: Kuli Domain Security
  slug: kuli-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: kuli
tags:
- Company
- Influencer Marketing
- Marketing
- Artificial Intelligence
- Creator Economy
- Brand Safety
- Video Analysis
- Social Media
website: https://kuli.one
---
