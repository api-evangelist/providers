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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: partial
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 46.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 106
  human_in_the_loop: 3
  name: Roar AI Agentic Access
  operation_count: 208
  slug: roar-ai-com-agentic-access
  summary_line: 208 operations · 106 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.roar-ai.com
  baseurl_source: declared
  description: Profile, onboarding and account-wide reporting
  name: Roar AI Account API
  slug: roar-ai-com-account-api
- baseURL: https://api.roar-ai.com
  baseurl_source: declared
  description: An app’s managed database and its restore points
  name: Roar AI App data API
  slug: roar-ai-com-app-data-api
- baseURL: https://api.roar-ai.com
  baseurl_source: declared
  description: Hosted app deploys
  name: Roar AI Apps API
  slug: roar-ai-com-apps-api
- baseURL: https://api.roar-ai.com
  baseurl_source: declared
  description: The Assistant API from Roar AI — 1 operation(s) for assistant.
  name: Roar AI Assistant API
  slug: roar-ai-com-assistant-api
- baseURL: https://api.roar-ai.com
  baseurl_source: declared
  description: OpenAI-compatible inference
  name: Roar AI Gateway API
  slug: roar-ai-com-gateway-api
- baseURL: https://api.roar-ai.com
  baseurl_source: declared
  description: API key management
  name: Roar AI Keys API
  slug: roar-ai-com-keys-api
- baseURL: https://api.roar-ai.com
  baseurl_source: declared
  description: Grouping + budgets
  name: Roar AI Projects API
  slug: roar-ai-com-projects-api
- baseURL: https://api.roar-ai.com
  baseurl_source: declared
  description: Your own tool servers (MCP), which of their tools your agents may use, and who decides. Agents call the tools at `POST /mcp/gateway` with a key a bundle was given to
  name: Roar AI Tool gateway API
  slug: roar-ai-com-tool-gateway-api
- baseURL: https://api.roar-ai.com
  baseurl_source: declared
  description: Usage, cost, and budgets
  name: Roar AI Usage API
  slug: roar-ai-com-usage-api
- baseURL: https://api.roar-ai.com
  baseurl_source: declared
  description: Outbound event notifications
  name: Roar AI Webhooks API
  slug: roar-ai-com-webhooks-api
artifact_total: 24
asyncapis:
- description: ''
  name: Roar Ai Com Webhooks
  slug: roar-ai-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/roar-ai-com/capabilities/roar-ai-com-capability-edges.yml
  title: Roar AI Business Capability Map
  type: CapabilityMap
  url: capabilities/roar-ai-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/roar-ai-com/agentic-access/roar-ai-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/roar-ai-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/roar-ai-com/plans/roar-ai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/roar-ai-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/roar-ai-com/rules/roar-ai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/roar-ai-com-rules.yml
- group: design
  href: https://artifacts.apis.io/roar-ai-com/json-ld/roar-ai-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/roar-ai-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/roar-ai-com/vocabulary/roar-ai-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/roar-ai-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/roar-ai-com/asyncapi/roar-ai-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/roar-ai-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/roar-ai-com/data-model/roar-ai-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/roar-ai-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/roar-ai-com/errors/roar-ai-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/roar-ai-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/roar-ai-com/conformance/roar-ai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/roar-ai-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/roar-ai-com/llms/roar-ai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/roar-ai-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/roar-ai-com/well-known/roar-ai-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/roar-ai-com-security.txt
- group: agent
  href: https://artifacts.apis.io/roar-ai-com/well-known/roar-ai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/roar-ai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/roar-ai-com/hosts/roar-ai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/roar-ai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/roar-ai-com/vendors/roar-ai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/roar-ai-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://roar-ai.com/terms
- group: auth
  title: ''
  type: Security
  url: https://roar-ai.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://roar-ai.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://roar-ai.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://roar-ai.com/docs
- group: company
  title: ''
  type: Blog
  url: https://roar-ai.com/blog/gemini-4-argon
- group: start
  title: ''
  type: GettingStarted
  url: https://roar-ai.com/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://roar-ai.com/docs/api
- group: auth
  href: https://artifacts.apis.io/roar-ai-com/authentication/roar-ai-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/roar-ai-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/roar-ai-com/security/roar-ai-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/roar-ai-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/roar-ai-com/security/roar-ai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roar-ai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://roar-ai.com/
created: '2026-11-23'
description: Roar AI provides a unified AI platform offering access to over 200 models from leading providers such as OpenAI, Anthropic, Google, and more, alongside managed app hosting, databases, and infrastructure. Users get a single API key and consolidated billing, enabling rapid development and deployment of AI-powered applications. The service includes features like streaming chat, batch processing, evaluation tools, and robust security, targeting enterprises and developers seeking scalable AI integration.
image: https://roar-ai.com/opengraph-image?b212ed3352636394
json_schemas:
- name: AppProgress
  property_count: 19
  slug: roar-ai-com-app-progress
- name: ClientAppRequestPage
  property_count: 6
  slug: roar-ai-com-client-app-request-page
- name: McpOverview
  property_count: 8
  slug: roar-ai-com-mcp-overview
- name: McpSignInStatus
  property_count: 12
  slug: roar-ai-com-mcp-sign-in-status
- name: McpUpstream
  property_count: 13
  slug: roar-ai-com-mcp-upstream
- name: ToolUsageReport
  property_count: 5
  slug: roar-ai-com-tool-usage-report
jsonld:
- class_count: 101
  name: Roar Ai Com Context
  property_count: 299
  slug: roar-ai-com-context
layout: provider
modified: '2026-11-23'
name: Roar AI
nav: Providers
network: true
overview: 'Roar AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, App data API, Apps API, and 7 more. Tagged areas include Artificial Intelligence, Platform, Cloud, Hosting, and Models.


  The Roar AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Roar AI''s developer surface includes pricing, documentation, engineering blog, getting-started guide, API reference, authentication, and 21 more developer resources.'
plans:
- name: Roar AI Plans Pricing
  plan_count: 2
  slug: roar-ai-com-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Roar AI API Rules
  rule_count: 52
  severity_counts:
    error: 37
    hint: 0
    info: 3
    warn: 12
  slug: roar-ai-com-rules
score:
  band: developing
  composite: 51.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 15.1
      score: 31.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 48.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.63
  coverage:
    artifact_dirs: 24
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 74.4
    developer_ergonomics: 41.9
    discoverability: 83.9
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Roar AI Authentication
  slug: roar-ai-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Roar AI Domain Security
  slug: roar-ai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Roar AI Vulnerability Disclosure
  slug: roar-ai-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: roar-ai-com
tags:
- Artificial Intelligence
- Platform
- Cloud
- Hosting
- Models
website: https://roar-ai.com/
---
