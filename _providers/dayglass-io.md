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
  score: 5.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Model Context Protocol surface for Dayglass. The remote streamable-HTTP endpoint at https://dayglass.io/mcp is listed in the official MCP registry and returns what Dayglass is, how to install it and i
  name: Dayglass MCP Server
  slug: dayglass-mcp
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/dayglass-io/plans/dayglass-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dayglass-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dayglass-io/changelog/dayglass-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dayglass-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/dayglass-io/conventions/dayglass-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dayglass-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/dayglass-io/lifecycle/dayglass-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dayglass-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dayglass-io/conformance/dayglass-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dayglass-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dayglass-io/llms/dayglass-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dayglass-io-llms.txt
- group: other
  href: https://artifacts.apis.io/dayglass-io/hosts/dayglass-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dayglass-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/dayglass-io/integrations/dayglass-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/dayglass-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dayglass-io/vendors/dayglass-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dayglass-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/dayglass-io/packages/dayglass-io-packages.yml
  title: ''
  type: SDKs
  url: packages/dayglass-io-packages.yml
- group: build
  href: https://artifacts.apis.io/dayglass-io/packages/dayglass-io-packages.yml
  title: ''
  type: Packages
  url: packages/dayglass-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/dayglass-io/security/dayglass-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dayglass-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dayglass.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://dayglass.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://dayglass.io/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dayglass.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dayglass.io/privacy
- group: operate
  title: ''
  type: FAQ
  url: https://dayglass.io/faq
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/IgorGanapolsky/dayglass-mac/releases
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/IgorGanapolsky/dayglass-mac
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/IgorGanapolsky
- group: other
  title: ''
  type: SBOM
  url: https://github.com/IgorGanapolsky/dayglass-mac/releases/download/v2.3.0/sbom-dayglass.cdx.json
created: '2026-12-24'
description: Dayglass is a macOS app by Igor Ganapolsky that records Zoom, Google Meet and Teams calls without a meeting bot, transcribes them and reads on-screen text with Apple Vision, keeping transcripts and screen memory in a local SQLite database on the Mac. AI agents such as Claude Code, Claude Desktop and Cursor query that memory through a local stdio MCP server bundled with the app, and a public streamable-HTTP MCP endpoint at dayglass.io/mcp answers with setup, install and pricing information. Distributed as a notarized DMG, an install script and a Homebrew cask.
image: https://dayglass.io/icon-256.png
layout: provider
mcp_servers:
- description: Remote MCP server at dayglass.io; 102 tools listed.
  name: Dayglass MCP Server
  slug: dayglass
modified: '2026-12-24'
name: Dayglass
nav: Providers
network: true
overview: 'Dayglass is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Meeting Notes, Transcription, Screen Memory, and macOS.


  Dayglass'' developer surface includes changelog, pricing, support, FAQ, and 18 more developer resources.'
plans:
- name: Dayglass Plans Pricing
  plan_count: 4
  slug: dayglass-io-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Dayglass Rate Limits
  slug: dayglass-io-rate-limits
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    base: 24.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.96
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dayglass Domain Security
  slug: dayglass-io-domain-security
  summary_line: TLSv1.3
slug: dayglass-io
tags:
- Company
- Meeting Notes
- Transcription
- Screen Memory
- macOS
- MCP
- AI Agents
- Privacy
- Productivity
website: https://dayglass.io/
---
