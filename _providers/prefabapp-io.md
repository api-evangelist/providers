---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
  score: 6.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: A local Model Context Protocol server, run over stdio beside the Prefab app, that lets any MCP agent list templates, preview and deploy them, edit templates and library-wide placeholders, and manage w
  name: Prefab MCP Server
  slug: prefab-mcp-server
- description: 'The prefab:// URL scheme registered by the desktop app: opening prefab://deploy?template=UUID with optional path, prompt and base64 JSON values deploys a template from Terminal, PowerShell, Shortcuts,'
  name: Prefab Deploy Links
  slug: prefab-deploy-links
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/prefabapp-io/plans/prefabapp-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prefabapp-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/prefabapp-io/changelog/prefabapp-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/prefabapp-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/prefabapp-io/conventions/prefabapp-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/prefabapp-io-conventions.yml
- group: agent
  href: https://artifacts.apis.io/prefabapp-io/mcp/prefabapp-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/prefabapp-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/prefabapp-io/hosts/prefabapp-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/prefabapp-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/prefabapp-io/integrations/prefabapp-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/prefabapp-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/prefabapp-io/vendors/prefabapp-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/prefabapp-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/prefabapp-io/packages/prefabapp-io-packages.yml
  title: ''
  type: SDKs
  url: packages/prefabapp-io-packages.yml
- group: build
  href: https://artifacts.apis.io/prefabapp-io/packages/prefabapp-io-packages.yml
  title: ''
  type: Packages
  url: packages/prefabapp-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/prefabapp-io/security/prefabapp-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prefabapp-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prefabapp.io/
- group: docs
  title: ''
  type: Documentation
  url: https://prefabapp.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://prefabapp.io/docs/reference/settings/
- group: start
  title: ''
  type: GettingStarted
  url: https://prefabapp.io/docs/quickstart/
- group: operate
  title: ''
  type: ChangeLog
  url: https://prefabapp.io/whats-new/
- group: operate
  title: ''
  type: Roadmap
  url: https://prefabapp.io/roadmap/
- group: operate
  title: ''
  type: Support
  url: https://prefabapp.io/support/
- group: operate
  title: ''
  type: Contact
  url: https://prefabapp.io/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prefabapp.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prefabapp.io/privacy/
created: '2026-12-25'
description: 'Prefab, from prefabapp.io (made by David Kelly), is a free desktop app for macOS and Windows that keeps project folder structures as templates and creates them on demand, filling placeholders in folder names, file names and file contents, running attached actions such as git init, and tidying files with watched-folder rules. It has no hosted web API: agents drive it through a local stdio MCP server (prefab-mcp) that can list, describe, preview, create and deploy templates, and scripts drive it through the prefab://deploy URL scheme. The app ships without network access, so everything stays on the user''s machine.'
image: https://prefabapp.io/AppIcon.png
layout: provider
mcp_servers:
- description: MCP server; 22 tools listed.
  name: Prefab MCP Server
  slug: io-prefabapp-prefab
modified: '2026-12-25'
name: Prefab
nav: Providers
network: true
overview: 'Prefab is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Productivity, Templates, Desktop Apps, and MCP.


  Prefab''s developer surface includes changelog, documentation, API reference, getting-started guide, support, and 15 more developer resources.'
plans:
- name: Prefab Plans Pricing
  plan_count: 1
  slug: prefabapp-io-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Prefab Rate Limits
  slug: prefabapp-io-rate-limits
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    base: 23.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.15
  coverage:
    artifact_dirs: 13
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 56.7
    operational_transparency: 23.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Prefab Domain Security
  slug: prefabapp-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: prefabapp-io
tags:
- Company
- Productivity
- Templates
- Desktop Apps
- MCP
- macOS
- File Management
website: https://prefabapp.io/
---
