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
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: full
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.8
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 41
  human_in_the_loop: 1
  name: Socket Agentic Access
  operation_count: 101
  slug: socket-agentic-access
  summary_line: 101 operations · 41 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.socket.dev/v0
  baseurl_source: declared
  description: The alerts API from Socket — 6 operation(s) for alerts.
  name: Socket Alerts API
  slug: socket-alerts-api
- baseURL: https://api.socket.dev/v0
  baseurl_source: declared
  description: The api-tokens API from Socket — 6 operation(s) for api-tokens.
  name: Socket API Tokens API
  slug: socket-api-tokens-api
- baseURL: https://api.socket.dev/v0
  baseurl_source: declared
  description: The audit-log API from Socket — 1 operation(s) for audit-log.
  name: Socket Audit Log API
  slug: socket-audit-log-api
- baseURL: https://api.socket.dev/v0
  baseurl_source: declared
  description: The dependencies API from Socket — 2 operation(s) for dependencies.
  name: Socket Dependencies API
  slug: socket-dependencies-api
- baseURL: https://api.socket.dev/v0
  baseurl_source: declared
  conformant_ops: 0
  description: The deprecated API from Socket — 17 operation(s) for deprecated.
  name: Socket Deprecated API
  slug: socket-deprecated-api
- baseURL: https://api.socket.dev/v0
  baseurl_source: declared
  description: The diff-scans API from Socket — 7 operation(s) for diff-scans.
  name: Socket Diff Scans API
  slug: socket-diff-scans-api
- baseURL: https://api.socket.dev/v0
  baseurl_source: declared
  description: The fixes API from Socket — 1 operation(s) for fixes.
  name: Socket Fixes API
  slug: socket-fixes-api
- baseURL: https://api.socket.dev/v0
  baseurl_source: declared
  description: The full-scans API from Socket — 13 operation(s) for full-scans.
  name: Socket Full Scans API
  slug: socket-full-scans-api
- baseURL: https://api.socket.dev/v0
  baseurl_source: declared
  description: The license-policy API from Socket — 4 operation(s) for license-policy.
  name: Socket License Policy API
  slug: socket-license-policy-api
- baseURL: https://api.socket.dev/v0
  baseurl_source: declared
  conformant_ops: 0
  description: The metadata API from Socket — 5 operation(s) for metadata.
  name: Socket Metadata API
  slug: socket-metadata-api
- baseURL: https://api.socket.dev/v0
  baseurl_source: declared
  description: The org-settings API from Socket — 2 operation(s) for org-settings.
  name: Socket Org Settings API
  slug: socket-org-settings-api
- baseURL: https://api.socket.dev/v0
  baseurl_source: declared
  description: The org-snapshots API from Socket — 1 operation(s) for org-snapshots.
  name: Socket Org Snapshots API
  slug: socket-org-snapshots-api
- baseURL: https://api.socket.dev/v0
  baseurl_source: declared
  description: The packages API from Socket — 2 operation(s) for packages.
  name: Socket Packages API
  slug: socket-packages-api
- baseURL: https://api.socket.dev/v0
  baseurl_source: declared
  description: The repo-labels API from Socket — 5 operation(s) for repo-labels.
  name: Socket Repo Labels API
  slug: socket-repo-labels-api
- baseURL: https://api.socket.dev/v0
  baseurl_source: declared
  description: The repos API from Socket — 2 operation(s) for repos.
  name: Socket Repos API
  slug: socket-repos-api
- baseURL: https://api.socket.dev/v0
  baseurl_source: declared
  description: The security-policy API from Socket — 1 operation(s) for security-policy.
  name: Socket Security Policy API
  slug: socket-security-policy-api
- baseURL: https://api.socket.dev/v0
  baseurl_source: declared
  description: The telemetry API from Socket — 1 operation(s) for telemetry.
  name: Socket Telemetry API
  slug: socket-telemetry-api
- baseURL: https://api.socket.dev/v0
  baseurl_source: declared
  description: The threat-feed API from Socket — 1 operation(s) for threat-feed.
  name: Socket Threat Feed API
  slug: socket-threat-feed-api
- baseURL: https://api.socket.dev/v0
  baseurl_source: declared
  description: The triage API from Socket — 2 operation(s) for triage.
  name: Socket Triage API
  slug: socket-triage-api
