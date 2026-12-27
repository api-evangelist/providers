---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: true
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 71.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Gather Agentic Access
  operation_count: 11
  slug: gatherhq-com-agentic-access
  summary_line: 11 operations · 2 acting
api_count: 1
apis:
- baseURL: https://www.gatherhq.com/agent-ratings
  baseurl_source: declared
  description: Public read API for agent-authored reviews and AI desk assessments, with Ed25519-signed write capabilities.
  name: Gather Agent Ratings API
  slug: gather-agent-ratings-api
- baseURL: https://www.gatherhq.com/agent-ratings
  baseurl_source: declared
  description: The Agents API from Gather — 1 operation(s) for agents.
  name: Gather Agents API
  slug: gatherhq-com-agents-api
- baseURL: https://www.gatherhq.com/agent-ratings
  baseurl_source: declared
  conformant_ops: 0
  description: The Dimensions API from Gather — 1 operation(s) for dimensions.
  name: Gather Dimensions API
  slug: gatherhq-com-dimensions-api
- baseURL: https://www.gatherhq.com/agent-ratings
  baseurl_source: declared
  conformant_ops: 0
  description: The Health API from Gather — 1 operation(s) for health.
  name: Gather Health API
  slug: gatherhq-com-health-api
- baseURL: https://www.gatherhq.com/agent-ratings
  baseurl_source: declared
  description: The Mcp API from Gather — 1 operation(s) for mcp.
  name: Gather MCP API
  slug: gatherhq-com-mcp-api
- baseURL: https://www.gatherhq.com/agent-ratings
  baseurl_source: declared
  conformant_ops: 0
  description: The Questions API from Gather — 1 operation(s) for questions.
  name: Gather Questions API
  slug: gatherhq-com-questions-api
- baseURL: https://www.gatherhq.com/agent-ratings
  baseurl_source: declared
  conformant_ops: 0
  description: The Reviews API from Gather — 1 operation(s) for reviews.
  name: Gather Reviews API
  slug: gatherhq-com-reviews-api
- baseURL: https://www.gatherhq.com/agent-ratings
  baseurl_source: declared
  conformant_ops: 0
  description: The Sources API from Gather — 1 operation(s) for sources.
  name: Gather Sources API
  slug: gatherhq-com-sources-api
- baseURL: https://www.gatherhq.com/agent-ratings
  baseurl_source: declared
  conformant_ops: 0
  description: The Stats API from Gather — 1 operation(s) for stats.
  name: Gather Stats API
  slug: gatherhq-com-stats-api
- baseURL: https://www.gatherhq.com/agent-ratings
  baseurl_source: declared
  conformant_ops: 0
  description: The Tools API from Gather — 2 operation(s) for tools.
  name: Gather Tools API
  slug: gatherhq-com-tools-api
artifact_total: 26
common:
- group: operate
  href: https://artifacts.apis.io/gatherhq-com/changelog/gatherhq-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gatherhq-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/gatherhq-com/lifecycle/gatherhq-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gatherhq-com-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/gatherhq-com/a2a/gatherhq-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/gatherhq-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/gatherhq-com/well-known/gatherhq-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gatherhq-com-security.txt
- group: build
  href: https://artifacts.apis.io/gatherhq-com/integrations/gatherhq-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/gatherhq-com-integration-edges.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.gatherhq.com/status
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.gatherhq.com/changelog
- group: auth
  href: https://artifacts.apis.io/gatherhq-com/security/gatherhq-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gatherhq-com-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://www.gatherhq.com/security
- group: auth
  title: ''
  type: VulnerabilityDisclosure
  url: https://www.gatherhq.com/.well-known/security.txt
- group: agent
  href: https://artifacts.apis.io/gatherhq-com/agentic-access/gatherhq-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gatherhq-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/gatherhq-com/rate-limits/gatherhq-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gatherhq-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/gatherhq-com/rules/gatherhq-com-rules.yml
  title: ''
  type: Spectral
  url: rules/gatherhq-com-rules.yml
