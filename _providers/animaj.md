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
- group: other
  href: https://artifacts.apis.io/animaj/hosts/animaj-hosts.yml
  title: ''
  type: Hosts
  url: hosts/animaj-hosts.yml
- group: other
  href: https://artifacts.apis.io/animaj/vendors/animaj-vendors.yml
  title: ''
  type: Vendors
  url: vendors/animaj-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.animaj.com/news
- group: start
  title: ''
  type: Login
  url: https://www.animaj.com/screening-room/login
- group: auth
  href: https://artifacts.apis.io/animaj/security/animaj-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/animaj-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.animaj.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.animaj.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.animaj.com/terms-of-use
- group: commercial
  href: https://artifacts.apis.io/animaj/terms/animaj-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/animaj-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/animaj/privacy/animaj-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/animaj-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/animaj/eligibility/animaj-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/animaj-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/animaj/ai-preferences/animaj-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/animaj-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/animaj/data-license/animaj-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/animaj-data-license.yml
coverage:
  checked: 2026-09-25
  detail: Screening room login page requires authentication, blocking API discovery
  evidence:
  - status: 200
    url: https://www.animaj.com/screening-room/login
  reason: partner-login
  state: gated
created: '2026-09-24'
description: Animaj is a technology company focused on providing innovative solutions in the animal health and welfare sector. The company aims to leverage data-driven platforms to improve animal care, monitoring, and management for farms, veterinary practices, and pet owners. Through its API offerings, Animaj enables integration of real-time health metrics, environmental data, and analytics to support better decision-making and enhance overall animal well-being across various industries.
image: https://cdn.prod.website-files.com/651c3d5aee92eea77fca1509/652d340f40eafe92f23ffe5c_animaj-preview-illustration.webp
layout: provider
modified: '2026-09-24'
name: Animaj
nav: Providers
network: true
overview: Animaj is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Animal Health, Data Platform, Software-as-a-Service, and Innovation.
random_paper: 24
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.12
  coverage:
    artifact_dirs: 13
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 41.1
    operational_transparency: 0.0
  previous_composite: 12.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/animaj/animaj-2026-10-11T094054.png
security:
- kind: domain-security
  name: Animaj Domain Security
  slug: animaj-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: animaj
tags:
- Animal Health
- Data Platform
- Software-as-a-Service
- Innovation
website: https://www.animaj.com
---
