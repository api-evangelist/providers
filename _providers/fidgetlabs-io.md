---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Fidget Labs Agentic Access
  operation_count: 7
  slug: fidgetlabs-io-agentic-access
  summary_line: 7 operations · 3 acting
api_count: 1
apis:
- description: Remote streamable-HTTP MCP server with no authentication exposing read-only tools to ask about Fidget Labs, read its pages as markdown, classify EU AI Act risk and list offers.
  name: Fidget Labs MCP Server
  slug: fidget-labs-mcp-server
- baseURL: https://fidgetlabs.io
  baseurl_source: declared
  description: Ask a question about Fidget Labs in plain language (NLWeb v0.55).
  name: Fidget Labs Ask API
  slug: fidgetlabs-io-ask-api
- baseURL: https://fidgetlabs.io
  baseurl_source: declared
  description: Classify an AI use against the risk tiers of Regulation (EU) 2024/1689.
  name: Fidget Labs EU AI Act API
  slug: fidgetlabs-io-eu-ai-act-api
- baseURL: https://fidgetlabs.io
  baseurl_source: declared
  description: 'Long-running work: 202 Accepted, then poll.'
  name: Fidget Labs Jobs API
  slug: fidgetlabs-io-jobs-api
- baseURL: https://fidgetlabs.io
  baseurl_source: declared
  description: 'Fidget Labs engagements: what each one answers, includes and delivers. All scoped, no published prices.'
  name: Fidget Labs Offers API
  slug: fidgetlabs-io-offers-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/fidgetlabs-io/agentic-access/fidgetlabs-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fidgetlabs-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/fidgetlabs-io/rate-limits/fidgetlabs-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fidgetlabs-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fidgetlabs-io/plans/fidgetlabs-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fidgetlabs-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fidgetlabs-io/rules/fidgetlabs-io-rules.yml
  title: ''
  type: Spectral
  url: rules/fidgetlabs-io-rules.yml
- group: design
  href: https://artifacts.apis.io/fidgetlabs-io/json-ld/fidgetlabs-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fidgetlabs-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/fidgetlabs-io/vocabulary/fidgetlabs-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fidgetlabs-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fidgetlabs-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fidgetlabs-io/data-model/fidgetlabs-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fidgetlabs-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/fidgetlabs-io/cli/fidgetlabs-io-cli.yml
  title: ''
  type: CLI
  url: cli/fidgetlabs-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/fidgetlabs-io/changelog/fidgetlabs-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fidgetlabs-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/fidgetlabs-io/conventions/fidgetlabs-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fidgetlabs-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/fidgetlabs-io/conventions/fidgetlabs-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fidgetlabs-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/fidgetlabs-io/sandbox/fidgetlabs-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fidgetlabs-io-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://fidgetlabs.io/responsible-ai#disclosure
- group: auth
  href: https://artifacts.apis.io/fidgetlabs-io/security/fidgetlabs-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fidgetlabs-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fidgetlabs-io/authentication/fidgetlabs-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fidgetlabs-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/fidgetlabs-io/lifecycle/fidgetlabs-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fidgetlabs-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fidgetlabs-io/errors/fidgetlabs-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/fidgetlabs-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/fidgetlabs-io/errors/fidgetlabs-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fidgetlabs-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fidgetlabs-io/conformance/fidgetlabs-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fidgetlabs-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fidgetlabs-io/llms/fidgetlabs-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fidgetlabs-io-llms.txt
- group: build
  href: https://artifacts.apis.io/fidgetlabs-io/mcp/fidgetlabs-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/fidgetlabs-io-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/fidgetlabs-io/well-known/fidgetlabs-io-aireport-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fidgetlabs-io-aireport-security.txt
- group: agent
  href: https://artifacts.apis.io/fidgetlabs-io/well-known/fidgetlabs-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fidgetlabs-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/fidgetlabs-io/hosts/fidgetlabs-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fidgetlabs-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/fidgetlabs-io/vendors/fidgetlabs-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fidgetlabs-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/fidgetlabs-io/packages/fidgetlabs-io-packages.yml
  title: ''
  type: SDKs
  url: packages/fidgetlabs-io-packages.yml
