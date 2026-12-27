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
  score: 12.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Local stdio Model Context Protocol server installed by npx delimit-cli setup into AI coding assistants, exposing OpenAPI lint, diff and semver classification, a cross-session ledger and memory, govern
  name: Delimit MCP Server
  slug: delimit-mcp-server
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/delimit-ai/llms/delimit-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/delimit-ai-llms.txt
- group: commercial
  href: https://artifacts.apis.io/delimit-ai/plans/delimit-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/delimit-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/delimit-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/delimit-ai/cli/delimit-ai-cli.yml
  title: ''
  type: CLI
  url: cli/delimit-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/delimit-ai/changelog/delimit-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/delimit-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/delimit-ai/conventions/delimit-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/delimit-ai-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/delimit-ai/delimit-mcp-server/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/delimit-ai/security/delimit-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/delimit-ai-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/delimit-ai/lifecycle/delimit-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/delimit-ai-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/delimit-ai/mcp/delimit-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/delimit-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/delimit-ai/hosts/delimit-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/delimit-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/delimit-ai/integrations/delimit-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/delimit-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/delimit-ai/vendors/delimit-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/delimit-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/delimit-ai/packages/delimit-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/delimit-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/delimit-ai/packages/delimit-ai-packages.yml
  title: ''
  type: Packages
  url: packages/delimit-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/delimit-ai/security/delimit-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/delimit-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://delimit.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://delimit.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://delimit.ai/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://delimit.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/delimit-ai
- group: operate
  title: ''
  type: Roadmap
  url: https://delimit.ai/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://delimit.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://delimit.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://delimit.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://delimit.ai/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://delimit.ai/status
- group: other
  title: ''
  type: Playground
  url: https://delimit.ai/playground
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://delimit.ai/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://delimit.ai/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://delimit.ai/privacy
- group: operate
  title: ''
  type: SupportLifetime
  url: https://github.com/delimit-ai/delimit-mcp-server/blob/main/SECURITY.md
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://delimit.ai/api/mcp
  - status: 200
    url: https://delimit.ai/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'Delimit (operated by Jamsons Holdings LLC) builds developer-side controls for AI coding work: an OpenAPI merge gate that detects breaking API contract changes on pull requests via a GitHub Action, a local CLI and stdio MCP server that give Claude Code, Codex, Cursor and Antigravity shared local memory, a task ledger and session handoffs, multi-model deliberation, and signed, replayable attestations of AI-assisted changes. The core tools are MIT open source and run locally; a Pro plan adds signed merge receipts, scanner ingestion and semantic memory search.'
image: https://delimit.ai/opengraph-image?f13a9e21847e05f3
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 49 tools listed.
  name: Delimit MCP Server
  slug: io-github-delimit-ai-delimit-mcp-server
modified: '2026-12-24'
name: Delimit
nav: Providers
network: true
overview: 'Delimit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, API Governance, Breaking Changes, OpenAPI, and MCP.


  Delimit''s developer surface includes CLI, changelog, documentation, getting-started guide, engineering blog, pricing, and 26 more developer resources.'
plans:
- name: Delimit Plans Pricing
  plan_count: 3
  slug: delimit-ai-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Delimit Rate Limits
  slug: delimit-ai-rate-limits
score:
  band: thin
  composite: 38.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    base: 35.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.8
  coverage:
    artifact_dirs: 16
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 63.3
    operational_transparency: 47.6
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Delimit Domain Security
  slug: delimit-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Delimit Vulnerability Disclosure
  slug: delimit-ai-vulnerability-disclosure
  summary_line: contact published
skill_count: 8
skills:
- name: api-check
  slug: delimit-ai-api-check
  url: https://artifacts.apis.io/delimit-ai/skills/delimit-ai-api-check.md
- name: explain-change
  slug: delimit-ai-explain-change
  url: https://artifacts.apis.io/delimit-ai/skills/delimit-ai-explain-change.md
- name: handoff
  slug: delimit-ai-handoff
  url: https://artifacts.apis.io/delimit-ai/skills/delimit-ai-handoff.md
- name: panel-setup
  slug: delimit-ai-panel-setup
  url: https://artifacts.apis.io/delimit-ai/skills/delimit-ai-panel-setup.md
- name: panel
  slug: delimit-ai-panel
  url: https://artifacts.apis.io/delimit-ai/skills/delimit-ai-panel.md
- name: record
  slug: delimit-ai-record
  url: https://artifacts.apis.io/delimit-ai/skills/delimit-ai-record.md
- name: resume
  slug: delimit-ai-resume
  url: https://artifacts.apis.io/delimit-ai/skills/delimit-ai-resume.md
- name: spec-health
  slug: delimit-ai-spec-health
  url: https://artifacts.apis.io/delimit-ai/skills/delimit-ai-spec-health.md
slug: delimit-ai
tags:
- Company
- API Governance
- Breaking Changes
- OpenAPI
- MCP
- AI Coding Assistants
- Developer Tools
- GitHub Actions
- CLI
- Attestation
website: https://delimit.ai/
---
