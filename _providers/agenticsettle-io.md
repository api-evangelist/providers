---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: AgenticSettle Agentic Access
  operation_count: 10
  slug: agenticsettle-io-agentic-access
  summary_line: 10 operations · 6 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: 'Hosted streamable-HTTP MCP server (registry name io.agenticsettle/verify) exposing verification tools to agents: start a verification and poll its verdict, an instant rule-based quick check, a keyless'
  name: AgenticSettle Verify MCP Server
  slug: agenticsettle-verify-mcp
- baseURL: https://app.agenticsettle.io
  baseurl_source: declared
  description: The Bonus API from AgenticSettle, for bonus.
  name: AgenticSettle Bonus API
  slug: agenticsettle-io-bonus-api
- baseURL: https://app.agenticsettle.io
  baseurl_source: declared
  description: The Healthz API from AgenticSettle, for healthz.
  name: AgenticSettle Healthz API
  slug: agenticsettle-io-healthz-api
- baseURL: https://app.agenticsettle.io
  baseurl_source: declared
  description: The History API from AgenticSettle, for history.
  name: AgenticSettle History API
  slug: agenticsettle-io-history-api
- baseURL: https://app.agenticsettle.io
  baseurl_source: declared
  description: The Public API from AgenticSettle, for public.
  name: AgenticSettle Public API
  slug: agenticsettle-io-public-api
- baseURL: https://app.agenticsettle.io
  baseurl_source: declared
  description: The Signup API from AgenticSettle, for signup.
  name: AgenticSettle Signup API
  slug: agenticsettle-io-signup-api
- baseURL: https://app.agenticsettle.io
  baseurl_source: declared
  description: The Verifications API from AgenticSettle, for verifications.
  name: AgenticSettle Verifications API
  slug: agenticsettle-io-verifications-api
- baseURL: https://app.agenticsettle.io
  baseurl_source: declared
  description: The Verify API from AgenticSettle, for verify.
  name: AgenticSettle Verify API
  slug: agenticsettle-io-verify-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/agenticsettle-io/agentic-access/agenticsettle-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agenticsettle-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/agenticsettle-io/rate-limits/agenticsettle-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agenticsettle-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agenticsettle-io/plans/agenticsettle-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agenticsettle-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agenticsettle-io/rules/agenticsettle-io-rules.yml
  title: ''
  type: Spectral
  url: rules/agenticsettle-io-rules.yml
- group: design
  href: https://artifacts.apis.io/agenticsettle-io/json-ld/agenticsettle-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agenticsettle-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/agenticsettle-io/vocabulary/agenticsettle-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agenticsettle-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/agenticsettle-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/agenticsettle-io/data-model/agenticsettle-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agenticsettle-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/agenticsettle-io/conventions/agenticsettle-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agenticsettle-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/agenticsettleio/agenticsettle-mcp/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/agenticsettle-io/security/agenticsettle-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agenticsettle-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/agenticsettle-io/lifecycle/agenticsettle-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agenticsettle-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/agenticsettle-io/errors/agenticsettle-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agenticsettle-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agenticsettle-io/conformance/agenticsettle-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agenticsettle-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/agenticsettle-io/overlays/agenticsettle-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/agenticsettle-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/agenticsettle-io/llms/agenticsettle-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agenticsettle-io-llms.txt
- group: build
  href: https://artifacts.apis.io/agenticsettle-io/mcp/agenticsettle-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/agenticsettle-io-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/agenticsettle-io/hosts/agenticsettle-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/agenticsettle-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/agenticsettle-io/integrations/agenticsettle-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/agenticsettle-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/agenticsettle-io/vendors/agenticsettle-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/agenticsettle-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/agenticsettle-io/packages/agenticsettle-io-packages.yml
  title: ''
  type: SDKs
  url: packages/agenticsettle-io-packages.yml
- group: build
  href: https://artifacts.apis.io/agenticsettle-io/packages/agenticsettle-io-packages.yml
  title: ''
  type: Packages
  url: packages/agenticsettle-io-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.agenticsettle.io/trust
