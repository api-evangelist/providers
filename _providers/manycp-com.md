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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: Guides to listing an MCP server
  name: ManyCP Guides
  slug: manycp-guides
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/manycp-com/plans/manycp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/manycp-com-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/manycp-com/cli/manycp-com-cli.yml
  title: ''
  type: CLI
  url: cli/manycp-com-cli.yml
- group: agent
  href: https://artifacts.apis.io/manycp-com/llms/manycp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/manycp-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/manycp-com/well-known/manycp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/manycp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/manycp-com/hosts/manycp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/manycp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/manycp-com/vendors/manycp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/manycp-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://manycp.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://manycp.com/privacy
- group: start
  title: ''
  type: Login
  url: https://manycp.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://manycp.com/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://manycp.com/directories/github-mcp-registry
- group: auth
  href: https://artifacts.apis.io/manycp-com/security/manycp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/manycp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://manycp.com/
coverage:
  checked: '2026-11-18'
  detail: Guides page provides HTML documentation but no machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract.
  evidence:
  - status: 200
    url: https://manycp.com/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: ManyCP provides a platform for developers to submit their MCP (ManyCP) server repositories to multiple directories automatically. It streamlines the process of publishing, opening pull requests on eleven lists, completing required forms, and keeping listings up to date whenever changes are shipped. The service aims to simplify integration and visibility for MCP servers across the ecosystem.
image: https://manycp.com/og.png
layout: provider
modified: '2026-11-17'
name: ManyCP
nav: Providers
network: true
overview: 'ManyCP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include MCP, Platform, Automation, Developer Tools, and Open Source.


  ManyCP''s developer surface includes CLI, documentation, getting-started guide, and 10 more developer resources.'
plans:
- name: ManyCP Plans Pricing
  plan_count: 3
  slug: manycp-com-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 15.1
      score: 13.7
      weight: 0.15
    base: 23.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.65
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 28.6
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ManyCP Domain Security
  slug: manycp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: manycp-com
tags:
- MCP
- Platform
- Automation
- Developer Tools
- Open Source
website: https://manycp.com/
---
