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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Beekeeper platform, providing endpoints for frontline communication and task management.
  name: Beekeeper API
  slug: beekeeper-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/beekeeper-io/llms/beekeeper-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beekeeper-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/beekeeper-io/well-known/beekeeper-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/beekeeper-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/beekeeper-io/hosts/beekeeper-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/beekeeper-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/beekeeper-io/vendors/beekeeper-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/beekeeper-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/beekeeper-io/packages/beekeeper-io-packages.yml
  title: ''
  type: SDKs
  url: packages/beekeeper-io-packages.yml
- group: build
  href: https://artifacts.apis.io/beekeeper-io/packages/beekeeper-io-packages.yml
  title: ''
  type: Packages
  url: packages/beekeeper-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.beekeeper.io/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.lumapps.com/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.beekeeper.io/
- group: auth
  title: ''
  type: Security
  url: https://www.lumapps.com/platform/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.beekeeper.io/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.lumapps.com/insights/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.beekeeper.io/hc/en-us/categories/22152542237852-Admins-Getting-Started-With-The-App
- group: docs
  title: ''
  type: Documentation
  url: https://help.beekeeper.io/
- group: auth
  href: https://artifacts.apis.io/beekeeper-io/security/beekeeper-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/beekeeper-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/beekeeper-io/security/beekeeper-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beekeeper-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lumapps.com/beekeeper
created: '2026-12-10'
description: Beekeeper provides a mobile‑first frontline communication and task‑management platform, now integrated into the LumApps AI Employee Hub. It connects workers on the shop‑floor, in retail, hospitality and other non‑desk environments with tools for messaging, scheduling, knowledge sharing and AI‑driven insights, all within a unified intranet experience.
image: https://cdn.prod.website-files.com/694159454607d4764c350591/6a025ba1ef4d4ee97b17589a_en-lumapps-modern-employee-intranet.jpg
layout: provider
modified: '2026-12-10'
name: Beekeeper
nav: Providers
network: true
overview: 'Beekeeper is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Frontline, Mobile platform, Workforce Communication, Digital workflow, and Intranet.


  Beekeeper''s developer surface includes support, engineering blog, getting-started guide, documentation, and 13 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 21.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.89
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 23.8
  previous_composite: 22.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Beekeeper Domain Security
  slug: beekeeper-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Beekeeper Trust Center
  slug: beekeeper-io-trust-center
  summary_line: trust center published
slug: beekeeper-io
tags:
- Frontline
- Mobile platform
- Workforce Communication
- Digital workflow
- Intranet
- AI Employee Hub
website: https://www.lumapps.com/beekeeper
---
