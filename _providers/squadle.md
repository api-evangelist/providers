---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://squadle.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.crunchtime.com/squadle — a different registrable domain (squadle.com -> crunchtime.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- group: other
  title: Crunchtime
  type: ParentCompany
  url: https://apis.io/providers/crunchtime/
- group: company
  title: ''
  type: Website
  url: https://squadle.com
- group: start
  title: ''
  type: Login
  url: https://hq.squadle.com/#/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.crunchtime.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.crunchtime.com/en/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.crunchtime.com/security
- group: design
  href: https://artifacts.apis.io/squadle/conformance/squadle-conformance.yml
  title: ''
  type: Conformance
  url: conformance/squadle-conformance.yml
- group: auth
  href: https://artifacts.apis.io/squadle/security/squadle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/squadle-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/squadle/terms/squadle-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/squadle-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/squadle/eligibility/squadle-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/squadle-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/squadle/data-license/squadle-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/squadle-data-license.yml
created: '2026-07-17'
description: Squadle is a food safety and operational compliance platform for multi-unit restaurant and foodservice operations. It combines IoT remote temperature monitoring (its Remote Temperature System) with digital food-safety checklists, shift management, and patented ZeroTouch technology that automates temperature logging and triggers corrective actions. The platform reports 3.3B+ completed tasks and 100M+ temperatures measured. Squadle was acquired by Crunchtime and now operates as part of the Crunchtime Operations Execution platform; the squadle.com domain redirects to crunchtime.com/squadle. No public API or developer platform is currently published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/squadle.png
layout: provider
modified: '2026-07-21'
name: Squadle
nav: Providers
network: true
overview: Squadle is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Safety, Restaurant Operations, Compliance, and IoT.
random_paper: 31
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    base: 14.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.18
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 37.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/squadle/squadle-2026-09-02T160638.png
security:
- kind: domain-security
  name: Squadle Domain Security
  slug: squadle-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: squadle
tags:
- Company
- Food Safety
- Restaurant Operations
- Compliance
- IoT
- Temperature Monitoring
- Digital Checklists
- Restaurant Technology
website: https://squadle.com
---
