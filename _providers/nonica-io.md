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
api_count: 1
apis:
- description: Local stdio MCP server (RevitMCPConnection.exe) shipped with the NonicaTab FREE and PRO Revit add-ins. While Revit 2022+ is open and the A.I. Connector is active, MCP clients can call get_*, set_* and
  name: Nonica AI Connector for Revit (MCP)
  slug: ai-connector-for-revit
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/nonica-io/plans/nonica-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nonica-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/nonica-io/mcp/nonica-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nonica-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/nonica-io/hosts/nonica-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nonica-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/nonica-io/integrations/nonica-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/nonica-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/nonica-io/vendors/nonica-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nonica-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/nonica-io/packages/nonica-io-packages.yml
  title: ''
  type: SDKs
  url: packages/nonica-io-packages.yml
- group: build
  href: https://artifacts.apis.io/nonica-io/packages/nonica-io-packages.yml
  title: ''
  type: Packages
  url: packages/nonica-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://nonica.io/
- group: auth
  href: https://artifacts.apis.io/nonica-io/security/nonica-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nonica-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://tools.nonica.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NonicaTeam
- group: commercial
  title: ''
  type: Pricing
  url: https://nonica.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nonica.io/publishers-privacy-policy-pro/
- group: start
  title: ''
  type: Login
  url: https://nonica.io/portal
- group: operate
  title: ''
  type: Community
  url: https://nonica.io/community
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@NonicaRevit
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nonicaio
- group: other
  title: ''
  type: X
  url: https://twitter.com/nonicaio
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://nonica.io/publishers-privacy-policy-pro/
created: '2026-12-25'
description: Nonica (Nonica Enterprise SL, Barcelona) builds NonicaTab, an Autodesk Revit add-in that bundles popular Revit productivity tools and lets teams share, protect and monitor Revit tools and Dynamo scripts. Its A.I. Connector for Revit is a local stdio Model Context Protocol server that gives Claude, ChatGPT, Cursor, Copilot and Gemini CLI predefined tools to inspect, select, edit and document elements in live Revit models. Nonica publishes no hosted web API.
image: https://nonica.io/wp-content/uploads/2024/10/Nonica-logo.png
layout: provider
mcp_servers:
- description: +50 tools to inspect, select, edit and document elements in live Revit models.
  name: Nonica AI Connector for Revit MCP server
  slug: revit
modified: '2026-12-25'
name: Nonica
nav: Providers
network: true
overview: 'Nonica is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Revit, BIM, MCP, and AI Agents.


  Nonica''s developer surface includes documentation, pricing, YouTube channel, and 16 more developer resources.'
plans:
- name: Nonica Plans Pricing
  plan_count: 3
  slug: nonica-io-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Nonica Rate Limits
  slug: nonica-io-rate-limits
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 21.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.45
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 56.7
    operational_transparency: 4.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nonica Domain Security
  slug: nonica-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: nonica-io
tags:
- Company
- Revit
- BIM
- MCP
- AI Agents
- Architecture Engineering Construction
- Autodesk
website: https://nonica.io/
---
