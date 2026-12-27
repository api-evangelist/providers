---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - rate-limits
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
    mcp_server: templated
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
  score: 7.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Optional hosted Model Context Protocol (Streamable HTTP) server that serves an encrypted mirror of a Sentient OS user's on-device knowledge base to the AI apps they connect. Each user receives a priva
  name: Sentient OS MCP Mirror
  slug: sentient-os-mcp-mirror
artifact_total: 6
common:
- group: other
  title: ''
  type: Leadership
  url: https://sentient-os.ai/team
- group: operate
  href: https://artifacts.apis.io/sentient-os/rate-limits/sentient-os-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sentient-os-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sentient-os/plans/sentient-os-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sentient-os-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sentient-os/changelog/sentient-os-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sentient-os-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/Sentient-OS-Labs/sentient-os/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/sentient-os/security/sentient-os-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sentient-os-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/sentient-os/lifecycle/sentient-os-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sentient-os-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/sentient-os/mcp/sentient-os-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sentient-os-mcp.yml
- group: other
  href: https://artifacts.apis.io/sentient-os/hosts/sentient-os-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sentient-os-hosts.yml
- group: build
  href: https://artifacts.apis.io/sentient-os/integrations/sentient-os-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sentient-os-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sentient-os/vendors/sentient-os-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sentient-os-vendors.yml
- group: build
  href: https://artifacts.apis.io/sentient-os/packages/sentient-os-packages.yml
  title: ''
  type: SDKs
  url: packages/sentient-os-packages.yml
- group: build
  href: https://artifacts.apis.io/sentient-os/packages/sentient-os-packages.yml
  title: ''
  type: Packages
  url: packages/sentient-os-packages.yml
- group: auth
  href: https://artifacts.apis.io/sentient-os/security/sentient-os-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sentient-os-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sentient-os.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Sentient-OS-Labs
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Sentient-OS-Labs/sentient-os
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sentient-os.ai/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/Sentient-OS-Labs/sentient-os#readme
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/Sentient-OS-Labs/sentient-os/releases
- group: commercial
  title: ''
  type: Pricing
  url: https://github.com/Sentient-OS-Labs/sentient-os#readme
- group: commercial
  title: ''
  type: License
  url: https://github.com/Sentient-OS-Labs/sentient-os/blob/main/LICENSING.md
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://sentient-os.ai/privacy
created: '2026-12-23'
description: 'Sentient OS (Sentient OS, Inc., a Y Combinator company) builds an open-source (AGPL-3.0) macOS desktop assistant, with a Windows alpha. An on-device model reads the sources a user enables (files, screenshots, Apple Notes, iMessage, WhatsApp, Apple Mail and Calendar) overnight into a Markdown knowledge base; Sidekick then carries out tasks in the user''s own apps with its own cursor, and Double Tap drafts replies in the user''s voice using a chosen ChatGPT, Claude, OpenRouter or local model. There is no public developer REST API: the only network surface for agents is an optional, per-user hosted MCP mirror that lets ChatGPT, Claude and other MCP clients read an encrypted copy of the user''s knowledge.'
image: https://sentient-os.ai/sentient-link-preview-20261008.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.sentient-os.ai over streamable HTTP requiring an API key; 2 tools listed.
  name: Sentient OS MCP Mirror
  slug: sentient-os-what-i-know-about-you
modified: '2026-12-23'
name: Sentient OS
nav: Providers
network: true
overview: 'Sentient OS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Assistant, On-Device AI, Computer Use, MCP, and Open Source.


  Sentient OS''s developer surface includes changelog, documentation, pricing, and 20 more developer resources.'
plans:
- name: Sentient OS Plans Pricing
  plan_count: 2
  slug: sentient-os-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 3
  name: Sentient OS Rate Limits
  slug: sentient-os-rate-limits
score:
  band: emerging
  composite: 24.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 17.9
      score: 21.9
      weight: 0.15
    base: 23.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.41
  coverage:
    artifact_dirs: 13
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 63.3
    operational_transparency: 57.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sentient OS Domain Security
  slug: sentient-os-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sentient OS Vulnerability Disclosure
  slug: sentient-os-vulnerability-disclosure
  summary_line: contact published
slug: sentient-os
tags:
- AI Assistant
- On-Device AI
- Computer Use
- MCP
- Open Source
- macOS
- Privacy
- Personal Knowledge Management
website: https://sentient-os.ai
---