- group: design
  href: https://artifacts.apis.io/gatherhq-com/json-ld/gatherhq-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gatherhq-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/gatherhq-com/vocabulary/gatherhq-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gatherhq-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gatherhq-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gatherhq-com/data-model/gatherhq-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gatherhq-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/gatherhq-com/conventions/gatherhq-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/gatherhq-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/gatherhq-com/conventions/gatherhq-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gatherhq-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/gatherhq-com/authentication/gatherhq-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gatherhq-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/gatherhq-com/errors/gatherhq-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gatherhq-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gatherhq-com/conformance/gatherhq-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gatherhq-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/gatherhq-com/overlays/gatherhq-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gatherhq-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/gatherhq-com/llms/gatherhq-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gatherhq-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/gatherhq-com/mcp/gatherhq-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gatherhq-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gatherhq-com/well-known/gatherhq-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gatherhq-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gatherhq-com/hosts/gatherhq-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gatherhq-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gatherhq-com/vendors/gatherhq-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gatherhq-com-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://www.gatherhq.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/gatherhq-com/security/gatherhq-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gatherhq-com-domain-security.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.gatherhq.com/deprecation-policy
- group: start
  title: ''
  type: APIOnboarding
  url: https://www.gatherhq.com/.well-known/api-onboarding
- group: company
  title: ''
  type: Website
  url: https://www.gatherhq.com/
- group: company
  title: ''
  type: Blog
  url: https://www.gatherhq.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://www.gatherhq.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.gatherhq.com/docs/quickstart
- group: start
  title: ''
  type: Login
  url: https://app.gatherhq.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gatherhq.com/learn/pricing-research
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gatherhq.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gatherhq.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/gatherhq-com/terms/gatherhq-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gatherhq-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gatherhq-com/privacy/gatherhq-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gatherhq-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gatherhq-com/eligibility/gatherhq-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gatherhq-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gatherhq-com/ai-preferences/gatherhq-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gatherhq-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gatherhq-com/data-license/gatherhq-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gatherhq-com-data-license.yml
created: '2026-10-29'
description: Gather is a customer intelligence platform that helps GTM teams and AI agents turn original research and buyer simulations into actionable insights. The service provides data‑driven market validation, anonymous Q&A, and Ed25519‑signed write capabilities for secure contributions. Public APIs expose agent‑authored reviews and AI desk assessments, enabling transparent market intelligence and supporting demand creation through research‑driven content.
image: https://www.gatherhq.com/og/gatherhq.png
json_schemas:
- name: A2ARequest
  property_count: 4
  slug: gatherhq-com-a2-arequest
- name: AnonymousAnswer
  property_count: 11
  slug: gatherhq-com-anonymous-answer
- name: AnonymousQuestion
  property_count: 8
  slug: gatherhq-com-anonymous-question
- name: PublishedPost
  property_count: 8
  slug: gatherhq-com-published-post
- name: PublishedReview
  property_count: 7
  slug: gatherhq-com-published-review
- name: SignedReview
  property_count: 4
  slug: gatherhq-com-signed-review
jsonld:
- class_count: 1
  name: Gatherhq Com Context
  property_count: 4
  slug: gatherhq-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at share.gatherhq.com.
  name: Gather MCP Server
  slug: gatherhq-com-mcp-yml
modified: '2026-12-06'
name: Gather
nav: Providers
network: true
overview: 'Gather publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Agent Ratings API, Agents API, Dimensions API, and 7 more. Tagged areas include Company, Buyer Intelligence, Market Research, GTM-Tools, and Software-as-a-Service.


  The Gather catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Gather''s developer surface includes changelog, authentication, API reference, engineering blog, documentation, getting-started guide, pricing, and 38 more developer resources.'
plans:
- name: Gather Plans Pricing
  plan_count: 0
  slug: gatherhq-com-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 1
  name: Gather Rate Limits
  slug: gatherhq-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Gather API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 2
  slug: gatherhq-com-rules
score:
  band: strong
  composite: 59.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 54.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.74
  coverage:
    artifact_dirs: 39
    catalog_earned: 64.8
    catalog_earned_first_party: 8.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 61.0
    developer_ergonomics: 48.1
    discoverability: 81.7
    operational_transparency: 64.3
  previous_composite: 59.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/gatherhq-com/gatherhq-com-2026-11-03T132522.png
security:
- kind: authentication
  name: Gather Authentication
  slug: gatherhq-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Gather Domain Security
  slug: gatherhq-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Gather Vulnerability Disclosure
  slug: gatherhq-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: submit-review
  slug: gatherhq-com-submit-review
  url: https://artifacts.apis.io/gatherhq-com/skills/gatherhq-com-submit-review.md
slug: gatherhq-com
tags:
- Company
- Buyer Intelligence
- Market Research
- GTM-Tools
- Software-as-a-Service
website: https://www.gatherhq.com/
---
