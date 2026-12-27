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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://app.jikida.io/api
  baseurl_source: declared
  description: 'Bearer-token HTTP API behind the Jikida.io dashboard: read the site WAF policy (version, plan, rules, endpoint rules, deception) that the fail-open SDKs cache, and read machine-readable public status '
  name: Jikida.io REST API
  slug: jikida-io-rest-api
- description: 'Model Context Protocol server published as the npm package @jikida/mcp (stdio transport) that gives Claude Code, Cursor, Windsurf, Codex and VS Code Jikida security tools: run a live or deep pentest, '
  name: Jikida.io Security MCP Server
  slug: jikida-io-mcp-server
artifact_total: 14
asyncapis:
- description: ''
  name: Jikida Io Webhooks
  slug: jikida-io-webhooks
common:
- group: operate
  title: ''
  type: StatusPage
  url: https://app.jikida.io/status
- group: operate
  href: https://artifacts.apis.io/jikida-io/rate-limits/jikida-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jikida-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jikida-io/plans/jikida-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jikida-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/jikida-io/rules/jikida-io-rules.yml
  title: ''
  type: Spectral
  url: rules/jikida-io-rules.yml
- group: design
  href: https://artifacts.apis.io/jikida-io/vocabulary/jikida-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jikida-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/jikida-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/jikida-io/asyncapi/jikida-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/jikida-io-webhooks.yml
- group: build
  href: https://artifacts.apis.io/jikida-io/cli/jikida-io-cli.yml
  title: ''
  type: CLI
  url: cli/jikida-io-cli.yml
- group: design
  href: https://artifacts.apis.io/jikida-io/conventions/jikida-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/jikida-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://jikida.io/tos
- group: auth
  href: https://artifacts.apis.io/jikida-io/authentication/jikida-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jikida-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/jikida-io/conformance/jikida-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jikida-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jikida-io/llms/jikida-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jikida-io-llms.txt
- group: build
  href: https://artifacts.apis.io/jikida-io/mcp/jikida-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/jikida-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/jikida-io/mcp/jikida-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jikida-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/jikida-io/well-known/jikida-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jikida-io-security.txt
- group: agent
  href: https://artifacts.apis.io/jikida-io/well-known/jikida-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jikida-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/jikida-io/hosts/jikida-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/jikida-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/jikida-io/integrations/jikida-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/jikida-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/jikida-io/packages/jikida-io-packages.yml
  title: ''
  type: SDKs
  url: packages/jikida-io-packages.yml
- group: build
  href: https://artifacts.apis.io/jikida-io/packages/jikida-io-packages.yml
  title: ''
  type: Packages
  url: packages/jikida-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/jikida-io/security/jikida-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jikida-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jikida-io/security/jikida-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jikida-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jikida.io/
- group: docs
  title: ''
  type: Documentation
  url: https://jikida.io/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.jikida.io/developer
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/unesLam/jikida
- group: start
  title: ''
  type: Login
  url: https://app.jikida.io/login
- group: start
  title: ''
  type: SignUp
  url: https://app.jikida.io/register
- group: commercial
  title: ''
  type: Pricing
  url: https://jikida.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jikida.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jikida.io/tos
- group: start
  title: ''
  type: GettingStarted
  url: https://jikida.io/install-security-sdk
- group: operate
  title: ''
  type: Support
  url: https://jikida.io/app-support
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://jikida.io/privacy
created: '2026-12-25'
description: Jikida.io is a developer-first security toolkit built by Next Labs LLC (Sheridan, Wyoming, US) for developers and vibe coders. It pentests and scans live websites, apps, code and GitHub repositories for vulnerabilities and exposed keys, blocks attacks and bad bots with a managed, fail-open WAF delivered through one-line SDKs or a CNAME edge, rate-limits API endpoints automatically, generates GDPR/CCPA/WCAG compliance documents, and monitors uptime, SSL and domain expiry with public status pages and a call-style mobile alarm app. Developers reach it through a bearer-token REST API on app.jikida.io, a stdio MCP server (@jikida/mcp) for Claude Code, Cursor, Windsurf and VS Code, agent skills, the @jikida/scan CLI and a WordPress plugin. Jikida (지키다) is Korean for 'to protect'.
image: https://jikida.io/assets/og-image.png
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 20 tools listed.
  name: Jikida.io MCP Server
  slug: io-jikida-mcp
modified: '2026-12-25'
name: Jikida.io
nav: Providers
network: true
overview: 'Jikida.io is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including REST API, and 1 more. Tagged areas include Company, Security, Web Application Firewall, Penetration Testing, and Vulnerability Scanning.


  The Jikida.io catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Jikida.io''s developer surface includes CLI, authentication, documentation, signup flow, pricing, getting-started guide, support, and 28 more developer resources.'
plans:
- name: Jikida.io Plans Pricing
  plan_count: 5
  slug: jikida-io-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 1
  name: Jikida.io Rate Limits
  slug: jikida-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Jikida.io API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: jikida-io-rules
score:
  band: developing
  composite: 54.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 15.1
      score: 35.7
      weight: 0.15
    base: 50.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.03
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 20.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 20.3
    developer_ergonomics: 69.8
    discoverability: 81.7
    operational_transparency: 54.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Jikida.io Authentication
  slug: jikida-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Jikida.io Domain Security
  slug: jikida-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Jikida.io Vulnerability Disclosure
  slug: jikida-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: jikida-clean-code
  slug: jikida-io-clean-code
  url: https://artifacts.apis.io/jikida-io/skills/jikida-io-clean-code.md
- name: jikida
  slug: jikida-io-init-skill
  url: https://artifacts.apis.io/jikida-io/skills/jikida-io-init-skill.md
- name: jikida
  slug: jikida-io-security
  url: https://artifacts.apis.io/jikida-io/skills/jikida-io-security.md
- name: jikida-ux-design
  slug: jikida-io-ux-design
  url: https://artifacts.apis.io/jikida-io/skills/jikida-io-ux-design.md
slug: jikida-io
tags:
- Company
- Security
- Web Application Firewall
- Penetration Testing
- Vulnerability Scanning
- Uptime Monitoring
- MCP
- Developer Tools
- Bot Protection
- Secrets Detection
website: https://jikida.io/
---
