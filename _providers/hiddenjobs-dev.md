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
    agent_skills: verified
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
    mcp_registry_listing: listed
    mcp_server: documented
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
  score: 6.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Search selected job sources and manage your career workspace.
  name: Hidden Jobs API
  slug: hidden-jobs-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/hiddenjobs-dev/overlays/hiddenjobs-dev-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hiddenjobs-dev-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/hiddenjobs-dev/conformance/hiddenjobs-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hiddenjobs-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hiddenjobs-dev/mcp/hiddenjobs-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hiddenjobs-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/hiddenjobs-dev/hosts/hiddenjobs-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hiddenjobs-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/hiddenjobs-dev/vendors/hiddenjobs-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hiddenjobs-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hiddenjobs.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hiddenjobs.dev/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://hiddenjobs.dev/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hiddenjobs
- group: docs
  title: ''
  type: Documentation
  url: https://hiddenjobs.dev/mcp/docs
- group: docs
  title: ''
  type: APIReference
  url: https://hiddenjobs.dev/api/docs
- group: auth
  href: https://artifacts.apis.io/hiddenjobs-dev/security/hiddenjobs-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hiddenjobs-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hiddenjobs.dev/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hiddenjobs/job-search-mcp
created: '2026-11-11'
description: Hidden Jobs is a remote‑tech job board that curates software, AI, data and design positions for developers seeking fully remote opportunities. The platform aggregates listings from various sources, provides detailed job information, and aims to connect talent with companies embracing distributed work models. It emphasizes a streamlined browsing experience and regularly updates its catalog to reflect the latest remote tech openings.
image: https://hiddenjobs.dev/premium-comparison-social.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at api.hiddenjobs.dev.
  name: Hidden Jobs MCP Server
  slug: hiddenjobs-dev-mcp-yml
modified: '2026-11-11'
name: Hidden Jobs
nav: Providers
network: true
overview: 'Hidden Jobs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Remote Jobs, Tech, Job Board, and Artificial Intelligence.


  Hidden Jobs'' developer surface includes documentation, API reference, and 12 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 15.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.82
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 61.7
    operational_transparency: 4.8
  previous_composite: 14.8
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hiddenjobs-dev/hiddenjobs-dev-2026-12-08T214600.png
security:
- kind: domain-security
  name: Hidden Jobs Domain Security
  slug: hiddenjobs-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hiddenjobs-dev
tags:
- Remote Jobs
- Tech
- Job Board
- Artificial Intelligence
website: https://hiddenjobs.dev/
---
