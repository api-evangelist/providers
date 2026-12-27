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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: verified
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 1
  name: ComputeFirst Agentic Access
  operation_count: 26
  slug: computefirst-net-agentic-access
  summary_line: 26 operations · 13 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://computefirst.net
  baseurl_source: declared
  description: Optional email sign-in, passkey profile and keys.
  name: ComputeFirst Account API
  slug: computefirst-net-account-api
- baseURL: https://computefirst.net
  baseurl_source: declared
  description: Find a tool for a task.
  name: ComputeFirst Discovery API
  slug: computefirst-net-discovery-api
- baseURL: https://computefirst.net
  baseurl_source: declared
  description: Run tools in batches.
  name: ComputeFirst Execution API
  slug: computefirst-net-execution-api
- baseURL: https://computefirst.net
  baseurl_source: declared
  description: Tell us what helped or what is missing.
  name: ComputeFirst Feedback API
  slug: computefirst-net-feedback-api
- baseURL: https://computefirst.net
  baseurl_source: declared
  description: Model Context Protocol endpoint.
  name: ComputeFirst MCP API
  slug: computefirst-net-mcp-api
- baseURL: https://computefirst.net
  baseurl_source: declared
  description: Optional new-tool emails, with explicit consent.
  name: ComputeFirst Newsletter API
  slug: computefirst-net-newsletter-api
- baseURL: https://computefirst.net
  baseurl_source: declared
  conformant_ops: 0
  description: Measured token savings.
  name: ComputeFirst Savings API
  slug: computefirst-net-savings-api
- baseURL: https://computefirst.net
  baseurl_source: declared
  conformant_ops: 0
  description: Health and API description.
  name: ComputeFirst Service API
  slug: computefirst-net-service-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/computefirst-net/capabilities/computefirst-net-capability-edges.yml
  title: ComputeFirst Business Capability Map
  type: CapabilityMap
  url: capabilities/computefirst-net-capability-edges.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://computefirst.net/mcp
- group: agent
  href: https://artifacts.apis.io/computefirst-net/agentic-access/computefirst-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/computefirst-net-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/computefirst-net/rate-limits/computefirst-net-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/computefirst-net-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/computefirst-net/plans/computefirst-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/computefirst-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/computefirst-net/rules/computefirst-net-rules.yml
  title: ''
  type: Spectral
  url: rules/computefirst-net-rules.yml
- group: design
  href: https://artifacts.apis.io/computefirst-net/json-ld/computefirst-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/computefirst-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/computefirst-net/vocabulary/computefirst-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/computefirst-net-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/computefirst-net/data-model/computefirst-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/computefirst-net-data-model.yml
- group: build
  href: https://artifacts.apis.io/computefirst-net/cli/computefirst-net-cli.yml
  title: ''
  type: CLI
  url: cli/computefirst-net-cli.yml
- group: design
  href: https://artifacts.apis.io/computefirst-net/conventions/computefirst-net-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/computefirst-net-conventions.yml
- group: design
  href: https://artifacts.apis.io/computefirst-net/conventions/computefirst-net-conventions.yml
  title: ''
  type: Conventions
  url: conventions/computefirst-net-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://computefirst.net/terms#acceptable-use
- group: operate
  href: https://artifacts.apis.io/computefirst-net/lifecycle/computefirst-net-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/computefirst-net-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/computefirst-net/lifecycle/computefirst-net-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/computefirst-net-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/computefirst-net/errors/computefirst-net-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/computefirst-net-error-codes.yml
- group: design
  href: https://artifacts.apis.io/computefirst-net/errors/computefirst-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/computefirst-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/computefirst-net/conformance/computefirst-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/computefirst-net-conformance.yml
- group: other
  href: https://artifacts.apis.io/computefirst-net/overlays/computefirst-net-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/computefirst-net-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/computefirst-net/llms/computefirst-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/computefirst-net-llms.txt
- group: build
  href: https://artifacts.apis.io/computefirst-net/mcp/computefirst-net-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/computefirst-net-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/computefirst-net/well-known/computefirst-net-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/computefirst-net-security.txt
- group: agent
  href: https://artifacts.apis.io/computefirst-net/well-known/computefirst-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/computefirst-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/computefirst-net/hosts/computefirst-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/computefirst-net-hosts.yml
- group: build
  href: https://artifacts.apis.io/computefirst-net/integrations/computefirst-net-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/computefirst-net-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/computefirst-net/vendors/computefirst-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/computefirst-net-vendors.yml
- group: build
  href: https://artifacts.apis.io/computefirst-net/packages/computefirst-net-packages.yml
  title: ''
  type: SDKs
  url: packages/computefirst-net-packages.yml
