---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
  score: 39.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Antaeus Agentic Access
  operation_count: 1
  slug: antaeus-io-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server exposing one documented tool, check_intent, which evaluates a user's stated intent and a proposed action against an approved policy and returns the portable Decision.
  name: Antaeus MCP Server
  slug: antaeus-mcp-server
- baseURL: https://api.antaeus.io
  baseurl_source: declared
  description: Synchronous semantic policy decisions.
  name: Antaeus Decisions API
  slug: antaeus-io-decisions-api
artifact_total: 14
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.antaeus.io</code
- group: agent
  href: https://artifacts.apis.io/antaeus-io/agentic-access/antaeus-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/antaeus-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/antaeus-io/rate-limits/antaeus-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/antaeus-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/antaeus-io/plans/antaeus-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/antaeus-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/antaeus-io/rules/antaeus-io-rules.yml
  title: ''
  type: Spectral
  url: rules/antaeus-io-rules.yml
- group: design
  href: https://artifacts.apis.io/antaeus-io/json-ld/antaeus-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/antaeus-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/antaeus-io/vocabulary/antaeus-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/antaeus-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/antaeus-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/antaeus-io/data-model/antaeus-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/antaeus-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/antaeus-io/cli/antaeus-io-cli.yml
  title: ''
  type: CLI
  url: cli/antaeus-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/antaeus-io/changelog/antaeus-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/antaeus-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/antaeus-io/conventions/antaeus-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/antaeus-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/antaeus-io/conventions/antaeus-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/antaeus-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/antaeus-io/lifecycle/antaeus-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/antaeus-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/antaeus-io/errors/antaeus-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/antaeus-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/antaeus-io/conformance/antaeus-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/antaeus-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/antaeus-io/overlays/antaeus-io-decisions-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/antaeus-io-decisions-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/antaeus-io/llms/antaeus-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/antaeus-io-llms.txt
- group: build
  href: https://artifacts.apis.io/antaeus-io/mcp/antaeus-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/antaeus-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/antaeus-io/mcp/antaeus-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/antaeus-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/antaeus-io/hosts/antaeus-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/antaeus-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/antaeus-io/integrations/antaeus-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/antaeus-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/antaeus-io/vendors/antaeus-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/antaeus-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/antaeus-io/packages/antaeus-io-packages.yml
  title: ''
  type: SDKs
  url: packages/antaeus-io-packages.yml
- group: build
  href: https://artifacts.apis.io/antaeus-io/packages/antaeus-io-packages.yml
  title: ''
  type: Packages
  url: packages/antaeus-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://antaeus.io/security
- group: auth
  href: https://artifacts.apis.io/antaeus-io/authentication/antaeus-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/antaeus-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/antaeus-io/security/antaeus-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/antaeus-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/antaeus-io/security/antaeus-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/antaeus-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://antaeus.io/
- group: docs
  title: ''
  type: Documentation
  url: https://antaeus.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://antaeus.io/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/antaeusio/antaeus/blob/main/docs/quickstart.md
- group: company
  title: ''
  type: Blog
  url: https://antaeus.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/antaeusio
- group: commercial
  title: ''
  type: Pricing
  url: https://antaeus.io/docs/pricing
- group: start
  title: ''
  type: Login
  url: https://app.antaeus.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://antaeus.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://antaeus.io/privacy
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/antaeusio/antaeus
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/antaeusio/antaeus/blob/main/CHANGELOG.md
- group: commercial
  title: ''
  type: License
  url: https://github.com/antaeusio/antaeus/blob/main/LICENSE
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://antaeus.io/privacy
created: '2026-12-24'
description: 'Antaeus is an early, Apache-2.0 open-source project for semantic policy enforcement: it turns human-written business policies into versioned, testable, inspectable decisions (allow, review, deny or failure) that applications consume. The Go core and CLI run locally without an account, and a hosted beta at api.antaeus.io offers API keys, managed policies, a public policy registry, a remote MCP server with a check_intent tool for agents, and one-time prepaid credit, with shared capacity and no production SLA.'
image: https://antaeus.io/apple-touch-icon.png
json_schemas:
- name: Antaeus DecisionRequest v0alpha2
  property_count: 4
  slug: antaeus-io-decision-request
- name: Antaeus Decision v0alpha2
  property_count: 9
  slug: antaeus-io-decision
jsonld:
- class_count: 4
  name: Antaeus Io Context
  property_count: 18
  slug: antaeus-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.antaeus.io requiring an API key; 1 tool listed.
  name: Antaeus MCP server
  slug: antaeus-mcp-server
modified: '2026-12-24'
name: Antaeus
nav: Providers
network: true
overview: 'Antaeus publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Decisions API, and 1 more. Tagged areas include Company, Policy Enforcement, Content Moderation, Open Source, and AI Agents.


  The Antaeus catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Antaeus'' developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 36 more developer resources.'
plans:
- name: Antaeus Plans Pricing
  plan_count: 3
  slug: antaeus-io-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 6
  name: Antaeus Rate Limits
  slug: antaeus-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Antaeus API Rules
  rule_count: 56
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 1
  slug: antaeus-io-rules
score:
  band: developing
  composite: 54.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.76
      facet: regulatory
      mean: 15.1
      score: 33.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.28
  coverage:
    artifact_dirs: 28
    catalog_earned: 83.8
    catalog_earned_first_party: 24.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 27.4
    developer_ergonomics: 69.2
    discoverability: 75.0
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: first-party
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
    score: 33.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Antaeus Authentication
  slug: antaeus-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Antaeus Domain Security
  slug: antaeus-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Antaeus Vulnerability Disclosure
  slug: antaeus-io-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 1
skills:
- name: evaluate-policy-decision
  slug: antaeus-io-evaluate-policy-decision
  url: https://artifacts.apis.io/antaeus-io/skills/antaeus-io-evaluate-policy-decision.md
slug: antaeus-io
tags:
- Company
- Policy Enforcement
- Content Moderation
- Open Source
- AI Agents
- MCP
- Trust and Safety
- Governance
website: https://antaeus.io/
---
