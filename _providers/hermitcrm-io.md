---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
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
  score: 16.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'A local Model Context Protocol server started with hermitcrm mcp (or uvx hermitcrm mcp) that serves one Hermit CRM data folder to a desktop AI client over stdio: read the pipeline, companies, contacts'
  name: Hermit CRM MCP Server
  slug: hermitcrm-io-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/hermitcrm-io/plans/hermitcrm-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hermitcrm-io-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/hermitcrm-io/cli/hermitcrm-io-cli.yml
  title: ''
  type: CLI
  url: cli/hermitcrm-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/hermitcrm-io/changelog/hermitcrm-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hermitcrm-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/hermitcrm-io/conventions/hermitcrm-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hermitcrm-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/hermitcrm-io/sandbox/hermitcrm-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/hermitcrm-io-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/Hermit-CRM/hermit-crm/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/hermitcrm-io/security/hermitcrm-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hermitcrm-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hermitcrm-io/authentication/hermitcrm-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hermitcrm-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/hermitcrm-io/lifecycle/hermitcrm-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hermitcrm-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hermitcrm-io/conformance/hermitcrm-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hermitcrm-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hermitcrm-io/llms/hermitcrm-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hermitcrm-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/hermitcrm-io/mcp/hermitcrm-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hermitcrm-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/hermitcrm-io/hosts/hermitcrm-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hermitcrm-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/hermitcrm-io/integrations/hermitcrm-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/hermitcrm-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/hermitcrm-io/packages/hermitcrm-io-packages.yml
  title: ''
  type: SDKs
  url: packages/hermitcrm-io-packages.yml
- group: build
  href: https://artifacts.apis.io/hermitcrm-io/packages/hermitcrm-io-packages.yml
  title: ''
  type: Packages
  url: packages/hermitcrm-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/hermitcrm-io/security/hermitcrm-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hermitcrm-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hermitcrm.io/
- group: docs
  title: ''
  type: Documentation
  url: https://hermitcrm.io/docs/
- group: operate
  title: ''
  type: ChangeLog
  url: https://hermitcrm.io/changelog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Hermit-CRM
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Hermit-CRM/hermit-crm
- group: operate
  title: ''
  type: SupportLifetime
  url: https://github.com/Hermit-CRM/hermit-crm/blob/main/SECURITY.md
created: '2026-12-25'
description: Hermit CRM is a free, open-source (Apache 2.0) local CRM for founders, freelancers and anyone doing their own sales, built by Gijs Bos. It runs on Mac and Linux and keeps every company, contact and interaction as a Markdown file with YAML front matter in a git folder on your own disk, with a local web app (pipeline board, calendar, outreach drafts, reports). AI agents work with it through the files, the hermitcrm CLI, or a built-in Model Context Protocol server that runs locally over stdio; there is no hosted API or account.
image: https://hermitcrm.io/img/og.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 36 tools listed.
  name: Hermit CRM MCP server
  slug: io-github-hermit-crm-hermit-crm
modified: '2026-12-25'
name: Hermit CRM
nav: Providers
network: true
overview: 'Hermit CRM is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, CRM, Local-First, Open Source, and MCP.


  Hermit CRM''s developer surface includes CLI, changelog, sandbox, authentication, documentation, and 18 more developer resources.'
plans:
- name: Hermit CRM Plans Pricing
  plan_count: 1
  slug: hermitcrm-io-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Hermit CRM Rate Limits
  slug: hermitcrm-io-rate-limits
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 15.1
      score: 28.3
      weight: 0.15
    base: 24.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.45
  coverage:
    artifact_dirs: 18
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 63.3
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Hermit CRM Authentication
  slug: hermitcrm-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Hermit CRM Domain Security
  slug: hermitcrm-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Hermit CRM Vulnerability Disclosure
  slug: hermitcrm-io-vulnerability-disclosure
  summary_line: contact published
slug: hermitcrm-io
tags:
- Company
- CRM
- Local-First
- Open Source
- MCP
- CLI
- Sales
- AI Agents
website: https://hermitcrm.io/
---
