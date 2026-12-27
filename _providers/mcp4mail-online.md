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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for connecting email inboxes to AI assistants via the Mail Connect Protocol. Documentation is at the guides page.
  name: mcp4mail API
  slug: mcp4mail-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/mcp4mail-online/well-known/mcp4mail-online-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mcp4mail-online-well-known.yml
- group: other
  href: https://artifacts.apis.io/mcp4mail-online/hosts/mcp4mail-online-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mcp4mail-online-hosts.yml
- group: auth
  href: https://artifacts.apis.io/mcp4mail-online/security/mcp4mail-online-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcp4mail-online-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mcp4mail.online/
- group: docs
  title: ''
  type: Documentation
  url: https://mcp4mail.online/guides
coverage:
  checked: '2026-11-18'
  detail: Provider documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://mcp4mail.online/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-18'
description: mcp4mail is an open‑source service that connects your email inbox to AI assistants like Claude, ChatGPT, and Grok via the Mail Connect Protocol (MCP). It provides read‑only access by default, allowing AI to search, summarize, and retrieve information from your mail without exposing passwords. Users can self‑host the service or use the hosted version at mcp4mail.online. The project is MIT‑licensed, community‑driven, and integrates with many providers such as Gmail, iCloud, Fastmail, Zoho, and more.
image: https://mcp4mail.online/og-image.png
layout: provider
modified: '2026-11-18'
name: mcp4mail
nav: Providers
network: true
overview: 'mcp4mail is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Email, Artificial Intelligence, Open Source, Mail Connect, and MCP.


  mcp4mail''s developer surface includes documentation and 4 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 15.1
      score: 6.2
      weight: 0.15
    base: 7.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.24
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 6.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mcp4mail-online/mcp4mail-online-2026-12-08T230424.png
security:
- kind: domain-security
  name: mcp4mail Domain Security
  slug: mcp4mail-online-domain-security
  summary_line: TLSv1.2 · HSTS
slug: mcp4mail-online
tags:
- Email
- Artificial Intelligence
- Open Source
- Mail Connect
- MCP
website: https://mcp4mail.online/
---
