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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference (not found) for Recordo platform
  name: Recordo API
  slug: recordo-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/recordo-app/mcp/recordo-app-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/recordo-app-hosted-mcp.yml
- group: other
  href: https://artifacts.apis.io/recordo-app/hosts/recordo-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/recordo-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/recordo-app/vendors/recordo-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/recordo-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/recordo-app/security/recordo-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recordo-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://recordo.app/
- group: docs
  title: ''
  type: Documentation
  url: https://recordo.app/en/
- group: start
  title: ''
  type: GettingStarted
  url: https://recordo.app/en/how-it-works/
- group: company
  title: ''
  type: Blog
  url: https://recordo.app/en/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://recordo.app/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://recordo.app/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/recordo-app/terms/recordo-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/recordo-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/recordo-app/privacy/recordo-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/recordo-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/recordo-app/eligibility/recordo-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/recordo-app-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/recordo-app/ai-preferences/recordo-app-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/recordo-app-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/recordo-app/data-license/recordo-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/recordo-app-data-license.yml
created: '2026-10-30'
description: Recordo provides an AI‑powered second‑brain platform designed specifically for people with ADHD. It helps users capture thoughts via voice, text, or photos, then automatically organizes them into tasks, schedules, and routines. Features include brain‑dump capture, task breakdown, Eisenhower matrix prioritization, Pomodoro timer, visual timer, time‑blindness test, dopamine‑menu, and integrations with AI assistants like ChatGPT and Claude. The service emphasizes privacy‑first principles, with no data selling or ads, and offers a web app, mobile apps for iOS and Android, and a console for desktop use. It aims to reduce overwhelm, improve focus, and support habit formation for neurodivergent users.
layout: provider
modified: '2026-10-30'
name: recordo-app
nav: Providers
network: true
overview: 'recordo-app is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Productivity, ADHD, and Mental Health.


  recordo-app''s developer surface includes documentation, getting-started guide, engineering blog, and 12 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 16.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.99
  coverage:
    artifact_dirs: 15
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 56.7
    operational_transparency: 0.0
  previous_composite: 16.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/recordo-app/recordo-app-2026-11-03T142049.png
security:
- kind: domain-security
  name: recordo-app Domain Security
  slug: recordo-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: recordo-app
tags:
- Company
- Artificial Intelligence
- Productivity
- ADHD
- Mental Health
website: https://recordo.app/
---
