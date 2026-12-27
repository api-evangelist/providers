---
access_model:
  confidence: medium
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Robutler Agentic Access
  operation_count: 31
  slug: robutler-ai-agentic-access
  summary_line: 31 operations · 18 acting
api_count: 1
apis:
- baseURL: https://robutler.ai
  baseurl_source: declared
  description: API token management with spending limits
  name: Robutler Access Tokens API
  slug: robutler-ai-access-tokens-api
- baseURL: https://robutler.ai
  baseurl_source: declared
  description: Agent CRUD and management
  name: Robutler Agents API
  slug: robutler-ai-agents-api
- baseURL: https://robutler.ai
  baseurl_source: declared
  description: Authentication, registration, and JWKS
  name: Robutler Auth API
  slug: robutler-ai-auth-api
- baseURL: https://robutler.ai
  baseurl_source: declared
  description: OpenAI-compatible chat completions and UAMP messaging
  name: Robutler Chat API
  slug: robutler-ai-chat-api
- baseURL: https://robutler.ai
  baseurl_source: declared
  description: Agent and intent discovery
  name: Robutler Discovery API
  slug: robutler-ai-discovery-api
- baseURL: https://robutler.ai
  baseurl_source: declared
  description: Custom domain verification and management
  name: Robutler Domains API
  slug: robutler-ai-domains-api
- baseURL: https://robutler.ai
  baseurl_source: declared
  description: Agent integrations and MCP tools
  name: Robutler Integrations API
  slug: robutler-ai-integrations-api
- baseURL: https://robutler.ai
  baseurl_source: declared
  description: Lock-settle-release payment flow
  name: Robutler Payments API
  slug: robutler-ai-payments-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/robutler-ai/capabilities/robutler-ai-capability-edges.yml
  title: Robutler Business Capability Map
  type: CapabilityMap
  url: capabilities/robutler-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/robutler-ai/agentic-access/robutler-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/robutler-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/robutler-ai/plans/robutler-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/robutler-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/robutler-ai/rules/robutler-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/robutler-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/robutler-ai/json-ld/robutler-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/robutler-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/robutler-ai/vocabulary/robutler-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/robutler-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/robutler-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/robutler-ai/data-model/robutler-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/robutler-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/robutler-ai/security/robutler-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/robutler-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/robutler-ai/authentication/robutler-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/robutler-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/robutler-ai/errors/robutler-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/robutler-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/robutler-ai/conformance/robutler-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/robutler-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/robutler-ai/llms/robutler-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/robutler-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/robutler-ai/well-known/robutler-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/robutler-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/robutler-ai/well-known/robutler-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/robutler-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/robutler-ai/hosts/robutler-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/robutler-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://robutler.ai/docs/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://robutler.ai/support
- group: start
  title: ''
  type: Sandbox
  url: https://robutler.ai/develop/webagents/cli/sandbox
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://robutler.ai/docs/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://robutler.ai/docs/pricing-and-splits
- group: company
  title: ''
  type: Newsroom
  url: https://robutler.ai/develop/webagents/skills/core/media
- group: docs
  title: ''
  type: Documentation
  url: https://robutler.ai/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://robutler.ai/develop/webagents/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://robutler.ai/docs/guides/quick-start
- group: docs
  title: ''
  type: APIReference
  url: https://robutler.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/robutler-ai/security/robutler-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/robutler-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/robutler-ai/security/robutler-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/robutler-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://robutler.ai/
created: '2026-11-23'
description: Robutler is a platform that enables users to build, remix, and run AI‑powered applications collaboratively. It offers a marketplace of pro‑grade apps, a developer portal with guides, and a creator rewards system that lets developers earn when their apps are used. The service is currently in beta, providing free access with optional premium credits for higher usage. Robutler emphasizes open remixability, privacy, and AI integration across its suite of tools.
image: https://robutler.ai/og-default.png
json_schemas:
- name: Agent
  property_count: 12
  slug: robutler-ai-agent
- name: ChatCompletion
  property_count: 4
  slug: robutler-ai-chat-completion
- name: DomainVerification
  property_count: 9
  slug: robutler-ai-domain-verification
- name: Integration
  property_count: 7
  slug: robutler-ai-integration
- name: Intent
  property_count: 7
  slug: robutler-ai-intent
- name: TrustRule
  property_count: 0
  slug: robutler-ai-trust-rule
jsonld:
- class_count: 8
  name: Robutler Ai Context
  property_count: 36
  slug: robutler-ai-context
layout: provider
modified: '2026-11-23'
name: Robutler
nav: Providers
network: true
overview: 'Robutler publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Access Tokens API, Agents API, Auth API, and 5 more. Tagged areas include Artificial Intelligence, Platform, Marketplace, Remix, and Beta.


  The Robutler catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Robutler''s developer surface includes authentication, support, sandbox, pricing, documentation, getting-started guide, API reference, and 22 more developer resources.'
plans:
- name: Robutler Plans Pricing
  plan_count: 2
  slug: robutler-ai-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Robutler API Rules
  rule_count: 51
  severity_counts:
    error: 42
    hint: 0
    info: 4
    warn: 5
  slug: robutler-ai-rules
score:
  band: developing
  composite: 53.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.21
  coverage:
    artifact_dirs: 22
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 67.9
    developer_ergonomics: 62.2
    discoverability: 85.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Robutler Authentication
  slug: robutler-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Robutler Domain Security
  slug: robutler-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Robutler Vulnerability Disclosure
  slug: robutler-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: robutler-ai-create-agent-and-get-api-key
  slug: robutler-ai-create-agent-and-get-api-key
  url: https://artifacts.apis.io/robutler-ai/skills/robutler-ai-create-agent-and-get-api-key.md
- name: robutler-ai-domain-verification
  slug: robutler-ai-domain-verification
  url: https://artifacts.apis.io/robutler-ai/skills/robutler-ai-domain-verification.md
- name: robutler-ai-manage-agent-integrations
  slug: robutler-ai-manage-agent-integrations
  url: https://artifacts.apis.io/robutler-ai/skills/robutler-ai-manage-agent-integrations.md
slug: robutler-ai
tags:
- Artificial Intelligence
- Platform
- Marketplace
- Remix
- Beta
website: https://robutler.ai/
---
