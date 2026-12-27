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
    mcp_registry_listing: na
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
  score: 7.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Local MCP server built into the Ciny Mac app. MCP clients connect through the ciny-mcp stdio bridge (npx -y ciny-mcp) or the app binary run as Node, and use its tools to start and stop recordings, mov
  name: Ciny MCP Server
  slug: ciny-mcp-server
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/ciny-io/plans/ciny-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ciny-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ciny-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/ciny-io/changelog/ciny-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ciny-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/ciny-io/lifecycle/ciny-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ciny-io-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/ciny-io/llms/ciny-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ciny-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/ciny-io/mcp/ciny-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ciny-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/ciny-io/hosts/ciny-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ciny-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/ciny-io/integrations/ciny-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ciny-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ciny-io/vendors/ciny-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ciny-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/ciny-io/packages/ciny-io-packages.yml
  title: ''
  type: SDKs
  url: packages/ciny-io-packages.yml
- group: build
  href: https://artifacts.apis.io/ciny-io/packages/ciny-io-packages.yml
  title: ''
  type: Packages
  url: packages/ciny-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/ciny-io/security/ciny-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ciny-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ciny.io/
- group: company
  title: ''
  type: Blog
  url: https://ciny.io/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://ciny.io/changelog/
- group: commercial
  title: ''
  type: Pricing
  url: https://ciny.io/#pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://ciny.io/blog/screen-recorder-mcp-setup/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ciny.io/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ciny.io/terms/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://ciny.io/privacy/
- group: other
  title: ''
  type: DataResidency
  url: https://ciny.io/privacy/
created: '2026-12-24'
description: 'Ciny is an AI screen recorder and video editor for Mac (macOS 14 or later). It records the screen together with clicks, keystrokes, window titles and sound, and an in-app agent turns the raw take into a product demo video: cutting pauses, fast-forwarding waits, zooming on clicks, adding titles and captions and exporting MP4 or GIF. Its agent surface is a built-in MCP server, reached over a local socket through the ciny-mcp stdio bridge, that lets Claude Code, Codex, Cursor and other MCP clients record, edit and export videos. Ciny publishes no web API.'
image: https://ciny.io/assets/share.jpg
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 99 tools listed.
  name: Ciny MCP server
  slug: io-github-nexissis-ciny-mcp
modified: '2026-12-24'
name: Ciny
nav: Providers
network: true
overview: 'Ciny is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Screen Recording, Video Editing, MCP, and AI Agents.


  Ciny''s developer surface includes changelog, engineering blog, pricing, getting-started guide, and 17 more developer resources.'
plans:
- name: Ciny Plans Pricing
  plan_count: 4
  slug: ciny-io-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Ciny Rate Limits
  slug: ciny-io-rate-limits
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.04
      facet: regulatory
      mean: 15.1
      score: 14.8
      weight: 0.15
    base: 26.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.42
  coverage:
    artifact_dirs: 14
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 63.3
    operational_transparency: 19.0
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ciny Domain Security
  slug: ciny-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: ciny
  slug: ciny-io-ciny
  url: https://artifacts.apis.io/ciny-io/skills/ciny-io-ciny.md
slug: ciny-io
tags:
- Company
- Screen Recording
- Video Editing
- MCP
- AI Agents
- macOS
- Demo Videos
website: https://ciny.io/
---
