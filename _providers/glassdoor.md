---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
api_count: 2
apis:
- description: Historical REST API that exposed job listings, employer reviews, salary reports, and company metadata to approved partners. Required a partner ID and partner key as query parameters. The program stopp
  name: Glassdoor Partner API (Legacy)
  slug: partner-api-legacy
- description: Enterprise channel for distributing job postings from applicant tracking systems and programmatic recruitment platforms into Glassdoor. Access is contracted directly with Glassdoor / Indeed sales rath
  name: Glassdoor Job Distribution / ATS Integrations
  slug: job-distribution
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/glassdoor/plans/glassdoor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/glassdoor-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/glassdoor/rate-limits/glassdoor-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/glassdoor-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/glassdoor/finops/glassdoor-finops.yml
  title: ''
  type: FinOps
  url: finops/glassdoor-finops.yml
- group: auth
  href: https://artifacts.apis.io/glassdoor/security/glassdoor-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/glassdoor-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/glassdoor/security/glassdoor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glassdoor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.glassdoor.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.glassdoor.com/developer/index.htm
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/glassdoor.com
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Glassdoor
created: '2026-05-23'
description: Glassdoor is an online platform for company reviews, salary reports, and job listings, now part of Recruit Holdings (alongside Indeed) and tightly integrated with the broader Workday talent ecosystem. Historically Glassdoor offered a public Partner Job Search / Employer Reviews API (api.glassdoor.com/api/api.htm), but the program was closed to new applications in 2021 and active integrations require an existing partner relationship. Current API access is enterprise sales-led for ATS, programmatic recruitment, and employer-brand partners. No self-serve developer portal is active today.
finops:
- has_sources: false
  method: generated
  name: Glassdoor Finops
  primary_unit: ''
  service_category: API
  slug: glassdoor-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/glassdoor.png
layout: provider
modified: '2026-05-23'
name: Glassdoor
nav: Providers
network: true
overview: 'Glassdoor is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Employer Reviews, Job Search, Salaries, Recruiting, and Employer Branding.


  Glassdoor''s developer surface includes documentation and 8 more developer resources.'
plans:
- name: Glassdoor Plans Pricing
  plan_count: 1
  slug: glassdoor-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 2
  name: Glassdoor Rate Limits
  slug: glassdoor-rate-limits
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 15.1
      score: 15.6
      weight: 0.15
    base: 11.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.97
  coverage:
    artifact_dirs: 8
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 12.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/glassdoor/glassdoor-2026-06-20T181902.png
security:
- kind: domain-security
  name: Glassdoor Domain Security
  slug: glassdoor-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Glassdoor Vulnerability Disclosure
  slug: glassdoor-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: glassdoor
tags:
- Employer Reviews
- Job Search
- Salaries
- Recruiting
- Employer Branding
website: https://www.glassdoor.com/
---
