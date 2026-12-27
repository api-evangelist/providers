---
access_model:
  confidence: low
  gated: private
  gated_source:
  - apis
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Placeholder entry — FTI Consulting publishes no public API. The scaffolded hosts developer.fticonsulting.com and api.fticonsulting.com do not resolve (DNS NXDOMAIN, probed 2026-09-17), so the former D
  name: FTI Consulting API
  provenance: unpublished
  slug: fti-consulting-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/fti-consulting/plans/fti-consulting-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fti-consulting-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fti-consulting/rate-limits/fti-consulting-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fti-consulting-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fti-consulting/finops/fti-consulting-finops.yml
  title: ''
  type: FinOps
  url: finops/fti-consulting-finops.yml
- group: auth
  href: https://artifacts.apis.io/fti-consulting/security/fti-consulting-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fti-consulting-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fti-consulting
- group: company
  title: ''
  type: Website
  url: https://www.fticonsulting.com
- group: company
  title: ''
  type: Blog
  url: https://www.fticonsulting.com/insights
- group: agent
  href: https://artifacts.apis.io/fti-consulting/llms/fti-consulting-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fti-consulting-llms.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fticonsulting.com/about/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fticonsulting.com/about/legal
- group: commercial
  href: https://artifacts.apis.io/fti-consulting/terms/fti-consulting-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fti-consulting-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fti-consulting/privacy/fti-consulting-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fti-consulting-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fti-consulting/eligibility/fti-consulting-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fti-consulting-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fti-consulting/ai-preferences/fti-consulting-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fti-consulting-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fti-consulting/data-license/fti-consulting-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fti-consulting-data-license.yml
coverage:
  checked: '2026-09-17'
  detail: 'FTI Consulting is a professional-services advisory firm with no developer program: the scaffolded developer.fticonsulting.com and api.fticonsulting.com hosts are DNS NXDOMAIN, www.fticonsulting.com and the Technology segment site www.ftitechnology.com 404 every spec and /.well-known/ path, the 5,382-URL sitemap and the firm''s own llms.txt list no API or developer page, and the fticonsulting GitHub org has zero public repositories.'
  evidence:
  - status: 0
    url: https://developer.fticonsulting.com/docs
  - status: 0
    url: https://api.fticonsulting.com/openapi.json
  - status: 404
    url: https://www.fticonsulting.com/openapi.json
  - status: 404
    url: https://www.fticonsulting.com/.well-known/api-catalog
  - status: 200
    url: https://www.fticonsulting.com/llms.txt
  - status: 404
    url: https://www.ftitechnology.com/developers
  reason: no-developer-program
  state: none
created: '2026-04-19'
description: 'FTI Consulting is a global business advisory firm (NYSE: FCN, Fortune 1000) working in corporate finance and restructuring, economic consulting, forensic and litigation consulting, strategic communications and technology (e-discovery and information governance). Engagements are bespoke professional services; the firm publishes no public developer program, API reference or machine-readable contract. The only agent-facing document it serves is an llms.txt site index on www.fticonsulting.com.'
finops:
- has_sources: true
  method: generated
  name: FTI Consulting Finops
  primary_unit: ''
  service_category: Professional Services
  slug: fti-consulting-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fti-consulting.png
layout: provider
modified: '2026-09-17'
name: FTI Consulting
nav: Providers
network: true
overview: 'FTI Consulting publishes no API. The 1 entry listed on the [APIs.io](https://apis.io/) network are product areas recorded for completeness, each marked as not an API. Tagged areas include Consulting, Economics, Financial Advisory, Professional Services, and Restructuring.


  FTI Consulting''s developer surface includes engineering blog and 14 more developer resources.'
plans:
- name: FTI Consulting Plans Pricing
  plan_count: 1
  slug: fti-consulting-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 1
  name: FTI Consulting Rate Limits
  slug: fti-consulting-rate-limits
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
    artifact_dirs: 16
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 73.2
    operational_transparency: 4.8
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
screenshot: https://apis.io/screenshots/fti-consulting/fti-consulting-2026-06-20T181607.png
security:
- kind: domain-security
  name: FTI Consulting Domain Security
  slug: fti-consulting-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fti-consulting
tags:
- Consulting
- Economics
- Financial Advisory
- Professional Services
- Restructuring
- Forensic Accounting
website: https://www.fticonsulting.com
---
