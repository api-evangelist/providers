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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/htmldrop-link/well-known/htmldrop-link-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/htmldrop-link-well-known.yml
- group: other
  href: https://artifacts.apis.io/htmldrop-link/hosts/htmldrop-link-hosts.yml
  title: ''
  type: Hosts
  url: hosts/htmldrop-link-hosts.yml
- group: other
  href: https://artifacts.apis.io/htmldrop-link/vendors/htmldrop-link-vendors.yml
  title: ''
  type: Vendors
  url: vendors/htmldrop-link-vendors.yml
- group: auth
  href: https://artifacts.apis.io/htmldrop-link/security/htmldrop-link-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/htmldrop-link-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://htmldrop.link/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://htmldrop.link/mcp
  - status: 200
    url: https://htmldrop.link/
  reason: no-developer-program
  state: none
created: '2026-11-11'
description: 'htmldrop-link is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://htmldrop.link/og.png
layout: provider
modified: '2026-11-11'
name: htmldrop
nav: Providers
network: true
overview: htmldrop is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Publishing, HTML Hosting, Server-Sent Events, and AI Agents.
random_paper: 29
score:
  band: minimal
  composite: 0.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 3.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 0.78
  coverage:
    artifact_dirs: 8
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 30.4
    operational_transparency: 0.0
  previous_composite: 0.8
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
screenshot: https://apis.io/screenshots/htmldrop-link/htmldrop-link-2026-12-08T215225.png
security:
- kind: domain-security
  name: htmldrop Domain Security
  slug: htmldrop-link-domain-security
  summary_line: TLSv1.3
slug: htmldrop-link
tags:
- Publishing
- HTML Hosting
- Server-Sent Events
- AI Agents
website: https://htmldrop.link/
---