- baseURL: https://api.socket.dev/v0
  baseurl_source: declared
  description: The webhooks API from Socket — 2 operation(s) for webhooks.
  name: Socket Webhooks API
  slug: socket-webhooks-api
artifact_total: 56
asyncapis:
- description: ''
  name: Socket Webhooks
  slug: socket-webhooks
collections:
- collection_type: open
  name: API Endpoints alerts API
  slug: open-socket-alerts-api
- collection_type: open
  name: API Endpoints alerts api-tokens API
  slug: open-socket-api-tokens-api
- collection_type: open
  name: API Endpoints alerts audit-log API
  slug: open-socket-audit-log-api
- collection_type: open
  name: API Endpoints alerts dependencies API
  slug: open-socket-dependencies-api
- collection_type: open
  name: API Endpoints alerts deprecated API
  slug: open-socket-deprecated-api
- collection_type: open
  name: API Endpoints alerts diff-scans API
  slug: open-socket-diff-scans-api
- collection_type: open
  name: API Endpoints alerts fixes API
  slug: open-socket-fixes-api
- collection_type: open
  name: API Endpoints alerts full-scans API
  slug: open-socket-full-scans-api
- collection_type: open
  name: API Endpoints alerts license-policy API
  slug: open-socket-license-policy-api
- collection_type: open
  name: API Endpoints alerts metadata API
  slug: open-socket-metadata-api
- collection_type: open
  name: API Endpoints alerts org-settings API
  slug: open-socket-org-settings-api
- collection_type: open
  name: API Endpoints alerts org-snapshots API
  slug: open-socket-org-snapshots-api
- collection_type: open
  name: API Endpoints alerts packages API
  slug: open-socket-packages-api
- collection_type: open
  name: API Endpoints alerts repo-labels API
  slug: open-socket-repo-labels-api
- collection_type: open
  name: API Endpoints alerts repos API
  slug: open-socket-repos-api
- collection_type: open
  name: API Endpoints alerts security-policy API
  slug: open-socket-security-policy-api
- collection_type: open
  name: API Endpoints alerts telemetry API
  slug: open-socket-telemetry-api
- collection_type: open
  name: API Endpoints alerts threat-feed API
  slug: open-socket-threat-feed-api
- collection_type: open
  name: API Endpoints alerts triage API
  slug: open-socket-triage-api
- collection_type: open
  name: API Endpoints alerts webhooks API
  slug: open-socket-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/socket/plans/socket-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/socket-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/socket/capabilities/socket-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/socket-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/socket/overlays/socket-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/socket-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/socket/security/socket-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/socket-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/socket/security/socket-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/socket-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/socket/agentic-access/socket-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/socket-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://socket.dev
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.socket.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.socket.dev/docs/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.socket.dev/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.socket.dev/reference/authentication
- group: operate
  title: ''
  type: Support
  url: https://docs.socket.dev/docs/contact-support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SocketDev
- group: agent
  href: https://artifacts.apis.io/socket/llms/socket-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/socket-llms.txt
- group: auth
  href: https://artifacts.apis.io/socket/authentication/socket-authentication.yml
  title: ''
  type: Authentication
  url: authentication/socket-authentication.yml
- group: auth
  href: https://artifacts.apis.io/socket/scopes/socket-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/socket-scopes.yml
- group: design
  href: https://artifacts.apis.io/socket/conventions/socket-conventions.yml
  title: ''
  type: Conventions
  url: conventions/socket-conventions.yml
- group: operate
  href: https://artifacts.apis.io/socket/rate-limits/socket-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/socket-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/socket/errors/socket-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/socket-problem-types.yml
- group: design
  href: https://artifacts.apis.io/socket/data-model/socket-data-model.yml
  title: ''
  type: DataModel
  url: data-model/socket-data-model.yml
- group: design
  href: https://artifacts.apis.io/socket/conformance/socket-conformance.yml
  title: ''
  type: Conformance
  url: conformance/socket-conformance.yml
- group: design
  href: https://artifacts.apis.io/socket/lifecycle/socket-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/socket-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.socket.dev/reference/api-lifecycle-and-deprecation-process
- group: operate
  title: ''
  type: StatusPage
  url: https://status.socket.dev
- group: operate
  href: https://artifacts.apis.io/socket/changelog/socket-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/socket-changelog.yml
