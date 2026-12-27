---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://hooks.macroscope.com
  baseurl_source: declared
  description: The Workspaces API from Macroscope — 2 operation(s) for workspaces.
  name: Macroscope Workspaces API
  slug: macroscope-workspaces-api
artifact_total: 7
asyncapis:
- description: ''
  name: Macroscope Webhooks
  slug: macroscope-webhooks
collections:
- collection_type: open
  name: Macroscope Agent Webhook Workspaces API
  slug: open-macroscope-workspaces-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.macroscope.com/blog/
- group: company
  title: ''
  type: Website
  url: https://www.macroscope.com/
- group: agent
  href: https://artifacts.apis.io/macroscope/mcp/macroscope-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/macroscope-mcp.yml
- group: other
  href: https://artifacts.apis.io/macroscope/overlays/macroscope-webhook-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/macroscope-webhook-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/macroscope/security/macroscope-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/macroscope-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.macroscope.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.macroscope.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.macroscope.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.macroscope.com/setup-instructions
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.macroscope.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.macroscope.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/prassoai
- group: operate
  title: ''
  type: Support
  url: https://docs.macroscope.com/contact
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.macroscope.com/changelog
- group: operate
  href: https://artifacts.apis.io/macroscope/changelog/macroscope-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/macroscope-changelog.yml
- group: design
  href: https://artifacts.apis.io/macroscope/lifecycle/macroscope-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/macroscope-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/macroscope/llms/macroscope-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/macroscope-llms.txt
- group: build
  href: https://artifacts.apis.io/macroscope/packages/macroscope-packages.yml
  title: ''
  type: Packages
  url: packages/macroscope-packages.yml
- group: build
  href: https://artifacts.apis.io/macroscope/cli/macroscope-cli.yml
  title: ''
  type: CLI
  url: cli/macroscope-cli.yml
- group: agent
  href: https://artifacts.apis.io/macroscope/well-known/macroscope-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/macroscope-well-known.yml
- group: agent
  href: https://artifacts.apis.io/macroscope/skills/macroscope-weekly-changes-digest.md
  title: ''
  type: AgentSkill
  url: skills/macroscope-weekly-changes-digest.md
created: '2026-07-17'
description: Macroscope is an AI code-intelligence platform (GitHub org prassoai) that connects to a team's codebase and workflow tools to review pull requests, answer questions, and take action. Its three surfaces are an Agent (query the codebase and trigger actions via Slack, GitHub, or an HTTP API), Code Review (automatic bug detection, PR descriptions, and fixes on every pull request), and Status (commit summaries, area classification, productivity insights, and sprint reports). Macroscope integrates with GitHub, Slack, Jira, Linear, BigQuery, PostHog, LaunchDarkly, and GCP Cloud Logging, ships a local CLI plus plugins for Claude Code, Codex, Cursor, and OpenCode, and exposes a public agent webhook API. Billing is usage-based (prepaid, Stripe-metered). Macroscope is backed by Lightspeed Venture Partners. Enriched into the API Evangelist network from its public developer documentation.
image: https://macroscope.com/assets/macroscop-logo-black.svg
layout: provider
modified: '2026-10-06'
name: Macroscope
nav: Providers
network: true
overview: 'Macroscope publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Workspaces API. Tagged areas include Company, AI Code Review, Code Intelligence, Developer Tools, and Pull Requests.


  The Macroscope catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Macroscope''s developer surface includes engineering blog, documentation, API reference, getting-started guide, pricing, signup flow, support, and 14 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Macroscope API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: macroscope-rules
score:
  band: thin
  composite: 34.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.67
  coverage:
    artifact_dirs: 25
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 22.7
    developer_ergonomics: 66.9
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 34.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/macroscope/macroscope-2026-07-25T225824.png
security:
- kind: authentication
  name: Macroscope Authentication
  slug: macroscope-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Macroscope Domain Security
  slug: macroscope-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: macroscope-weekly-changes-digest
  slug: macroscope-weekly-changes-digest
  url: https://artifacts.apis.io/macroscope/skills/macroscope-weekly-changes-digest.md
slug: macroscope
tags:
- Company
- AI Code Review
- Code Intelligence
- Developer Tools
- Pull Requests
- Agents
- Webhook
- DevOps
website: https://www.macroscope.com/
---
