---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/chapter/security/chapter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chapter-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://askchapter.org
- group: company
  title: Chapter Magazine
  type: Blog
  url: https://askchapter.org/magazine
- group: commercial
  title: ''
  type: TermsOfService
  url: https://askchapter.org/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://askchapter.org/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/chapter/terms/chapter-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chapter-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chapter/privacy/chapter-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chapter-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chapter/eligibility/chapter-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chapter-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/chapter/ai-preferences/chapter-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/chapter-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/chapter/data-license/chapter-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chapter-data-license.yml
created: '2026-07-17'
description: Chapter is a technology-driven Medicare advisory service (parent company Memoir, Inc.; insurance services via Chapter Advisory, LLC) that helps older Americans navigate retirement healthcare. Licensed advisors and self-service tools compare and enroll consumers across all major Medicare carriers nationwide, representing 50 organizations offering more than 15,000 products, and serving 500,000+ enrollees with a 4.9/5 rating across 6,700+ reviews. Chapter is HIPAA compliant, BBB accredited, and also ships a consumer OTC benefits app. Founded 2020 in New York City; backed by Addition. This is a consumer healthtech company with no public developer/API surface at the time of enrichment.
image: https://askchapter.org/site-preview.png
layout: provider
modified: '2026-07-18'
name: Chapter
nav: Providers
network: true
overview: 'Chapter is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Medicare, Insurance, and Health Insurance.


  Chapter''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.19
      facet: regulatory
      mean: 16.6
      score: 8.7
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.48
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chapter/chapter-2026-07-25T205053.png
security:
- kind: domain-security
  name: Chapter Domain Security
  slug: chapter-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: chapter
tags:
- Company
- Health Tech
- Medicare
- Insurance
- Health Insurance
- Senior Care
- Retirement
- Consumer Health
website: https://askchapter.org
---
