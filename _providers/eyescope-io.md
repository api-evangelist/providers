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
    agent_skills: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/eyescope-io/mcp/eyescope-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/eyescope-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/eyescope-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/eyescope-io/hosts/eyescope-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/eyescope-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/eyescope-io/integrations/eyescope-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/eyescope-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/eyescope-io/packages/eyescope-io-packages.yml
  title: ''
  type: SDKs
  url: packages/eyescope-io-packages.yml
- group: build
  href: https://artifacts.apis.io/eyescope-io/packages/eyescope-io-packages.yml
  title: ''
  type: Packages
  url: packages/eyescope-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/eyescope-io/security/eyescope-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eyescope-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eyescope.io/
- group: docs
  title: ''
  type: Documentation
  url: https://eyescope.io/docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eyescope.io/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/llamalox
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://eyescope.io/privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://eyescope.io/privacy-policy
created: '2026-12-25'
description: EyeScope is a desktop footage organizer for Mac and Windows that indexes video clips locally as cards are dumped, sorts them into Finder-like projects and folders, and lets editors search by what is seen in the shot or what is said. It docks as a panel beside DaVinci Resolve, Premiere Pro, Final Cut Pro and Logic Pro, and ships a local MCP server so agents such as Claude, Codex and Cursor can search the library and build rough cuts without the footage leaving the machine. The product is in early access; it publishes no public REST API.
image: https://eyescope.io/og-image.png
layout: provider
mcp_servers:
- description: Local MCP server shipped as an MCPB bundle and as Claude, Cursor and Codex plugin packages. A stdio launcher proxies to the EyeScope desktop app's engine on 127.0.0.1 (POST /mcp, default port 8123) so
  name: Eyescope MCP Server
  slug: eyescope
modified: '2026-12-25'
name: EyeScope
nav: Providers
network: true
overview: 'EyeScope is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video, Media Asset Management, Video Editing, and MCP.


  EyeScope''s developer surface includes documentation and 12 more developer resources.'
plans:
- name: EyeScope Plans Pricing
  plan_count: 0
  slug: eyescope-io-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: EyeScope Rate Limits
  slug: eyescope-io-rate-limits
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 11.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.54
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 48.3
    operational_transparency: 4.8
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EyeScope Domain Security
  slug: eyescope-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: search-footage
  slug: eyescope-io-search-footage
  url: https://artifacts.apis.io/eyescope-io/skills/eyescope-io-search-footage.md
slug: eyescope-io
tags:
- Company
- Video
- Media Asset Management
- Video Editing
- MCP
- Desktop Software
- Search
- AI Agents
website: https://eyescope.io/
---
