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
    markdown_negotiation: true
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
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: BrowserOS provides an open-source AI‑agent browser with an MCP server for integration. Documentation is available at the developer portal.
  name: BrowserOS API
  slug: browseros-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/browseros/llms/browseros-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/browseros-llms.txt
- group: other
  href: https://artifacts.apis.io/browseros/a2a/browseros-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/browseros-a2a.yml
- group: agent
  href: https://artifacts.apis.io/browseros/well-known/browseros-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/browseros-well-known.yml
- group: other
  href: https://artifacts.apis.io/browseros/hosts/browseros-hosts.yml
  title: ''
  type: Hosts
  url: hosts/browseros-hosts.yml
- group: other
  href: https://artifacts.apis.io/browseros/vendors/browseros-vendors.yml
  title: ''
  type: Vendors
  url: vendors/browseros-vendors.yml
- group: build
  href: https://artifacts.apis.io/browseros/packages/browseros-packages.yml
  title: ''
  type: SDKs
  url: packages/browseros-packages.yml
- group: build
  href: https://artifacts.apis.io/browseros/packages/browseros-packages.yml
  title: ''
  type: Packages
  url: packages/browseros-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.browseros.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.browseros.com/privacy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.browseros.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.browseros.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.browseros.com/neo/mcp/manual
- group: auth
  href: https://artifacts.apis.io/browseros/security/browseros-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/browseros-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.browseros.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.browseros.com/
created: '2026-12-13'
description: BrowserOS is an open-source AI‑agent browser platform that enables large‑language‑model agents to navigate the web, interact with pages, and perform tasks autonomously. Built with a multi‑tab architecture, it supports Claude Code, Codex, Cursor, OpenCode, ChatGPT and the Claude desktop app. Users can download the free AGPL‑3.0‑licensed client for macOS, Windows, and Linux, connect via the built‑in MCP server, and let agents operate with their own logins while sharing a single browser instance. The platform emphasizes privacy, extensibility, and low token usage by rendering pages as text rather than screenshots.
image: https://www.browseros.com/og.png
layout: provider
modified: '2026-12-13'
name: BrowserOS
nav: Providers
network: true
overview: 'BrowserOS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Open Source, Browser, and Automation.


  BrowserOS''s developer surface includes changelog, engineering blog, getting-started guide, documentation, and 11 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 15.1
      score: 8.2
      weight: 0.15
    base: 17.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.69
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 16.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BrowserOS Domain Security
  slug: browseros-domain-security
  summary_line: TLSv1.3 · HSTS
slug: browseros
tags:
- Company
- Artificial Intelligence
- Open Source
- Browser
- Automation
website: https://www.browseros.com/
---
