---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Antimetal Agentic Access
  operation_count: 9
  slug: antimetal-agentic-access
  summary_line: 9 operations · 3 acting
api_count: 1
apis:
- description: Remote Model Context Protocol server exposing Antimetal's investigation, root-cause analysis and remediation capabilities to MCP-compatible clients such as Claude Code, Cursor, VS Code, Windsurf and C
  name: Antimetal MCP Server
  slug: antimetal-mcp-server
- description: Public protobuf/Connect definitions for the Antimetal system agent — the component that connects customer infrastructure to the Antimetal platform. Covers agent config and instance, hardware and Linux
  name: Antimetal Agent APIs (Protobuf)
  slug: antimetal-agent-apis
- baseURL: https://bff.antimetal.com/api/v2
  baseurl_source: declared
  description: The Artifacts API from Antimetal — 1 operation(s) for artifacts.
  name: Antimetal Artifacts API
  phrasing_intents:
  - id: batchGetArtifacts
    intent: Get evidential artifacts by ID
    question: How do I fetch several evidential artifacts at once?
  phrasing_ops: 1
  slug: antimetal-artifacts-api
- baseURL: https://bff.antimetal.com/api/v2
  baseurl_source: declared
  description: The Issues API from Antimetal — 4 operation(s) for issues.
  name: Antimetal Issues API
  phrasing_intents:
  - id: createIssue
    intent: Create an issue and start an investigation
    question: How do I report a new issue and kick off an automated investigation?
  - id: listIssues
    intent: List issues for an organization
    question: Which issues does my organization have open?
  - id: getIssueByNumber
    intent: Look up an issue by number
    question: What's the status of the issue with a given number?
  - id: getIssue
    intent: Get an issue's details by UUID
    question: What are the full details of a specific issue?
  - id: updateIssueStatus
    intent: Change an issue's status
    question: How do I close or reopen an issue?
  - id: deleteIssue
    intent: Delete an issue and its data
    question: How do I permanently delete an issue?
  - id: getIssueResults
    intent: Get an issue's investigation results
    question: What did the investigation find for a given issue?
  phrasing_ops: 7
  slug: antimetal-issues-api
- baseURL: https://bff.antimetal.com/api/v2
  baseurl_source: declared
  description: The Query API from Antimetal — 1 operation(s) for query.
  name: Antimetal Query API
  phrasing_intents:
  - id: query
    intent: Ask Antimetal's AI agent a question
    question: How do I ask Antimetal's AI agent a question and get a natural language answer?
  phrasing_ops: 1
  slug: antimetal-query-api
artifact_total: 20
collections:
- collection_type: open
  name: Antimetal External Artifacts API
  slug: open-antimetal-artifacts-api
- collection_type: open
  name: Antimetal External Issues API
  slug: open-antimetal-issues-api
- collection_type: open
  name: Antimetal External Query API
  slug: open-antimetal-query-api
common:
- group: other
  href: https://artifacts.apis.io/antimetal/capabilities/antimetal-capability-edges.yml
  title: Antimetal Business Capability Map
  type: CapabilityMap
  url: capabilities/antimetal-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/antimetal/overlays/antimetal-external-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/antimetal-external-api-overlay.yaml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/antimetal/apis/issues
- group: agent
  href: https://artifacts.apis.io/antimetal/agentic-access/antimetal-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/antimetal-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/antimetal/security/antimetal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/antimetal-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/antimetal/authentication/antimetal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/antimetal-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.antimetal.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.antimetal.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.antimetal.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.antimetal.com/api-reference/issues/fetch-issues-for-an-organization
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.antimetal.com/quick-start
- group: start
  title: ''
  type: SignUp
  url: https://overlook.antimetal.com/
- group: operate
  title: ''
  type: Support
  url: mailto:support@antimetal.com
- group: company
  title: ''
  type: Blog
  url: https://antimetal.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/antimetal
- group: commercial
  title: ''
  type: TermsOfService
  url: https://antimetal.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://antimetal.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.antimetal.com/
- group: auth
  title: ''
  type: Compliance
  url: https://docs.antimetal.com/admin/security
- group: auth
  title: ''
  type: Security
  url: https://docs.antimetal.com/admin/security
- group: agent
  href: https://artifacts.apis.io/antimetal/llms/antimetal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/antimetal-llms.txt
- group: agent
  href: https://artifacts.apis.io/antimetal/well-known/antimetal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/antimetal-well-known.yml
- group: other
  href: https://artifacts.apis.io/antimetal/well-known/antimetal-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/antimetal-api-catalog.json
- group: other
  href: https://artifacts.apis.io/antimetal/a2a/antimetal-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/antimetal-a2a.yml
- group: agent
  href: https://artifacts.apis.io/antimetal/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/antimetal/packages/antimetal-packages.yml
  title: ''
  type: Packages
  url: packages/antimetal-packages.yml
- group: build
  href: https://artifacts.apis.io/antimetal/packages/antimetal-packages.yml
  title: ''
  type: SDKs
  url: packages/antimetal-packages.yml
- group: design
  href: https://artifacts.apis.io/antimetal/conformance/antimetal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/antimetal-conformance.yml
