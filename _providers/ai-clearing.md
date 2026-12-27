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
  url: https://www.aiclearing.com/
- group: company
  title: ''
  type: About
  url: https://www.aiclearing.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.aiclearing.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.aiclearing.com/news
- group: operate
  title: ''
  type: Support
  url: https://www.aiclearing.com/contact
- group: other
  title: ''
  type: CaseStudies
  url: https://www.aiclearing.com/case-studies
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aiclearing.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aiclearing.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AI-Clearing
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ai-clearing/
- group: start
  title: ''
  type: Login
  url: https://core.aiclearing.com/
- group: design
  href: https://artifacts.apis.io/ai-clearing/conformance/ai-clearing-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ai-clearing-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ai-clearing/conformance/ai-clearing-conformance.yml
  title: ''
  type: Compliance
  url: conformance/ai-clearing-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ai-clearing/security/ai-clearing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ai-clearing-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ai-clearing/llms/ai-clearing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ai-clearing-llms.txt
- group: commercial
  href: https://artifacts.apis.io/ai-clearing/plans/ai-clearing-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ai-clearing-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ai-clearing/rate-limits/ai-clearing-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ai-clearing-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ai-clearing/terms/ai-clearing-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ai-clearing-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ai-clearing/privacy/ai-clearing-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ai-clearing-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ai-clearing/eligibility/ai-clearing-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ai-clearing-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ai-clearing/ai-preferences/ai-clearing-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ai-clearing-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ai-clearing/data-license/ai-clearing-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ai-clearing-data-license.yml
coverage:
  checked: '2026-09-13'
  detail: 'AI Clearing sells CORE as an end-user SaaS web application and publishes nothing for developers: its 54-URL sitemap has no developer, API, integrations or pricing page, the CORE app host answers a Cloudflare bot challenge on every API-shaped path, and the one docs subdomain that resolves (docs.aiclearing.com) refuses public connections entirely.'
  evidence:
  - status: 200
    url: https://www.aiclearing.com/sitemap.xml
  - status: 404
    url: https://www.aiclearing.com/openapi.json
  - status: 403
    url: https://core.aiclearing.com/openapi.json
  - status: 0
    url: https://docs.aiclearing.com/
  reason: no-developer-program
  state: none
created: '2026-09-13'
description: 'AI Clearing is an AI-native construction progress tracking and quality control company founded in 2020, headquartered in Austin, Texas with an R&D center in Warsaw, Poland. Its CORE platform ingests drone imagery, ground-level mobile capture, CAD/BIM models and project schedules (including Primavera P6) and returns automated progress, productivity and quality analytics through interactive dashboards, a 3D digital twin and an agentic assistant (Clara), serving contractors and asset owners across solar, pipelines, transmission, highways, railways and airports. As of this profiling round the company publishes no public developer program, API reference or machine-readable contract: the CORE application at core.aiclearing.com is a customer-only single-page app behind a Cloudflare bot challenge, and docs.aiclearing.com does not answer public requests.'
image: https://cdn.prod.website-files.com/679889f10197fecac457e3ac/6798dc4cfc0f75e2e6dc471c_Open%20graph%20Home.avif
layout: provider
modified: '2026-09-13'
name: AI Clearing
nav: Providers
network: true
overview: 'AI Clearing is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Construction Technology, Artificial Intelligence, and Computer Vision.


  AI Clearing''s developer surface includes engineering blog, support, and 20 more developer resources.'
plans:
- name: AI Clearing Plans Pricing
  plan_count: 0
  slug: ai-clearing-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: AI Clearing Rate Limits
  slug: ai-clearing-rate-limits
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 13.2
      score: 16.8
      weight: 0.15
    base: 19.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.24
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 20.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 16.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ai-clearing/ai-clearing-2026-10-11T093216.png
security:
- kind: domain-security
  name: AI Clearing Domain Security
  slug: ai-clearing-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ai-clearing
tags:
- Company
- Construction
- Construction Technology
- Artificial Intelligence
- Computer Vision
- Drones
- Geospatial
- Digital Twin
- Progress Tracking
- Quality Control
- Renewable Energy
- Infrastructure
website: https://www.aiclearing.com/
---
