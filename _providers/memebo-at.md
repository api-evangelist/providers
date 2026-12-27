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
api_count: 1
apis:
- description: Memeboat provides meme generation capabilities via its web interface. No public machine‑readable API specification was found.
  name: Memeboat API
  slug: memeboat-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/memebo-at/llms/memebo-at-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/memebo-at-llms.txt
- group: other
  href: https://artifacts.apis.io/memebo-at/hosts/memebo-at-hosts.yml
  title: ''
  type: Hosts
  url: hosts/memebo-at-hosts.yml
- group: other
  href: https://artifacts.apis.io/memebo-at/vendors/memebo-at-vendors.yml
  title: ''
  type: Vendors
  url: vendors/memebo-at-vendors.yml
- group: build
  href: https://artifacts.apis.io/memebo-at/packages/memebo-at-packages.yml
  title: ''
  type: SDKs
  url: packages/memebo-at-packages.yml
- group: build
  href: https://artifacts.apis.io/memebo-at/packages/memebo-at-packages.yml
  title: ''
  type: Packages
  url: packages/memebo-at-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://memebo.at/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://memebo.at/privacy
- group: auth
  href: https://artifacts.apis.io/memebo-at/security/memebo-at-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/memebo-at-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://memebo.at/
coverage:
  checked: '2026-11-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable spec was discovered despite probing known endpoints and the API reference page.
  evidence:
  - status: 404
    url: https://memebo.at/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: Memeboat is a free online meme generator that allows users to create, customize, and share memes instantly without requiring sign‑up or accounts. It offers thousands of meme and video templates, a simple text editor, and easy download options, emphasizing speed, anonymity, and fun. The platform targets casual creators looking for quick, shareable content across social media.
image: https://memebo.at/assets/og-default.png
layout: provider
modified: '2026-11-18'
name: Memeboat
nav: Providers
network: true
overview: Memeboat is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Meme Generator, Free, Anonymous, Online, and Creative.
random_paper: 7
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.41
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.4
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/memebo-at/memebo-at-2026-12-08T230710.png
security:
- kind: domain-security
  name: Memeboat Domain Security
  slug: memebo-at-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: memebo-at
tags:
- Meme Generator
- Free
- Anonymous
- Online
- Creative
website: https://memebo.at/
---
