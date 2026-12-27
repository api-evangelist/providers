---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Aim Journal fitness platform providing workout logging and AI personalization.
  name: Aim Journal API
  slug: aim-journal-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/aim-journal-com/authentication/aim-journal-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aim-journal-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/aim-journal-com/llms/aim-journal-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aim-journal-com-llms.txt
- group: other
  href: https://artifacts.apis.io/aim-journal-com/hosts/aim-journal-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aim-journal-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/aim-journal-com/vendors/aim-journal-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aim-journal-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aim-journal-com/security/aim-journal-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aim-journal-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aim-journal.com/
- group: docs
  title: ''
  type: Documentation
  url: https://aim-journal.com/guides/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aim-journal.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://aim-journal.com/support/
- group: other
  href: https://artifacts.apis.io/aim-journal-com/privacy/aim-journal-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aim-journal-com-privacy-policy.yml
coverage:
  checked: '2026-11-01'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://aim-journal.com/guides/en/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-01'
description: AIm Workout Journal is an AI‑powered fitness tracking platform that lets users log workouts, set goals, and receive personalized training programs via Claude or ChatGPT. Users sign up with an email link, connect their AI assistant, and the service records each set, offering charts, progress maps, and data export options. The app runs on the Model Context Protocol (MCP) enabling seamless read/write access for AI assistants, with automatic daily backups and secure data handling.
image: https://aim-journal.com/og/landing-en.png
layout: provider
modified: '2026-11-01'
name: AIm Workout Journal
nav: Providers
network: true
overview: 'AIm Workout Journal is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fitness, Artificial Intelligence, Workouts, Health, and Personalization.


  AIm Workout Journal''s developer surface includes authentication, documentation, support, and 7 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 14.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.6
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 13.6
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
screenshot: https://apis.io/screenshots/aim-journal-com/aim-journal-com-2026-12-08T092153.png
security:
- kind: authentication
  name: AIm Workout Journal Authentication
  slug: aim-journal-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AIm Workout Journal Domain Security
  slug: aim-journal-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aim-journal-com
tags:
- Fitness
- Artificial Intelligence
- Workouts
- Health
- Personalization
website: https://aim-journal.com/
---
