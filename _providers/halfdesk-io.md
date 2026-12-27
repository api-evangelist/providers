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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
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
    openapi_examples: documented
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
  score: 15.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: A local stdio MCP server (npm halfdesk-mcp) that lets Claude Code, Claude Desktop, Cursor, Codex, Hermes or a LangChain agent list and read suites, read and write records, start, stop, resume and undo
  name: Halfdesk MCP Server
  slug: halfdesk-mcp-server
- description: The public, anonymous JSON catalog of services a suite can connect to (MCP sign-in, command-line tool, key names, key pages and free-plan notes) that the Halfdesk app ships and refreshes from GET /v1/
  name: Halfdesk Services Catalog
  slug: halfdesk-services-catalog
- description: 'The halfdesk CLI (npm halfdesk) builds, validates, previews, packs and submits AI Suites from a coding agent with non-interactive commands, --json output and stable exit codes, against the suite.yaml '
  name: Halfdesk CLI and suite.yaml Manifest
  slug: halfdesk-suite-manifest
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/halfdesk-io/plans/halfdesk-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/halfdesk-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/halfdesk-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/halfdesk-io/cli/halfdesk-io-cli.yml
  title: ''
  type: CLI
  url: cli/halfdesk-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/halfdesk-io/changelog/halfdesk-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/halfdesk-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/halfdesk-io/conventions/halfdesk-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/halfdesk-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/halfdesk-io/sandbox/halfdesk-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/halfdesk-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/halfdesk-io/security/halfdesk-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/halfdesk-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/halfdesk-io/authentication/halfdesk-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/halfdesk-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/halfdesk-io/lifecycle/halfdesk-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/halfdesk-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/halfdesk-io/conformance/halfdesk-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/halfdesk-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/halfdesk-io/llms/halfdesk-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/halfdesk-io-llms.txt
- group: other
  href: https://artifacts.apis.io/halfdesk-io/hosts/halfdesk-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/halfdesk-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/halfdesk-io/integrations/halfdesk-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/halfdesk-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/halfdesk-io/vendors/halfdesk-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/halfdesk-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/halfdesk-io/packages/halfdesk-io-packages.yml
  title: ''
  type: SDKs
  url: packages/halfdesk-io-packages.yml
- group: build
  href: https://artifacts.apis.io/halfdesk-io/packages/halfdesk-io-packages.yml
  title: ''
  type: Packages
  url: packages/halfdesk-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/halfdesk-io/security/halfdesk-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/halfdesk-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://halfdesk.io/
- group: docs
  title: ''
  type: Documentation
  url: https://halfdesk.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://halfdesk.io/docs/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://halfdesk.io/docs/install
- group: operate
  title: ''
  type: ChangeLog
  url: https://halfdesk.io/changelog
- group: operate
  title: ''
  type: Roadmap
  url: https://halfdesk.io/roadmap
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ArtKeyAi
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/ArtKeyAi/halfdesk
- group: operate
  title: ''
  type: Support
  url: https://github.com/ArtKeyAi/halfdesk/issues
- group: auth
  title: ''
  type: Security
  url: https://halfdesk.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://halfdesk.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://halfdesk.io/terms
- group: company
  title: ''
  type: About
  url: https://halfdesk.io/about
- group: other
  title: ''
  type: Download
  url: https://halfdesk.io/download
- group: other
  title: ''
  type: Marketplace
  url: https://halfdesk.io/suites
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://halfdesk.io/privacy
created: '2026-12-25'
description: 'Halfdesk, made by ArtKey AI (ArtKey Ai LLC), is a free, open-source (Apache-2.0) desktop app for Windows, macOS and Linux that turns each AI workflow into an AI Suite: a folder with a suite.yaml manifest, an AGENTS.md SOP, subagents, typed actions, records and a React dashboard, run by the AI agents the user already has (Claude Code, Codex, Antigravity, a provider key or a local model), with approvals before anything is sent, published, deleted or paid for. Its machine surfaces are a local stdio MCP server (halfdesk-mcp) that lets other agents read and run suites, the non-interactive halfdesk CLI for building suites, a published JSON Schema for suite.yaml, a LangChain package and a public services catalog.'
examples:
- key_count: 3
  name: Halfdesk V1 Services
  slug: halfdesk-io-v1-services
image: https://halfdesk.io/opengraph-image
json_schemas:
- name: suite.yaml
  property_count: 24
  slug: halfdesk-io-suite
layout: provider
mcp_servers:
- description: MCP server; 30 tools listed.
  name: Halfdesk MCP server
  slug: io-github-artkeyai-halfdesk-mcp
modified: '2026-12-25'
name: Halfdesk
nav: Providers
network: true
overview: 'Halfdesk is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Desktop Applications, MCP, and Open Source.


  Halfdesk''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 26 more developer resources.'
plans:
- name: Halfdesk Plans Pricing
  plan_count: 1
  slug: halfdesk-io-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Halfdesk Rate Limits
  slug: halfdesk-io-rate-limits
score:
  band: developing
  composite: 41.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.76
      facet: regulatory
      mean: 15.1
      score: 33.5
      weight: 0.15
    base: 39.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.86
  coverage:
    artifact_dirs: 21
    catalog_earned: 48.4
    catalog_earned_first_party: 8.0
    catalog_gap: 66.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 16.3
    developer_ergonomics: 74.4
    discoverability: 68.3
    operational_transparency: 33.3
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Halfdesk Authentication
  slug: halfdesk-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Halfdesk Domain Security
  slug: halfdesk-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Halfdesk Vulnerability Disclosure
  slug: halfdesk-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 1
skills:
- name: halfdesk-suite
  slug: halfdesk-io-halfdesk-suite
  url: https://artifacts.apis.io/halfdesk-io/skills/halfdesk-io-halfdesk-suite.md
slug: halfdesk-io
tags:
- Company
- AI Agents
- Desktop Applications
- MCP
- Open Source
- Workflow Automation
- Developer Tools
- CLI
website: https://halfdesk.io/
---
