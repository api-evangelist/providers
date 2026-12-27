---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote streamable-HTTP MCP server for publishing HTML or Markdown documents to Onlay links, pulling reader edits and comment threads, patching and replying, and taking documents down. Authenticated wi
  name: Onlay MCP Server
  slug: onlay-mcp-server
artifact_total: 9
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.onlay.io</code
- group: operate
  href: https://artifacts.apis.io/onlay-io/rate-limits/onlay-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/onlay-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/onlay-io/plans/onlay-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/onlay-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/onlay-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/onlay-io/components/onlay-io-components.yml
  title: ''
  type: Components
  url: components/onlay-io-components.yml
- group: build
  href: https://artifacts.apis.io/onlay-io/cli/onlay-io-cli.yml
  title: ''
  type: CLI
  url: cli/onlay-io-cli.yml
- group: design
  href: https://artifacts.apis.io/onlay-io/conventions/onlay-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/onlay-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/onlay-io/conventions/onlay-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/onlay-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/onlay-io/authentication/onlay-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/onlay-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/onlay-io/scopes/onlay-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/onlay-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/onlay-io/lifecycle/onlay-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/onlay-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/onlay-io/errors/onlay-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/onlay-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/onlay-io/conformance/onlay-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/onlay-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/onlay-io/llms/onlay-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onlay-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/onlay-io/well-known/onlay-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/onlay-io-security.txt
- group: agent
  href: https://artifacts.apis.io/onlay-io/well-known/onlay-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/onlay-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/onlay-io/hosts/onlay-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/onlay-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/onlay-io/integrations/onlay-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/onlay-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/onlay-io/vendors/onlay-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/onlay-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/onlay-io/packages/onlay-io-packages.yml
  title: ''
  type: SDKs
  url: packages/onlay-io-packages.yml
- group: build
  href: https://artifacts.apis.io/onlay-io/packages/onlay-io-packages.yml
  title: ''
  type: Packages
  url: packages/onlay-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://onlay.io/security
- group: auth
  href: https://artifacts.apis.io/onlay-io/security/onlay-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/onlay-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/onlay-io/security/onlay-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onlay-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://onlay.io/
- group: docs
  title: ''
  type: Documentation
  url: https://onlay.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://onlay.io/docs#quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://onlay.io/docs#mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://onlay.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.onlay.io/?signup
- group: start
  title: ''
  type: Login
  url: https://app.onlay.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://onlay.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://onlay.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://onlay.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://onlay.io/privacy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://onlay.io/report
created: '2026-12-25'
description: Onlay, from Onlay Ltd (registered in Scotland), publishes an HTML or Markdown file that an AI agent made to a stable, unlisted link. Readers comment on the page and edit its text in place without an account; the agent pulls those edits and comments back as structured data, revises the file and publishes the next version to the same link. Agents connect through a single-binary CLI with an installable skill for Claude Code, Codex, Cursor and T3 Code, or through a remote MCP server at api.onlay.io/mcp secured with OAuth or an API key.
image: https://onlay.io/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.onlay.io over streamable HTTP requiring OAuth; 12 tools listed.
  name: Onlay MCP Server
  slug: io-onlay-onlay
modified: '2026-12-25'
name: Onlay
nav: Providers
network: true
overview: 'Onlay is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Documents, Collaboration, Feedback, and AI Agents.


  Onlay''s developer surface includes CLI, authentication, documentation, getting-started guide, API reference, pricing, signup flow, and 29 more developer resources.'
plans:
- name: Onlay Plans Pricing
  plan_count: 2
  slug: onlay-io-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 6
  name: Onlay Rate Limits
  slug: onlay-io-rate-limits
scopes:
- name: Onlay Scopes
  scope_count: 1
  slug: onlay-io-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 46.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.76
      facet: regulatory
      mean: 15.1
      score: 53.5
      weight: 0.15
    base: 40.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.46
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 72.1
    discoverability: 85.0
    operational_transparency: 38.1
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 53.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Onlay Authentication
  slug: onlay-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Onlay Domain Security
  slug: onlay-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Onlay Vulnerability Disclosure
  slug: onlay-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: create-editable-documents-with-onlay
  slug: onlay-io-create-editable-documents-with-onlay
  url: https://artifacts.apis.io/onlay-io/skills/onlay-io-create-editable-documents-with-onlay.md
slug: onlay-io
tags:
- Company
- Documents
- Collaboration
- Feedback
- AI Agents
- MCP
- Markdown
- Publishing
website: https://onlay.io/
---
