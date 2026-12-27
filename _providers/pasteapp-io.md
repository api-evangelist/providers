---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
  score: 4.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Local Model Context Protocol server built into Paste for Mac. AI clients connect through the @pasteapp/mcp stdio bridge (npx -y @pasteapp/mcp) after the user enables MCP and approves the tool in Paste
  name: Paste MCP
  slug: paste-mcp
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/pasteapp-io/plans/pasteapp-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pasteapp-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pasteapp-io/changelog/pasteapp-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pasteapp-io-changelog.yml
- group: agent
  href: https://artifacts.apis.io/pasteapp-io/llms/pasteapp-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pasteapp-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/pasteapp-io/mcp/pasteapp-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pasteapp-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/pasteapp-io/hosts/pasteapp-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pasteapp-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/pasteapp-io/integrations/pasteapp-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pasteapp-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pasteapp-io/vendors/pasteapp-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pasteapp-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/pasteapp-io/packages/pasteapp-io-packages.yml
  title: ''
  type: SDKs
  url: packages/pasteapp-io-packages.yml
- group: build
  href: https://artifacts.apis.io/pasteapp-io/packages/pasteapp-io-packages.yml
  title: ''
  type: Packages
  url: packages/pasteapp-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/pasteapp-io/security/pasteapp-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pasteapp-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pasteapp.io/
- group: docs
  title: ''
  type: Documentation
  url: https://pasteapp.io/help
- group: operate
  title: ''
  type: Support
  url: https://pasteapp.io/help
- group: company
  title: ''
  type: Blog
  url: https://pasteapp.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://pasteapp.io/updates
- group: commercial
  title: ''
  type: Pricing
  url: https://pasteapp.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pasteapp.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pasteapp.io/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pasteapp
- group: agent
  title: ''
  type: LLMsTxt
  url: https://pasteapp.io/llms.txt
- group: operate
  title: ''
  type: Contact
  url: https://pasteapp.io/contact
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://pasteapp.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://pasteapp.io/privacy
created: '2026-12-25'
description: Paste is a clipboard manager for Mac, iPhone and iPad made by Paste Team ApS (Frederiksberg, Denmark). It keeps everything you copy searchable and organized in pinboards, synced across devices through the user's own iCloud. Paste for Mac ships Paste MCP, a built-in local MCP server that lets AI tools such as Claude, Codex, Cursor, VS Code and Windsurf search clipboard history, read and save items, and manage pinboards; an open-source stdio bridge is published on npm as @pasteapp/mcp. Paste has no public web API.
image: https://pasteapp.io/opengraph-image.png
layout: provider
mcp_servers:
- description: Official MCP server for Paste, the clipboard manager for Mac, iPhone and iPad. Paste for Mac (6.6+) runs a built-in local MCP server on the user's Mac; the open-source @pasteapp/mcp npm package is a s
  name: Paste MCP (@pasteapp/mcp)
  slug: paste-mcp-pasteapp-mcp
modified: '2026-12-25'
name: Paste
nav: Providers
network: true
overview: 'Paste is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Clipboard Manager, Productivity, macOS, and iOS.


  Paste''s developer surface includes changelog, documentation, support, engineering blog, pricing, and 18 more developer resources.'
plans:
- name: Paste Plans Pricing
  plan_count: 4
  slug: pasteapp-io-plans-pricing
random_paper: 3
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 26.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.45
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 63.3
    operational_transparency: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Paste Domain Security
  slug: pasteapp-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pasteapp-io
tags:
- Company
- Clipboard Manager
- Productivity
- macOS
- iOS
- MCP
- AI Tools
website: https://pasteapp.io/
---
