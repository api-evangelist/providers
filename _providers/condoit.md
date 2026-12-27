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
  href: https://artifacts.apis.io/condoit/security/condoit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/condoit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://condoit.io/
- group: company
  title: ''
  type: Blog
  url: https://condoit.io/blog
- group: operate
  title: ''
  type: Support
  url: https://condoit.io/faqs
- group: start
  title: ''
  type: Login
  url: https://app.condoit.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://condoit.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://condoit.io/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/condoit/terms/condoit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/condoit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/condoit/privacy/condoit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/condoit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/condoit/eligibility/condoit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/condoit-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/condoit/ai-preferences/condoit-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/condoit-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/condoit/data-license/condoit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/condoit-data-license.yml
created: '2026-07-17'
description: Con.doit (condoit.io) is a digital platform for electrical contractors that turns field-captured electrical infrastructure data into recurring service revenue. Its mobile capture app collects on-site photos, thermal scans, and system data, then generates same-day infrared thermography reports, auto-updating single-line diagrams, asset tags, arc flash studies, and NFPA 70B preventive-maintenance programs. Con.doit is a FLIR Global Approved App and reports over 4.5 million electrical assets under management across 2,000+ critical facilities nationwide. No public API, developer portal, or OpenAPI specification is currently published; this profile is enriched from the public marketing surface only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/condoit.png
layout: provider
modified: '2026-07-18'
name: Con.doit
nav: Providers
network: true
overview: 'Con.doit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Electrical, Contractors, Field Service Management, and Facility Management.


  Con.doit''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.08
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 14.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/condoit/condoit-2026-07-25T210226.png
security:
- kind: domain-security
  name: Con.doit Domain Security
  slug: condoit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: condoit
tags:
- Company
- Electrical
- Contractors
- Field Service Management
- Facility Management
- Thermography
- NFPA 70B
- Asset Management
- Compliance
website: https://condoit.io/
---
