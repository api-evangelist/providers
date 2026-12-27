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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Pocket Drives provides a car‑rental marketplace API. Documentation is not publicly available.
  name: Pocket Drives API
  slug: pocket-drives-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/pocketdrives-ai/llms/pocketdrives-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pocketdrives-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/pocketdrives-ai/well-known/pocketdrives-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pocketdrives-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/pocketdrives-ai/hosts/pocketdrives-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pocketdrives-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/pocketdrives-ai/vendors/pocketdrives-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pocketdrives-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pocketdrives-ai/security/pocketdrives-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pocketdrives-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pocketdrives.ai/
- group: operate
  title: ''
  type: HelpCenter
  url: https://pocketdrives.ai/help
- group: company
  title: ''
  type: AboutUs
  url: https://pocketdrives.ai/
coverage:
  checked: '2026-11-21'
  detail: No public OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract is available; only a generic website is present.
  evidence:
  - status: 404
    url: https://pocketdrives.ai/openapi.json
  - status: 404
    url: https://api.pocketdrives.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Pocket Drives is a car‑rental marketplace that connects independent hosts with renters, offering a wide range of vehicles from everyday cars to exotic supercars across multiple US locations. The platform provides an iOS app for browsing, booking, and paying for rentals, and emphasizes flexible, on‑demand mobility solutions for travelers and locals alike. It positions itself as an alternative to traditional rental services, leveraging a network of hosts to expand vehicle availability and regional coverage.
image: https://pocketdrives.ai/icon.png
layout: provider
modified: '2026-11-21'
name: Pocket Drives
nav: Providers
network: true
overview: Pocket Drives is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Car Rental, Marketplace, Mobility, iOS App, and US Locations.
random_paper: 26
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 7.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.11
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pocket Drives Domain Security
  slug: pocketdrives-ai-domain-security
  summary_line: TLSv1.3
slug: pocketdrives-ai
tags:
- Car Rental
- Marketplace
- Mobility
- iOS App
- US Locations
website: https://pocketdrives.ai/
---