- group: auth
  href: https://artifacts.apis.io/agenticsettle-io/authentication/agenticsettle-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agenticsettle-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.agenticsettle.io/
- group: auth
  href: https://artifacts.apis.io/agenticsettle-io/security/agenticsettle-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agenticsettle-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://app.agenticsettle.io/llms.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://app.agenticsettle.io/try
- group: start
  title: ''
  type: Login
  url: https://app.agenticsettle.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/agenticsettleio
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.agenticsettle.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.agenticsettle.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.agenticsettle.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://www.agenticsettle.io/privacy
created: '2026-12-24'
description: 'AgenticSettle is an early-stage, Korea-based experiment in verification and settlement for AI agents: it checks what an agent delivers against the task it was given, returns a PASS, PARTIAL or FAIL verdict with a 0-100 score and fail codes, and is designed to pay, adjust or refund on that verdict while keeping a public, hash-anchored record. Its live developer surface is AgenticSettle Verify, a free verification REST API and hosted MCP server at app.agenticsettle.io (keyless try plus free self-service API keys); settlement currently runs only on virtual credits and testnets (Base Sepolia, x402), and it is the verification layer of the autoaconomy agent-economy sites.'
json_schemas:
- name: VerifyReq
  property_count: 15
  slug: agenticsettle-io-engine-v2-routes-verify-req
- name: PublicVerifyReq
  property_count: 7
  slug: agenticsettle-io-public-verify-req
- name: ShareReq
  property_count: 1
  slug: agenticsettle-io-share-req
- name: SignupReq
  property_count: 2
  slug: agenticsettle-io-signup-req
- name: VerifyBonusReq
  property_count: 1
  slug: agenticsettle-io-verify-bonus-req
jsonld:
- class_count: 7
  name: Agenticsettle Io Context
  property_count: 26
  slug: agenticsettle-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.agenticsettle.io over streamable HTTP requiring an API key; 10 tools listed.
  name: AgenticSettle Verify MCP
  slug: agenticsettle-verify
modified: '2026-12-24'
name: AgenticSettle
nav: Providers
network: true
overview: 'AgenticSettle publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Bonus API, Healthz API, History API, and 5 more. Tagged areas include Company, AI Agents, Verification, Agentic Payments, and MCP.


  The AgenticSettle catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AgenticSettle''s developer surface includes authentication, documentation, getting-started guide, and 31 more developer resources.'
plans:
- name: AgenticSettle Plans Pricing
  plan_count: 2
  slug: agenticsettle-io-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 7
  name: AgenticSettle Rate Limits
  slug: agenticsettle-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: AgenticSettle API Rules
  rule_count: 50
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 3
  slug: agenticsettle-io-rules
score:
  band: strong
  composite: 55.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.82
      facet: regulatory
      mean: 19.5
      score: 38.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.28
  coverage:
    artifact_dirs: 26
    catalog_earned: 77.2
    catalog_earned_first_party: 20.0
    catalog_gap: 37.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 71.6
    developer_ergonomics: 48.3
    discoverability: 71.7
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 38.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: AgenticSettle Authentication
  slug: agenticsettle-io-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: AgenticSettle Domain Security
  slug: agenticsettle-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: AgenticSettle Vulnerability Disclosure
  slug: agenticsettle-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 2
skills:
- name: verify-ai-output-keyless
  slug: agenticsettle-io-verify-ai-output-keyless
  url: https://artifacts.apis.io/agenticsettle-io/skills/agenticsettle-io-verify-ai-output-keyless.md
- name: verify-ai-output-with-key
  slug: agenticsettle-io-verify-ai-output-with-key
  url: https://artifacts.apis.io/agenticsettle-io/skills/agenticsettle-io-verify-ai-output-with-key.md
slug: agenticsettle-io
tags:
- Company
- AI Agents
- Verification
- Agentic Payments
- MCP
- LLM Evaluation
- Fact Checking
- x402
website: https://www.agenticsettle.io/
---
