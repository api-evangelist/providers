---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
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
  score: 11.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The MCP endpoint each Opensteer Home exposes to connected agents. The address is shown in Settings -> Connected agents, ends in /mcp and uses Streamable HTTP; agents find operations with opensteer_com
  name: Opensteer Home MCP Server
  slug: opensteer-home-mcp
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/opensteer/conformance/opensteer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opensteer-conformance.yml
- group: operate
  href: https://artifacts.apis.io/opensteer/changelog/opensteer-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/opensteer-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/opensteer/plans/opensteer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opensteer-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/opensteer/cli/opensteer-cli.yml
  title: ''
  type: CLI
  url: cli/opensteer-cli.yml
- group: design
  href: https://artifacts.apis.io/opensteer/conventions/opensteer-conventions.yml
  title: ''
  type: Conventions
  url: conventions/opensteer-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/steerlabs/opensteer/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/opensteer/security/opensteer-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/opensteer-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/opensteer/authentication/opensteer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opensteer-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://github.com/steerlabs/opensteer/blob/main/docs/releases.md
- group: design
  href: https://artifacts.apis.io/opensteer/lifecycle/opensteer-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/opensteer-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/opensteer/hosts/opensteer-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/opensteer-hosts.yml
- group: build
  href: https://artifacts.apis.io/opensteer/integrations/opensteer-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/opensteer-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/opensteer/vendors/opensteer-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/opensteer-vendors.yml
- group: build
  href: https://artifacts.apis.io/opensteer/packages/opensteer-packages.yml
  title: ''
  type: SDKs
  url: packages/opensteer-packages.yml
- group: build
  href: https://artifacts.apis.io/opensteer/packages/opensteer-packages.yml
  title: ''
  type: Packages
  url: packages/opensteer-packages.yml
- group: company
  title: ''
  type: Website
  url: https://opensteer.com
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/steerlabs/opensteer/tree/main/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/steerlabs
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/steerlabs/opensteer
- group: operate
  title: ''
  type: Support
  url: https://opensteer.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://opensteer.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opensteer.com/privacy
- group: start
  title: ''
  type: Login
  url: https://app.opensteer.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/steerlabs/opensteer/releases
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://opensteer.com/privacy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://opensteer.com/terms
- group: auth
  href: https://artifacts.apis.io/opensteer/security/opensteer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opensteer-domain-security.yml
created: '2026-12-23'
description: 'Opensteer, operated by TrendUp AI, Inc. (GitHub org steerlabs, backed by Y Combinator), is a free, MIT-licensed "operating system for every AI agent": a desktop and phone app whose Home runs agents with access to your browsers, Mac apps, files and phone, on your own Mac or Linux server or on a paid Opensteer Cloud Computer. External agents such as ChatGPT, Claude and Cursor connect to a Home over MCP (Streamable HTTP, OAuth with PKCE or a bearer token), and an Enterprise offering embeds agents in ERPs, CRMs and desktop tools.'
image: https://opensteer.com/opensteer.png
layout: provider
mcp_servers:
- description: Each Opensteer Home (running on the user's Mac, a self-hosted Linux server, or a paid Opensteer Cloud Computer) exposes an MCP endpoint that external agents (ChatGPT, Claude, Cursor) connect to. The a
  name: Opensteer Home MCP server
  slug: opensteer-home-mcp-server
modified: '2026-12-23'
name: Opensteer
nav: Providers
network: true
overview: 'Opensteer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Agent Workstation, Browser Automation, MCP, and Open Source.


  Opensteer''s developer surface includes changelog, CLI, authentication, documentation, support, and 22 more developer resources.'
plans:
- name: Opensteer Plans Pricing
  plan_count: 2
  slug: opensteer-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Opensteer Rate Limits
  slug: opensteer-rate-limits
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.64
      facet: regulatory
      mean: 15.1
      score: 39.4
      weight: 0.15
    base: 29.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.46
  coverage:
    artifact_dirs: 16
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 56.7
    operational_transparency: 35.7
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Opensteer Authentication
  slug: opensteer-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Opensteer Domain Security
  slug: opensteer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Opensteer Vulnerability Disclosure
  slug: opensteer-vulnerability-disclosure
  summary_line: contact published
slug: opensteer
tags:
- AI Agents
- Agent Workstation
- Browser Automation
- MCP
- Open Source
- Desktop Apps
- Mobile
- Enterprise Automation
website: https://opensteer.com
---