- group: build
  href: https://artifacts.apis.io/fidgetlabs-io/packages/fidgetlabs-io-packages.yml
  title: ''
  type: Packages
  url: packages/fidgetlabs-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/fidgetlabs-io/security/fidgetlabs-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fidgetlabs-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fidgetlabs.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fidgetlabs.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://fidgetlabs.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://fidgetlabs.io/openapi.json
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Fidget-Labs
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Fidget-Labs/fidgetlabs-cli
- group: commercial
  title: ''
  type: Pricing
  url: https://fidgetlabs.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fidgetlabs.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fidgetlabs.io/terms
- group: company
  title: ''
  type: Blog
  url: https://fidgetlabs.io/focal-point
- group: company
  title: ''
  type: BlogRSS
  url: https://fidgetlabs.io/feed.xml
- group: operate
  title: ''
  type: Support
  url: https://fidgetlabs.io/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fidget-labs/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://fidgetlabs.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://fidgetlabs.io/privacy
- group: agent
  href: https://artifacts.apis.io/fidgetlabs-io/mcp/fidgetlabs-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fidgetlabs-io-mcp.yml
created: '2026-12-25'
description: Fidget Labs B.V. is a Dutch boutique systems integrator for AI and digital transformation, covering AI audit and governance, AI automation, technical AEO, sovereign AI and data, quantum readiness, customer experience and content and commerce platforms for mid-market and enterprise teams in Europe and the United States. It runs a free, unauthenticated public API and remote MCP server for asking what it does, listing its engagements and classifying an AI use against the EU AI Act, plus an official CLI and SDK.
image: https://fidgetlabs.io/icon.png
json_schemas:
- name: Answers
  property_count: 11
  slug: fidgetlabs-io-answers
- name: AskRequest
  property_count: 3
  slug: fidgetlabs-io-ask-request
- name: AskResponse
  property_count: 3
  slug: fidgetlabs-io-ask-response
- name: Classification
  property_count: 11
  slug: fidgetlabs-io-classification
- name: JobEnvelope
  property_count: 2
  slug: fidgetlabs-io-job-envelope
- name: Questionnaire
  property_count: 4
  slug: fidgetlabs-io-questionnaire
jsonld:
- class_count: 10
  name: Fidgetlabs Io Context
  property_count: 49
  slug: fidgetlabs-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at fidgetlabs.io; 4 tools listed.
  name: Fidget Labs MCP server
  slug: fidget-labs
modified: '2026-12-25'
name: Fidget Labs
nav: Providers
network: true
overview: 'Fidget Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Ask API, EU AI Act API, Jobs API, and 2 more. Tagged areas include Company, Consulting, Systems Integrator, Artificial Intelligence, and EU AI Act.


  The Fidget Labs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fidget Labs'' developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, pricing, and 38 more developer resources.'
plans:
- name: Fidget Labs Plans Pricing
  plan_count: 1
  slug: fidgetlabs-io-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 1
  name: Fidget Labs Rate Limits
  slug: fidgetlabs-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Fidget Labs API Rules
  rule_count: 63
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 3
  slug: fidgetlabs-io-rules
score:
  band: strong
  composite: 62.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.14
  coverage:
    artifact_dirs: 28
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 75.2
    developer_ergonomics: 74.4
    discoverability: 85.0
    operational_transparency: 47.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Fidget Labs Authentication
  slug: fidgetlabs-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Fidget Labs Domain Security
  slug: fidgetlabs-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Fidget Labs Vulnerability Disclosure
  slug: fidgetlabs-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 4
skills:
- name: agents
  slug: AGENTS
  url: https://artifacts.apis.io/fidgetlabs-io/skills/AGENTS.md
- name: eu-ai-act-risk-check
  slug: fidgetlabs-io-eu-ai-act-risk-check
  url: https://artifacts.apis.io/fidgetlabs-io/skills/fidgetlabs-io-eu-ai-act-risk-check.md
- name: fidget-labs
  slug: fidgetlabs-io-fidget-labs
  url: https://artifacts.apis.io/fidgetlabs-io/skills/fidgetlabs-io-fidget-labs.md
- name: find-an-engagement
  slug: fidgetlabs-io-find-an-engagement
  url: https://artifacts.apis.io/fidgetlabs-io/skills/fidgetlabs-io-find-an-engagement.md
slug: fidgetlabs-io
tags:
- Company
- Consulting
- Systems Integrator
- Artificial Intelligence
- EU AI Act
- MCP
- Compliance
- Digital Transformation
website: https://fidgetlabs.io/
---