- group: design
  href: https://artifacts.apis.io/antimetal/errors/antimetal-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/antimetal-problem-types.yml
- group: design
  href: https://artifacts.apis.io/antimetal/lifecycle/antimetal-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/antimetal-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/antimetal/conventions/antimetal-conventions.yml
  title: ''
  type: Conventions
  url: conventions/antimetal-conventions.yml
- group: operate
  href: https://artifacts.apis.io/antimetal/changelog/antimetal-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/antimetal-changelog.yml
- group: design
  href: https://artifacts.apis.io/antimetal/data-model/antimetal-data-model.yml
  title: ''
  type: DataModel
  url: data-model/antimetal-data-model.yml
- group: auth
  href: https://artifacts.apis.io/antimetal/security/antimetal-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/antimetal-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/antimetal/security/antimetal-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/antimetal-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/antimetal/scopes/antimetal-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/antimetal-scopes.yml
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/antimetal
- group: commercial
  href: https://artifacts.apis.io/antimetal/terms/antimetal-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/antimetal-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/antimetal/privacy/antimetal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/antimetal-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/antimetal/compliance/antimetal-compliance.yml
  title: ''
  type: Attestations
  url: compliance/antimetal-compliance.yml
- group: other
  href: https://artifacts.apis.io/antimetal/eligibility/antimetal-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/antimetal-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/antimetal/ai-preferences/antimetal-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/antimetal-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/antimetal/data-license/antimetal-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/antimetal-data-license.yml
created: '2026-08-06'
description: Antimetal is a New York based software company building an autonomous production-management platform for engineering teams — "everything that happens after you deploy". It maintains a continuously updated world model of a customer's production stack and runs specialized AI agents that patrol for risk and drift, triage noisy signals into structured issues, investigate incidents down to a root cause, and generate production-ready fixes tied back to the underlying evidence. It connects to more than ninety cloud, observability, CI/CD, incident and code tools — AWS, Google Cloud, Azure, Kubernetes, Datadog, Grafana, Prometheus, Sentry, Splunk, New Relic, Honeycomb, PagerDuty, incident.io, GitHub, Vercel and Slack among them. Antimetal publishes a public REST API (the Antimetal External API, at bff.antimetal.com/api/v2) covering issues, investigation results, evidential artifacts and a natural-language query endpoint, a remote MCP server at mcp.antimetal.com with OAuth 2.1 and API-key
  auth, an official TypeScript SDK, published Agent Skills for Claude Code and Cursor, open protobuf definitions for its infrastructure agent, and a Terraform provider and Helm charts.
image: https://avatars.githubusercontent.com/antimetal
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.antimetal.com over HTTP; 5 tools listed.
  name: Antimetal MCP Server
  slug: antimetal
modified: '2026-08-06'
name: Antimetal
nav: Providers
network: true
overview: 'Antimetal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Artifacts API, Issues API, Query API, and 2 more. Tagged areas include Company, Observability, Incident Management, Site Reliability Engineering, and Artificial Intelligence.


  The Antimetal catalog on APIs.io includes 1 Spectral governance ruleset.


  Antimetal''s developer surface includes authentication, documentation, API reference, getting-started guide, signup flow, support, engineering blog, and 36 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Antimetal API Rules
  rule_count: 59
  severity_counts:
    error: 53
    hint: 0
    info: 3
    warn: 3
  slug: antimetal-rules
scopes:
- name: Antimetal Scopes
  scope_count: 4
  slug: antimetal-scopes
  summary_line: 4 scopes · authorizationCode/deviceCode/refreshToken
score:
  band: strong
  composite: 59.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.62
  coverage:
    artifact_dirs: 39
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 31.8
    contract_quality: 62.2
    developer_ergonomics: 69.8
    discoverability: 75.0
    operational_transparency: 40.5
  previous_composite: 59.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/antimetal/antimetal-2026-08-07T161424.png
security:
- kind: authentication
  name: Antimetal Authentication
  slug: antimetal-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Antimetal Domain Security
  slug: antimetal-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Antimetal Vulnerability Disclosure
  slug: antimetal-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Antimetal Trust Center
  slug: antimetal-trust-center
  summary_line: SOC 2 Type II, HIPAA
skill_count: 4
skills:
- name: fix
  slug: antimetal-fix
  url: https://artifacts.apis.io/antimetal/skills/antimetal-fix.md
- name: investigate
  slug: antimetal-investigate
  url: https://artifacts.apis.io/antimetal/skills/antimetal-investigate.md
- name: antimetal-mcp-setup
  slug: antimetal-mcp-setup
  url: https://artifacts.apis.io/antimetal/skills/antimetal-mcp-setup.md
- name: Antimetal
  slug: antimetal-published-skill
  url: https://artifacts.apis.io/antimetal/skills/antimetal-published-skill.md
slug: antimetal
tags:
- Company
- Observability
- Incident Management
- Site Reliability Engineering
- Artificial Intelligence
- Agents
- DevOps
- Cloud Infrastructure
- Kubernetes
- Root Cause Analysis
- MCP
- A2A
website: https://www.antimetal.com/
---
