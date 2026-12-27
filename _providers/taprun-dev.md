---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/taprun-dev/plans/taprun-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/taprun-dev-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/taprun-dev/changelog/taprun-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/taprun-dev-changelog.yml
- group: agent
  href: https://artifacts.apis.io/taprun-dev/llms/taprun-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/taprun-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/taprun-dev/hosts/taprun-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/taprun-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/taprun-dev/vendors/taprun-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/taprun-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/taprun-dev/security/taprun-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taprun-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://taprun.dev/
- group: company
  title: ''
  type: Blog
  url: https://taprun.dev/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://taprun.dev/pricing.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://taprun.dev/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://taprun.dev/privacy.html
coverage:
  checked: '2026-11-26'
  detail: Provider documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 404
    url: https://api.taprun.dev/openapi.json
  - status: 404
    url: https://taprun.dev/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Taprun provides a local‑first automation platform that lets users scrape behind login walls without sending credentials to the cloud. By running browser actions on the user’s own machine, Taprun captures and replays deterministic plans, ensuring zero‑token replay, privacy‑preserving data extraction, and cost‑effective automation for authenticated sites. The service offers a Chrome extension, CLI, and open‑source tools to build, run, and verify browser‑based workflows, targeting compliance‑critical, OTP‑gated, and session‑protected web applications.
image: https://taprun.dev/social-preview.svg
layout: provider
modified: '2026-11-26'
name: Taprun
nav: Providers
network: true
overview: 'Taprun is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Browser Automation, Local-First, CLI, and Chrome Extension.


  Taprun''s developer surface includes changelog, engineering blog, pricing, and 8 more developer resources.'
plans:
- name: Taprun Plans Pricing
  plan_count: 2
  slug: taprun-dev-plans-pricing
random_paper: 30
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 15.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.65
  coverage:
    artifact_dirs: 12
    catalog_earned: 30.0
    catalog_earned_first_party: 8.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 14.3
  previous_composite: 14.7
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: Taprun Domain Security
  slug: taprun-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: taprun-dev
tags:
- Browser Automation
- Local-First
- CLI
- Chrome Extension
website: https://taprun.dev/
---
