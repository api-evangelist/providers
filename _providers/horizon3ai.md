---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The NodeZero API is a publicly accessible GraphQL API that exposes a subset of the Horizon3.ai Portal: schedule and control autonomous pentest operations, and read pentests, ops, weaknesses, attack pa'
  name: NodeZero GraphQL API
  slug: nodezero-graphql-api
artifact_total: 13
asyncapis:
- description: ''
  name: Horizon3Ai Webhooks
  slug: horizon3ai-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/horizon3ai/plans/horizon3ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/horizon3ai-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://horizon3.ai/resource-center/
- group: company
  title: ''
  type: BlogRSS
  url: https://horizon3.ai/feed/
- group: company
  title: ''
  type: Website
  url: https://horizon3.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.horizon3ai.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.horizon3.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.horizon3.ai/api/graphql/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.horizon3.ai/api/getting_started/
- group: docs
  title: ''
  type: GraphQL
  url: https://api.gateway.horizon3ai.com/v1/graphql
- group: company
  title: ''
  type: Blog
  url: https://horizon3.ai/intelligence/blogs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/horizon3ai
- group: operate
  title: ''
  type: Roadmap
  url: https://horizon3.ai/roadmap/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.horizon3.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://horizon3.ai/use-case/packaging/
- group: start
  title: ''
  type: SignUp
  url: https://portal.horizon3ai.com
- group: start
  title: ''
  type: Login
  url: https://portal.horizon3ai.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://horizon3.ai/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://horizon3.ai/privacy-policy/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.horizon3.ai/
- group: auth
  title: ''
  type: Compliance
  url: https://horizon3.ai/compliance/
- group: auth
  title: ''
  type: Security
  url: https://horizon3.ai/vulnerability-disclosure-policy/
- group: agent
  href: https://artifacts.apis.io/horizon3ai/mcp/horizon3ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/horizon3ai-mcp.yml
- group: build
  href: https://artifacts.apis.io/horizon3ai/cli/horizon3ai-cli.yml
  title: ''
  type: CLI
  url: cli/horizon3ai-cli.yml
- group: build
  href: https://artifacts.apis.io/horizon3ai/packages/horizon3ai-packages.yml
  title: ''
  type: Packages
  url: packages/horizon3ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/horizon3ai/authentication/horizon3ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/horizon3ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/horizon3ai/scopes/horizon3ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/horizon3ai-scopes.yml
- group: agent
  href: https://artifacts.apis.io/horizon3ai/well-known/horizon3ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/horizon3ai-well-known.yml
- group: operate
  href: https://artifacts.apis.io/horizon3ai/changelog/horizon3ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/horizon3ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/horizon3ai/lifecycle/horizon3ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/horizon3ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/horizon3ai/conventions/horizon3ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/horizon3ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/horizon3ai/errors/horizon3ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/horizon3ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/horizon3ai/conformance/horizon3ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/horizon3ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/horizon3ai/data-model/horizon3ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/horizon3ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/horizon3ai/asyncapi/horizon3ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/horizon3ai-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/horizon3ai/security/horizon3ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/horizon3ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/horizon3ai/security/horizon3ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/horizon3ai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/horizon3ai/llms/horizon3ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/horizon3ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/horizon3ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/horizon3ai/privacy/horizon3ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/horizon3ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/horizon3ai/compliance/horizon3ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/horizon3ai-compliance.yml
created: '2026-07-17'
description: Horizon3.ai is a cybersecurity company whose NodeZero platform delivers autonomous penetration testing and continuous security posture management. NodeZero safely attacks your internal, external, cloud, and hybrid environments the way a real adversary would, proving exploitable attack paths, prioritizing the fixes that matter, and verifying that remediations actually work. Horizon3.ai exposes a publicly documented GraphQL API (the NodeZero API) plus an h3-cli command-line tool and a hosted Model Context Protocol (MCP) server, letting teams schedule pentests, retrieve findings, weaknesses, attack paths, credentials, and host inventory, and wire results into CI/CD, ticketing (Jira, ServiceNow), and agentic workflows. NodeZero Federal is FedRAMP High authorized for public-sector use.
finops:
- has_sources: true
  method: derived
  name: Horizon3.ai Finops
  primary_unit: asset
  service_category: ''
  slug: horizon3ai-finops
  template: false
image: https://www.horizon3.ai/wp-content/uploads/2023/08/1200x627-NodeZero-UI_Sankey.jpg
layout: provider
mcp_servers:
- description: Horizon3.ai-hosted Model Context Protocol server exposing NodeZero data and actions to MCP-compliant agents. Backs onto the same NodeZero platform as the GraphQL API. Secured with OAuth 2.1 (PKCE) via
  name: Horizon3.ai MCP Server
  slug: horizon3ai
modified: '2026-10-06'
name: Horizon3.ai
nav: Providers
network: true
overview: 'Horizon3.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cybersecurity, Penetration Testing, and Autonomous Pentesting.


  The Horizon3.ai catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Horizon3.ai''s developer surface includes engineering blog, documentation, API reference, getting-started guide, pricing, signup flow, CLI, and 33 more developer resources.'
plans:
- name: Horizon3.ai Plans Pricing
  plan_count: 9
  slug: horizon3ai-plans-pricing
random_paper: 30
scopes:
- name: Horizon3.ai Scopes
  scope_count: 2
  slug: horizon3ai-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: strong
  composite: 57.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    base: 52.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.02
  coverage:
    artifact_dirs: 29
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 52.4
  previous_composite: 57.0
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: cmmc
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/horizon3ai/horizon3ai-2026-07-25T221429.png
security:
- kind: authentication
  name: Horizon3.ai Authentication
  slug: horizon3ai-authentication
  summary_line: apiKey/http-bearer/oauth2 · 3 schemes
- kind: domain-security
  name: Horizon3.ai Domain Security
  slug: horizon3ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Horizon3.ai Vulnerability Disclosure
  slug: horizon3ai-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Horizon3.ai Trust Center
  slug: horizon3ai-trust-center
  summary_line: FedRAMP High, SOC 2, CMMC 2.0, NIST SP 800-53 Rev. 5
skill_count: 3
skills:
- name: Run an autonomous NodeZero pentest and fetch the report
  slug: horizon3ai-run-autonomous-pentest
  url: https://artifacts.apis.io/horizon3ai/skills/horizon3ai-run-autonomous-pentest.md
- name: Schedule recurring NodeZero pentests
  slug: horizon3ai-schedule-recurring-pentests
  url: https://artifacts.apis.io/horizon3ai/skills/horizon3ai-schedule-recurring-pentests.md
- name: Triage and re-verify NodeZero weaknesses
  slug: horizon3ai-triage-weaknesses
  url: https://artifacts.apis.io/horizon3ai/skills/horizon3ai-triage-weaknesses.md
slug: horizon3ai
tags:
- Company
- Security
- Cybersecurity
- Penetration Testing
- Autonomous Pentesting
- Attack Surface Management
- Exposure Management
- Vulnerability Management
- GraphQL
- Offensive Security
website: https://horizon3.ai
---
