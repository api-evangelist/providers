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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/sync-socials-com/llms/sync-socials-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sync-socials-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/sync-socials-com/well-known/sync-socials-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sync-socials-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sync-socials-com/hosts/sync-socials-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sync-socials-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sync-socials-com/vendors/sync-socials-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sync-socials-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.sync-socials.com/terms
- group: operate
  title: ''
  type: Support
  url: https://sync-socials.com/help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.sync-socials.com/privacy
- group: start
  title: ''
  type: Login
  url: https://app.sync-socials.com/login
- group: auth
  href: https://artifacts.apis.io/sync-socials-com/security/sync-socials-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sync-socials-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sync-socials.com/
coverage:
  checked: '2026-11-26'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 0
    url: https://api.sync-socials.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: Sync Socials is an AI-powered social media scheduler and automation platform that lets users create content with AI, schedule posts, and manage multiple social accounts from a single workspace. It offers integration with AI agents via MCP and provides a free 7‑day trial. The service aims to streamline social media management for businesses and creators.
image: https://sync-socials.com/assets/og-home-v3.png
layout: provider
modified: '2026-11-26'
name: Sync Socials
nav: Providers
network: true
overview: 'Sync Socials is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Social Media, Scheduler, and Automation.


  Sync Socials'' developer surface includes support and 9 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 12.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.11
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sync Socials Domain Security
  slug: sync-socials-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: sync-socials-com
tags:
- Company
- Artificial Intelligence
- Social Media
- Scheduler
- Automation
website: https://sync-socials.com/
---
