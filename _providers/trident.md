---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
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
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: templated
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://app.usetrident.dev
  baseurl_source: declared
  description: REST API under /api/public on app.usetrident.dev for querying an AI agent inventory and security findings, triggering red-team campaigns, scanning prompts with the runtime firewall, reading firewall r
  name: Trident Public API
  slug: trident-api
- description: Remote, OAuth 2.1-authenticated Model Context Protocol server, one HTTP endpoint per organization, that gives AI clients the security backlog, web-application pentest history and cloud posture, and ca
  name: Trident MCP Server
  slug: trident-mcp-server
artifact_total: 21
common:
- group: operate
  href: https://artifacts.apis.io/trident/rate-limits/trident-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trident-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/trident/rules/trident-rules.yml
  title: ''
  type: Spectral
  url: rules/trident-rules.yml
- group: design
  href: https://artifacts.apis.io/trident/json-ld/trident-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trident-context.jsonld
- group: design
  href: https://artifacts.apis.io/trident/vocabulary/trident-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trident-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/trident/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trident/data-model/trident-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trident-data-model.yml
- group: build
  href: https://artifacts.apis.io/trident/cli/trident-cli.yml
  title: ''
  type: CLI
  url: cli/trident-cli.yml
- group: design
  href: https://artifacts.apis.io/trident/conventions/trident-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trident-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trident.security/security
- group: auth
  href: https://artifacts.apis.io/trident/authentication/trident-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trident-authentication.yml
- group: auth
  href: https://artifacts.apis.io/trident/scopes/trident-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/trident-scopes.yml
- group: design
  href: https://artifacts.apis.io/trident/errors/trident-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trident-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trident/conformance/trident-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trident-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trident/llms/trident-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trident-llms.txt
- group: agent
  href: https://artifacts.apis.io/trident/llms/trident-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trident-docs-llms.txt
- group: other
  href: https://artifacts.apis.io/trident/a2a/trident-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/trident-a2a.yml
- group: build
  href: https://artifacts.apis.io/trident/mcp/trident-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/trident-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/trident/mcp/trident-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trident-mcp.yml
- group: auth
  href: https://artifacts.apis.io/trident/well-known/trident-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trident-security.txt
- group: agent
  href: https://artifacts.apis.io/trident/well-known/trident-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trident-well-known.yml
- group: other
  href: https://artifacts.apis.io/trident/hosts/trident-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trident-hosts.yml
- group: build
  href: https://artifacts.apis.io/trident/integrations/trident-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/trident-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/trident/vendors/trident-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trident-vendors.yml
- group: build
  href: https://artifacts.apis.io/trident/packages/trident-packages.yml
  title: ''
  type: SDKs
  url: packages/trident-packages.yml
- group: build
  href: https://artifacts.apis.io/trident/packages/trident-packages.yml
  title: ''
  type: Packages
  url: packages/trident-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.usetrident.dev
- group: company
  title: ''
  type: Website
  url: https://trident.security/
- group: auth
  href: https://artifacts.apis.io/trident/security/trident-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/trident-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/trident/security/trident-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/trident-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/trident/security/trident-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trident-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.usetrident.dev/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.usetrident.dev/quickstart
- group: company
  title: ''
  type: Blog
  url: https://trident.security/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://trident.security/blog/feed.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/esprit-labs
- group: start
  title: ''
  type: Login
  url: https://app.tridentsecurity.io/sign-in
- group: start
  title: ''
  type: SignUp
  url: https://app.tridentsecurity.io/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trident.security/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trident.security/terms
- group: auth
  title: ''
  type: Security
  url: https://trident.security/security
- group: build
  title: ''
  type: Integrations
  url: https://trident.security/integrations
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tridentsecure
- group: other
  title: ''
  type: X
  url: https://x.com/TridentSecures
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://trident.security/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://mcp.trident.security/mcp
  - status: 200
    url: https://trident.security/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Trident Security (trident.security, formerly tridentsecurity.io), operated by Esprit Labs Inc. and backed by Y Combinator, is an AI-powered security platform for continuous web and API penetration testing, pull request security review and cloud attack-path analysis across AWS, Azure, Google Cloud and Kubernetes. Developers reach it through a REST API authenticated with HTTP Basic project keys (agents, findings, red-team campaigns, firewall scan and an OpenAI/Anthropic LLM gateway), TypeScript and Python SDKs, the tridentctl CLI, and a remote OAuth 2.1 MCP server for coding agents.
image: https://trident.security/og/home.png?rev=2
json_schemas:
- name: GetApiPublicTridentFindingsResponse
  property_count: 2
  slug: trident-get-api-public-trident-findings-response
- name: GetApiPublicTridentRedteamCampaignJobidResponse
  property_count: 8
  slug: trident-get-api-public-trident-redteam-campaign-jobid-response
- name: PostApiPublicTridentRedteamCampaignRequest
  property_count: 12
  slug: trident-post-api-public-trident-redteam-campaign-request
- name: PostApiPublicTridentRedteamGarakRequest
  property_count: 9
  slug: trident-post-api-public-trident-redteam-garak-request
- name: PostApiPublicTridentRedteamRunRequest
  property_count: 8
  slug: trident-post-api-public-trident-redteam-run-request
- name: PostApiPublicTridentSelfReportRequest
  property_count: 6
  slug: trident-post-api-public-trident-self-report-request
jsonld:
- class_count: 20
  name: Trident Context
  property_count: 68
  slug: trident-context
layout: provider
mcp_servers:
- description: 'A remote, OAuth-authenticated Model Context Protocol server giving AI clients the security backlog with file and line context, web-application pentest history and cloud posture; it can start pentests '
  name: Trident MCP server
  slug: trident-mcp-server
modified: '2026-12-24'
name: Trident Security
nav: Providers
network: true
overview: 'Trident Security is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Trident Public API, and 1 more. Tagged areas include Company, Security, Penetration Testing, Cloud Security, and AI Security.


  The Trident Security catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Trident Security''s developer surface includes CLI, authentication, documentation, getting-started guide, engineering blog, signup flow, and 38 more developer resources.'
plans:
- name: Trident Security Plans Pricing
  plan_count: 0
  slug: trident-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 2
  name: Trident Security Rate Limits
  slug: trident-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Trident Security API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: trident-rules
scopes:
- name: Trident Security Scopes
  scope_count: 9
  slug: trident-scopes
  summary_line: 9 scopes
score:
  band: developing
  composite: 47.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.18
      facet: regulatory
      mean: 15.1
      score: 49.6
      weight: 0.15
    base: 42.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.72
  coverage:
    artifact_dirs: 26
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 62.2
    discoverability: 78.3
    operational_transparency: 33.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 49.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Trident Security Authentication
  slug: trident-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Trident Security Domain Security
  slug: trident-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Trident Security Vulnerability Disclosure
  slug: trident-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Trident Security Trust Center
  slug: trident-trust-center
  summary_line: SOC 2
skill_count: 3
skills:
- name: trident-firewall-scan
  slug: trident-firewall-scan
  url: https://artifacts.apis.io/trident/skills/trident-firewall-scan.md
- name: trident-run-redteam-campaign
  slug: trident-run-redteam-campaign
  url: https://artifacts.apis.io/trident/skills/trident-run-redteam-campaign.md
- name: trident-triage-findings
  slug: trident-triage-findings
  url: https://artifacts.apis.io/trident/skills/trident-triage-findings.md
slug: trident
tags:
- Company
- Security
- Penetration Testing
- Cloud Security
- AI Security
- Application Security
- MCP
website: https://trident.security/
---
