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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/thorin/security/thorin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thorin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thorin.com
- group: start
  title: Thorin App
  type: Login
  url: https://app.thorin.com
- group: docs
  title: Thorin Docs
  type: Documentation
  url: https://github.com/ThorinHQ/docs
- group: start
  title: User Quickstart
  type: GettingStarted
  url: https://github.com/ThorinHQ/docs/blob/main/getting-started/user-quickstart.mdx
- group: operate
  title: Product Changelog
  type: ChangeLog
  url: https://github.com/ThorinHQ/docs/blob/main/changelog/overview.mdx
- group: operate
  title: Product Roadmap
  type: Roadmap
  url: https://github.com/ThorinHQ/docs/blob/main/product/roadmap.mdx
- group: build
  title: ThorinHQ
  type: GitHubOrganization
  url: https://github.com/ThorinHQ
created: '2026-07-17'
description: Thorin is an applied-AI startup incubated and backed by 8VC (Joe Lonsdale), building a workbench for company agents. Its product at app.thorin.com pairs a personal agent that acts as your delegate with project agents that own shared team workflows, connecting business systems (Slack, Google Workspace, Notion, Gong, Salesforce, Affinity, and MCP) and organizing company context into feeds that power reusable skills and scheduled automations. Thorin observes work across email, chat, meetings, and documents to build a real-time model of how a business operates, then automates recurring processes such as deal flow, deal-prep briefs, and inbox switchboards. Seed-stage, based in San Francisco. This profile documents Thorin's product and documentation surface; no public developer API is published as of this enrichment pass.
image: https://raw.githubusercontent.com/ThorinHQ/docs/HEAD/logo/dark.svg
layout: provider
modified: '2026-07-21'
name: Thorin
nav: Providers
network: true
overview: 'Thorin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Workflow Automation, and Applied AI.


  Thorin''s developer surface includes documentation, getting-started guide, changelog, and 5 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 14.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.41
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 48.2
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 12.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/thorin/thorin-2026-09-02T163659.png
security:
- kind: domain-security
  name: Thorin Domain Security
  slug: thorin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: thorin
tags:
- Company
- Artificial Intelligence
- AI Agents
- Workflow Automation
- Applied AI
- Enterprise Software
- Productivity
- MCP
website: https://thorin.com
---
