---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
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
- group: commercial
  href: https://artifacts.apis.io/impactyn-bv/plans/impactyn-bv-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/impactyn-bv-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/impactyn-bv/security/impactyn-bv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/impactyn-bv-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://impactyn.com
- group: company
  title: ''
  type: About
  url: https://impactyn.com/about
- group: operate
  title: ''
  type: Support
  url: https://impactyn.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://impactyn.com/tac
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://impactyn.com/privacy_policy
- group: agent
  href: https://artifacts.apis.io/impactyn-bv/llms/impactyn-bv-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/impactyn-bv-llms.txt
- group: commercial
  href: https://artifacts.apis.io/impactyn-bv/terms/impactyn-bv-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/impactyn-bv-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/impactyn-bv/privacy/impactyn-bv-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/impactyn-bv-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/impactyn-bv/eligibility/impactyn-bv-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/impactyn-bv-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/impactyn-bv/ai-preferences/impactyn-bv-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/impactyn-bv-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/impactyn-bv/data-license/impactyn-bv-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/impactyn-bv-data-license.yml
coverage:
  checked: '2026-08-12'
  detail: Impactyn ships only end-user iOS/Android apps and a hosted brand console — every machine-readable contract path on impactyn.com (/openapi.json, /swagger.json, /graphql, /api-docs, /llms.txt, all nine /.well-known/ paths) returned a real 404, there is no GitHub organization or published package, and the partner console host in the site footer (admin.impactyn.com) resolves NOERROR with zero address records.
  evidence:
  - status: 404
    url: https://impactyn.com/openapi.json
  - status: 404
    url: https://impactyn.com/.well-known/agent-card.json
  - status: 404
    url: https://impactyn.com/graphql
  - status: 0
    url: http://admin.impactyn.com/home/login
  - status: 200
    url: https://impactyn.com/
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Impactyn B.V is an AI-powered crowd-marketing platform that turns authentic user-generated video reviews into brand marketing assets. Based in Cairo, Egypt, Impactyn connects brands with real customers who record genuine video testimonials, letting businesses leverage user-generated video content to increase visibility, credibility, and engagement. The platform is delivered primarily through consumer iOS and Android mobile apps plus a partner/brand web console, and was surfaced as a portfolio company of 500 Global. Founded by Mohamed Wahid and registered in Egypt under Commercial Register No. 18682, the company reports 51,000 consumer signups in its first year and sells brands a campaign-based service with a live views/engagement/ROI dashboard. No public API, developer portal, SDK, machine-readable specification or /.well-known/ document is published — verified by probe on 2026-08-12 — and the partner console host advertised on the website no longer resolves. This profile captures
  company identity, the domain-security posture, a verified well-known probe, and the absence of published pricing.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/impactyn-bv.png
layout: provider
modified: '2026-08-12'
name: Impactyn B.V
nav: Providers
network: true
overview: 'Impactyn B.V is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Video, User Generated Content, and Advertising.


  Impactyn B.V''s developer surface includes support and 12 more developer resources.'
plans:
- name: Impactyn B.V Plans Pricing
  plan_count: 0
  slug: impactyn-bv-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 12.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.71
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - egypt
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - mena
    - north-africa
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/impactyn-bv/impactyn-bv-2026-07-25T222142.png
security:
- kind: domain-security
  name: Impactyn B.V Domain Security
  slug: impactyn-bv-domain-security
  summary_line: TLSv1.3
slug: impactyn-bv
tags:
- Company
- Marketing
- Video
- User Generated Content
- Advertising
- Reviews
- Mobile
website: https://impactyn.com
---