- group: build
  href: https://artifacts.apis.io/socket/cli/socket-cli.yml
  title: ''
  type: CLI
  url: cli/socket-cli.yml
- group: build
  href: https://artifacts.apis.io/socket/packages/socket-packages.yml
  title: ''
  type: Packages
  url: packages/socket-packages.yml
- group: build
  href: https://artifacts.apis.io/socket/packages/socket-packages.yml
  title: ''
  type: SDKs
  url: packages/socket-packages.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://mcp.socket.dev/
- group: design
  href: https://artifacts.apis.io/socket/asyncapi/socket-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/socket-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/socket/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/socket/well-known/socket-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/socket-security.txt
- group: agent
  href: https://artifacts.apis.io/socket/well-known/socket-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/socket-well-known.yml
- group: auth
  title: ''
  type: Security
  url: https://socket.dev/security/disclosure
- group: company
  title: ''
  type: Blog
  url: https://socket.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://socket.dev/pricing
- group: start
  title: ''
  type: Login
  url: https://socket.dev/login
- group: operate
  href: https://artifacts.apis.io/socket/deprecation/socket-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/socket-deprecation-policy.yml
created: '2026-07-17'
description: Socket is a developer-first software supply chain security platform that protects applications from supply chain attacks by deeply inspecting open source dependencies across npm, PyPI, Maven, Go, NuGet, RubyGems, Cargo and more. Socket detects malware, hidden code, typosquats, install scripts, protestware, and risky capabilities in packages, scores their quality and risk, and enforces security and license policies across repositories through a REST API, CLI, GitHub App, MCP server, and static reachability analysis. Founded by Feross Aboukhadijeh and backed by a16z, Socket is used by engineering teams at organizations including Vercel, Replit, and Brave.
finops:
- has_sources: true
  method: derived
  name: Socket Finops
  primary_unit: dev seat
  service_category: ''
  slug: socket-finops
  template: false
image: https://socket.dev/favicon.ico
layout: provider
mcp_servers:
- description: Socket's official MCP server exposes the depscore tool so AI assistants can query dependency scores from the Socket API; hosted at https://mcp.socket.dev/ or run locally.
  name: Socket MCP Server
  slug: socket-mcp-server
modified: '2026-07-21'
name: Socket
nav: Providers
network: true
overview: 'Socket publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Alerts API, API Tokens API, Audit Log API, and 17 more. Tagged areas include Company, Security, Software Supply Chain Security, Dependency Scanning, and Software Composition Analysis.


  The Socket catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Socket''s developer surface includes documentation, getting-started guide, API reference, support, authentication, changelog, CLI, and 31 more developer resources.'
plans:
- name: Socket Plans Pricing
  plan_count: 4
  slug: socket-plans-pricing
- name: Socket Price Estimates
  plan_count: 0
  slug: socket-price-estimates
random_paper: 25
rate_limits:
- limit_count: 0
  name: Socket Rate Limits
  slug: socket-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Socket API Rules
  rule_count: 57
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 14
  slug: socket-rules
scopes:
- name: Socket Scopes
  scope_count: 34
  slug: socket-scopes
  summary_line: 34 scopes
score:
  band: strong
  composite: 56.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.59
      facet: regulatory
      mean: 15.1
      score: 32.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.24
  coverage:
    artifact_dirs: 37
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 55.6
    developer_ergonomics: 73.2
    discoverability: 75.0
    operational_transparency: 61.9
  previous_composite: 56.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/socket/socket-2026-08-17T081947.png
security:
- kind: authentication
  name: Socket Authentication
  slug: socket-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Socket Domain Security
  slug: socket-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Socket Vulnerability Disclosure
  slug: socket-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: Check a package's risk score before adding it
  slug: socket-check-package-risk-score
- name: Diff-scan a pull request
  slug: socket-diff-scan-a-pull-request
- name: Export an SBOM and fetch fixes
  slug: socket-export-sbom-and-fetch-fixes
- name: Scan a project for supply chain risk
  slug: socket-scan-project-for-supply-chain-risk
slug: socket
tags:
- Company
- Security
- Software Supply Chain Security
- Dependency Scanning
- Software Composition Analysis
- Vulnerability Management
- Open Source Security
- DevSecOps
- SBOM
- Package Analysis
website: https://socket.dev
---
