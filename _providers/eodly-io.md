---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read‑only API for AI agents to fetch a team's end‑of‑day reports and roster.
  name: Eodly API
  slug: eodly-api
- baseURL: https://eodly.io
  baseurl_source: declared
  description: 'The Eodly API lets AI agents and scripts read a workspace''s end-of-day reports (what got done, who is silent, who is slipping) and its team roster. Authenticate with an org-scoped API key as a Bearer '
  name: Eodly API API
  slug: eodly-api-api
artifact_total: 14
common:
- group: design
  href: https://artifacts.apis.io/eodly-io/rules/eodly-io-rules.yml
  title: ''
  type: Spectral
  url: rules/eodly-io-rules.yml
- group: design
  href: https://artifacts.apis.io/eodly-io/json-ld/eodly-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/eodly-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/eodly-io/vocabulary/eodly-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eodly-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/eodly-io/conformance/eodly-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eodly-io-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/eodly-io/plans/eodly-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eodly-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/eodly-io/data-model/eodly-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eodly-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/eodly-io/cli/eodly-io-cli.yml
  title: ''
  type: CLI
  url: cli/eodly-io-cli.yml
- group: design
  href: https://artifacts.apis.io/eodly-io/conventions/eodly-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/eodly-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/eodly-io/security/eodly-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/eodly-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/eodly-io/authentication/eodly-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eodly-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/eodly-io/errors/eodly-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eodly-io-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/eodly-io/llms/eodly-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eodly-io-llms.txt
- group: build
  href: https://artifacts.apis.io/eodly-io/mcp/eodly-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/eodly-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/eodly-io/mcp/eodly-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/eodly-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/eodly-io/well-known/eodly-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eodly-io-security.txt
- group: agent
  href: https://artifacts.apis.io/eodly-io/well-known/eodly-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eodly-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/eodly-io/hosts/eodly-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eodly-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/eodly-io/vendors/eodly-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eodly-io-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://eodly.io/login
- group: start
  title: ''
  type: GettingStarted
  url: https://eodly.io/docs/mcp-server
- group: auth
  href: https://artifacts.apis.io/eodly-io/security/eodly-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/eodly-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/eodly-io/security/eodly-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eodly-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eodly.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://eodly.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://eodly.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://eodly.io/openapi.json
- group: company
  title: ''
  type: Blog
  url: https://eodly.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://eodly.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eodly.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eodly.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://eodly.io/openapi.json
  - status: 401
    url: https://eodly.io/mcp
  - status: 200
    url: https://eodly.io/
  reason: partner-login
  state: gated
created: '2026-11-06'
description: Eodly provides end‑of‑day reporting for remote and mixed teams. It integrates with Slack, Telegram, Discord, GitHub and Linear to collect daily check‑ins, then generates a sourced report showing who completed work, who is silent, and any blockers. The service is aimed at founders, CEOs and team leads who need a quick, automated snapshot of daily progress without requiring new tools or forms. Eodly also offers a read‑only REST API for developers and AI agents to access reports programmatically.
image: https://eodly.io/og-evening-page.png
json_schemas:
- name: ApiRoot
  property_count: 9
  slug: eodly-io-api-root
- name: Identity
  property_count: 2
  slug: eodly-io-identity
- name: Report
  property_count: 5
  slug: eodly-io-report
- name: ReportSummary
  property_count: 5
  slug: eodly-io-report-summary
- name: TeamMember
  property_count: 6
  slug: eodly-io-team-member
jsonld:
- class_count: 6
  name: Eodly Io Context
  property_count: 24
  slug: eodly-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at eodly.io.
  name: Eodly MCP Server
  slug: eodly-io-mcp-yml
modified: '2026-11-06'
name: Eodly
nav: Providers
network: true
overview: 'Eodly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Company, Productivity, Remote Work, Team Management, and Reporting.


  The Eodly catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Eodly''s developer surface includes CLI, authentication, getting-started guide, documentation, API reference, engineering blog, pricing, and 23 more developer resources.'
plans:
- name: Eodly Plans Pricing
  plan_count: 5
  slug: eodly-io-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Eodly API Rules
  rule_count: 66
  severity_counts:
    error: 63
    hint: 0
    info: 2
    warn: 1
  slug: eodly-io-rules
score:
  band: developing
  composite: 50.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 15.1
      score: 28.3
      weight: 0.15
    base: 48.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.15
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 71.5
    developer_ergonomics: 40.7
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.2
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Eodly Authentication
  slug: eodly-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Eodly Domain Security
  slug: eodly-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Eodly Vulnerability Disclosure
  slug: eodly-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: eodly-io
tags:
- Company
- Productivity
- Remote Work
- Team Management
- Reporting
website: https://eodly.io/
---
