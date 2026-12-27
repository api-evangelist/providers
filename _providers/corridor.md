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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Corridor Agentic Access
  operation_count: 27
  slug: corridor-agentic-access
  summary_line: 27 operations · 9 acting
api_count: 1
apis:
- baseURL: https://app.corridor.dev/api
  baseurl_source: declared
  description: Access dashboard metrics and AI usage data.
  name: Corridor Dashboard API
  slug: corridor-dashboard-api
- baseURL: https://app.corridor.dev/api
  baseurl_source: declared
  description: Retrieve and manage security findings across projects.
  name: Corridor Findings API
  slug: corridor-findings-api
- baseURL: https://app.corridor.dev/api
  baseurl_source: declared
  description: Manage per-project security guardrails (reports) and packs.
  name: Corridor Guardrails API
  slug: corridor-guardrails-api
- baseURL: https://app.corridor.dev/api
  baseurl_source: declared
  description: Access pull request review results and AI analysis.
  name: Corridor PR Reviews API
  slug: corridor-pr-reviews-api
- baseURL: https://app.corridor.dev/api
  baseurl_source: declared
  description: List and inspect projects (connected repositories).
  name: Corridor Projects API
  slug: corridor-projects-api
- baseURL: https://app.corridor.dev/api
  baseurl_source: declared
  description: Manage team configuration, members, and permissions.
  name: Corridor Teams API
  slug: corridor-teams-api
artifact_total: 21
collections:
- collection_type: open
  name: Corridor Dashboard API
  slug: open-corridor-dashboard-api
- collection_type: open
  name: Corridor Dashboard Findings API
  slug: open-corridor-findings-api
- collection_type: open
  name: Corridor Dashboard Guardrails API
  slug: open-corridor-guardrails-api
- collection_type: open
  name: Corridor Dashboard Projects API
  slug: open-corridor-projects-api
- collection_type: open
  name: Corridor Dashboard Teams API
  slug: open-corridor-teams-api
common:
- group: other
  href: https://artifacts.apis.io/corridor/overlays/corridor-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/corridor-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://corridor.dev
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.corridor.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.corridor.dev
- group: docs
  title: ''
  type: APIReference
  url: https://docs.corridor.dev/api/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.corridor.dev/getting-started/quickstart
- group: company
  title: ''
  type: Blog
  url: https://corridor.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://corridor.dev/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.corridor.dev
- group: commercial
  title: ''
  type: TermsOfService
  url: https://corridor.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corridor.dev/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:support@corridor.dev
- group: operate
  title: ''
  type: StatusPage
  url: https://status.corridor.dev
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.corridor.dev/changelog
- group: agent
  href: https://artifacts.apis.io/corridor/mcp/corridor-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/corridor-mcp.yml
- group: build
  href: https://artifacts.apis.io/corridor/cli/corridor-cli.yml
  title: ''
  type: CLI
  url: cli/corridor-cli.yml
- group: agent
  href: https://artifacts.apis.io/corridor/llms/corridor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/corridor-llms.txt
- group: agent
  href: https://artifacts.apis.io/corridor/well-known/corridor-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/corridor-well-known.yml
- group: auth
  href: https://artifacts.apis.io/corridor/well-known/corridor-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/corridor-security.txt
- group: design
  href: https://artifacts.apis.io/corridor/lifecycle/corridor-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/corridor-lifecycle.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.corridor.dev
- group: auth
  title: ''
  type: Security
  url: https://corridor.dev/security
- group: auth
  href: https://artifacts.apis.io/corridor/security/corridor-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/corridor-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/corridor/security/corridor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corridor-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/corridor/authentication/corridor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/corridor-authentication.yml
- group: operate
  href: https://artifacts.apis.io/corridor/changelog/corridor-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/corridor-changelog.yml
- group: agent
  href: https://artifacts.apis.io/corridor/skills/corridor-triage-findings.md
  title: ''
  type: AgentSkill
  url: skills/corridor-triage-findings.md
- group: agent
  href: https://artifacts.apis.io/corridor/skills/corridor-manage-guardrails.md
  title: ''
  type: AgentSkill
  url: skills/corridor-manage-guardrails.md
- group: agent
  href: https://artifacts.apis.io/corridor/skills/corridor-pr-review-lookup.md
  title: ''
  type: AgentSkill
  url: skills/corridor-pr-review-lookup.md
- group: commercial
  href: https://artifacts.apis.io/corridor/terms/corridor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/corridor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/corridor/privacy/corridor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/corridor-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/corridor/compliance/corridor-compliance.yml
  title: ''
  type: Attestations
  url: compliance/corridor-compliance.yml
- group: other
  href: https://artifacts.apis.io/corridor/eligibility/corridor-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/corridor-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/corridor/ai-preferences/corridor-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/corridor-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/corridor/data-license/corridor-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/corridor-data-license.yml
created: '2026-07-17'
description: 'Corridor is a security company building the security layer for AI coding. Founded by Jack Cable (former CISA) and backed by Felicis, Corridor secures AI-generated code at the source: it plugs into AI coding assistants and IDEs (Claude Code, Cursor, VS Code, Codex, Devin, Factory) to deliver real-time security guardrails as code is generated, automated security PR reviews on GitHub and GitLab, pre-commit scanning, findings management, and MCP compliance enforcement. Corridor exposes a REST API and an official hosted Model Context Protocol (MCP) server so agents and CI/CD pipelines can query findings, manage guardrails, look up PR reviews, and read dashboard data.'
image: https://www.corridor.dev/icon.svg
layout: provider
mcp_servers:
- description: Remote MCP server at app.corridor.dev over HTTP; 7 tools listed.
  name: Corridor MCP Server
  slug: corridor
modified: '2026-07-18'
name: Corridor
nav: Providers
network: true
overview: 'Corridor publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Dashboard API, Findings API, Guardrails API, and 3 more. Tagged areas include Company, Security, Application Security, AI Coding, and Code Security.


  The Corridor catalog on APIs.io includes 1 Spectral governance ruleset.


  Corridor''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, support, and 28 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Corridor API Rules
  rule_count: 63
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 3
  slug: corridor-rules
score:
  band: developing
  composite: 40.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.42
  coverage:
    artifact_dirs: 32
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 15.2
    developer_ergonomics: 66.9
    discoverability: 75.0
    operational_transparency: 21.4
  previous_composite: 40.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/corridor/corridor-2026-07-25T210442.png
security:
- kind: authentication
  name: Corridor Authentication
  slug: corridor-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Corridor Domain Security
  slug: corridor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Corridor Vulnerability Disclosure
  slug: corridor-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Corridor Trust Center
  slug: corridor-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: Manage Corridor project guardrails
  slug: corridor-manage-guardrails
  url: https://artifacts.apis.io/corridor/skills/corridor-manage-guardrails.md
- name: Look up Corridor PR security reviews
  slug: corridor-pr-review-lookup
  url: https://artifacts.apis.io/corridor/skills/corridor-pr-review-lookup.md
- name: Triage Corridor security findings
  slug: corridor-triage-findings
  url: https://artifacts.apis.io/corridor/skills/corridor-triage-findings.md
slug: corridor
tags:
- Company
- Security
- Application Security
- AI Coding
- Code Security
- Developer Tools
- Guardrails
- MCP
- Static Analysis
- DevSecOps
website: https://corridor.dev
---