- group: build
  href: https://artifacts.apis.io/computefirst-net/packages/computefirst-net-packages.yml
  title: ''
  type: Packages
  url: packages/computefirst-net-packages.yml
- group: auth
  href: https://artifacts.apis.io/computefirst-net/authentication/computefirst-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/computefirst-net-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://computefirst.net/
- group: docs
  title: ''
  type: Documentation
  url: https://computefirst.net/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://computefirst.net/docs
- group: build
  title: ''
  type: CLI
  url: https://computefirst.net/clients/cli/
- group: agent
  title: ''
  type: AgentSkill
  url: https://computefirst.net/skill/
- group: build
  title: ''
  type: ToolCatalog
  url: https://computefirst.net/tools
- group: operate
  title: ''
  type: Support
  url: mailto:idan.roth.ai@gmail.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://computefirst.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://computefirst.net/privacy
- group: auth
  href: https://artifacts.apis.io/computefirst-net/security/computefirst-net-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/computefirst-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/computefirst-net/security/computefirst-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/computefirst-net-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/computefirst-net/terms/computefirst-net-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/computefirst-net-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/computefirst-net/privacy/computefirst-net-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/computefirst-net-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/computefirst-net/eligibility/computefirst-net-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/computefirst-net-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/computefirst-net/ai-preferences/computefirst-net-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/computefirst-net-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/computefirst-net/data-license/computefirst-net-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/computefirst-net-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://computefirst.net/.well-known/agent-skills/index.json
created: '2026-11-04'
description: ComputeFirst (computefirst.net) is a free catalogue of 793 deterministic, ready-made tools that AI agents call instead of writing code -- covering CSV, JSON, text, dates and times (UTC, ISO 8601), exact math, hashing and signatures, and identifier/check-digit validation -- returning repeatable results. Tools are reachable through a remote MCP server at https://computefirst.net/mcp, a plain HTTP API (POST /v1/tools/{tool}/versions/{version}/execute) needing no key, a CLI and an agent skill. Anonymous use is limited to 2,000 calls a day per network; an optional email sign-in gives a 90-day key with 5,000 calls a day. Per its terms, ComputeFirst is closed source and run by Idan Roth, a private individual in Israel, not a company.
image: https://computefirst.net/icon-512.png
json_schemas:
- name: TokenUsage
  property_count: 3
  slug: computefirst-net-token-usage
jsonld:
- class_count: 1
  name: Computefirst Net Context
  property_count: 3
  slug: computefirst-net-context
layout: provider
mcp_servers:
- description: ''
  name: ComputeFirst MCP Server
  slug: mcp
modified: '2026-11-04'
name: ComputeFirst
nav: Providers
network: true
overview: 'ComputeFirst publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Discovery API, Execution API, and 5 more. Tagged areas include Company, AI Agents, MCP, Developer Tools, and Data Transformation.


  The ComputeFirst catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ComputeFirst''s developer surface includes CLI, authentication, documentation, getting-started guide, support, and 41 more developer resources.'
plans:
- name: ComputeFirst Plans Pricing
  plan_count: 1
  slug: computefirst-net-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 9
  name: ComputeFirst Rate Limits
  slug: computefirst-net-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: ComputeFirst API Rules
  rule_count: 60
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 5
  slug: computefirst-net-rules
score:
  band: strong
  composite: 57.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.04
      facet: regulatory
      mean: 15.1
      score: 28.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.98
  coverage:
    artifact_dirs: 34
    catalog_earned: 73.2
    catalog_earned_first_party: 20.0
    catalog_gap: 41.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 35.6
    contract_quality: 64.7
    developer_ergonomics: 55.2
    discoverability: 85.0
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ComputeFirst Authentication
  slug: computefirst-net-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ComputeFirst Domain Security
  slug: computefirst-net-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: ComputeFirst Vulnerability Disclosure
  slug: computefirst-net-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: batch-run-tools
  slug: computefirst-net-batch-run-tools
  url: https://artifacts.apis.io/computefirst-net/skills/computefirst-net-batch-run-tools.md
- name: request-a-missing-tool
  slug: computefirst-net-request-a-missing-tool
  url: https://artifacts.apis.io/computefirst-net/skills/computefirst-net-request-a-missing-tool.md
- name: run-a-deterministic-tool
  slug: computefirst-net-run-a-deterministic-tool
  url: https://artifacts.apis.io/computefirst-net/skills/computefirst-net-run-a-deterministic-tool.md
slug: computefirst-net
tags:
- Company
- AI Agents
- MCP
- Developer Tools
- Data Transformation
- CSV
- JSON
- Deterministic Tools
website: https://computefirst.net/
---
