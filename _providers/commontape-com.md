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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: CommonTape Agentic Access
  operation_count: 10
  slug: commontape-com-agentic-access
  summary_line: 10 operations · 6 acting
api_count: 1
apis:
- baseURL: https://commontape.com
  baseurl_source: declared
  description: The Book API from CommonTape — 1 operation(s) for book.
  name: CommonTape Book API
  slug: commontape-com-book-api
- baseURL: https://commontape.com
  baseurl_source: declared
  description: The Cancel API from CommonTape — 1 operation(s) for cancel.
  name: CommonTape Cancel API
  slug: commontape-com-cancel-api
- baseURL: https://commontape.com
  baseurl_source: declared
  description: The Discover API from CommonTape — 1 operation(s) for discover.
  name: CommonTape Discover API
  slug: commontape-com-discover-api
- baseURL: https://commontape.com
  baseurl_source: declared
  description: The Hold API from CommonTape — 1 operation(s) for hold.
  name: CommonTape Hold API
  slug: commontape-com-hold-api
- baseURL: https://commontape.com
  baseurl_source: declared
  description: The Keys API from CommonTape — 1 operation(s) for keys.
  name: CommonTape Keys API
  slug: commontape-com-keys-api
- baseURL: https://commontape.com
  baseurl_source: declared
  description: The Modify API from CommonTape — 1 operation(s) for modify.
  name: CommonTape Modify API
  slug: commontape-com-modify-api
- baseURL: https://commontape.com
  baseurl_source: declared
  description: The Quote API from CommonTape — 1 operation(s) for quote.
  name: CommonTape Quote API
  slug: commontape-com-quote-api
- baseURL: https://commontape.com
  baseurl_source: declared
  description: The Search API from CommonTape — 1 operation(s) for search.
  name: CommonTape Search API
  slug: commontape-com-search-api
- baseURL: https://commontape.com
  baseurl_source: declared
  description: The Status API from CommonTape — 1 operation(s) for status.
  name: CommonTape Status API
  slug: commontape-com-status-api
- baseURL: https://commontape.com
  baseurl_source: declared
  description: The Taxonomy API from CommonTape — 1 operation(s) for taxonomy.
  name: CommonTape Taxonomy API
  slug: commontape-com-taxonomy-api
artifact_total: 22
asyncapis:
- description: ''
  name: Commontape Com Webhooks
  slug: commontape-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/commontape-com/capabilities/commontape-com-capability-edges.yml
  title: CommonTape Business Capability Map
  type: CapabilityMap
  url: capabilities/commontape-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/commontape-com/agentic-access/commontape-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/commontape-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/commontape-com/rate-limits/commontape-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/commontape-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/commontape-com/plans/commontape-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/commontape-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/commontape-com/rules/commontape-com-rules.yml
  title: ''
  type: Spectral
  url: rules/commontape-com-rules.yml
- group: design
  href: https://artifacts.apis.io/commontape-com/json-ld/commontape-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/commontape-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/commontape-com/vocabulary/commontape-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/commontape-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/commontape-com/asyncapi/commontape-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/commontape-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/commontape-com/data-model/commontape-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/commontape-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/commontape-com/conventions/commontape-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/commontape-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/commontape-com/conventions/commontape-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/commontape-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/commontape-com/sandbox/commontape-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/commontape-com-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://commontape.com/security
- group: design
  href: https://artifacts.apis.io/commontape-com/lifecycle/commontape-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/commontape-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/commontape-com/errors/commontape-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/commontape-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/commontape-com/errors/commontape-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/commontape-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/commontape-com/conformance/commontape-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/commontape-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/commontape-com/overlays/commontape-com-agent-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/commontape-com-agent-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/commontape-com/llms/commontape-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/commontape-com-llms.txt
- group: other
  href: https://artifacts.apis.io/commontape-com/a2a/commontape-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/commontape-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/commontape-com/mcp/commontape-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/commontape-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/commontape-com/mcp/commontape-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/commontape-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/commontape-com/well-known/commontape-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/commontape-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/commontape-com/hosts/commontape-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/commontape-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/commontape-com/vendors/commontape-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/commontape-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/commontape-com/authentication/commontape-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/commontape-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/commontape-com/security/commontape-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/commontape-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/commontape-com/security/commontape-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/commontape-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/commontape-com/security/commontape-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/commontape-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://commontape.com/
- group: docs
  title: ''
  type: Documentation
  url: https://commontape.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://commontape.com/get-started
- group: start
  title: ''
  type: Login
  url: https://commontape.com/sign-in
- group: operate
  title: ''
  type: Support
  url: https://commontape.com/contact
- group: company
  title: ''
  type: About
  url: https://commontape.com/about
- group: auth
  title: ''
  type: Security
  url: https://commontape.com/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://commontape.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://commontape.com/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://commontape.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/commontape-com/terms/commontape-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/commontape-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/commontape-com/privacy/commontape-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/commontape-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/commontape-com/eligibility/commontape-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/commontape-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/commontape-com/ai-preferences/commontape-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/commontape-com-ai-preferences.yml
created: '2026-11-04'
description: CommonTape (commontape.com) is a transaction layer for AI agents to discover, quote, hold, book, modify, cancel and check the status of US home-services jobs, starting with house cleaning, on a customer's behalf against the rules each business sets (services, prices, ZIP-code area, hours and capacity). Businesses list free and pay a flat fee only per completed, confirmed job; customers pay the business directly. Agents connect through a REST Agent API (OpenAPI at /api/v1/openapi.json) or a Streamable HTTP MCP server at https://commontape.com/api/mcp, with self-service bearer keys.
image: https://commontape.com/assets/logo/lockup-horizontal.svg
json_schemas:
- name: KeyLimits
  property_count: 3
  slug: commontape-com-key-limits
jsonld:
- class_count: 1
  name: Commontape Com Context
  property_count: 3
  slug: commontape-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at commontape.com requiring an API key; 10 tools listed.
  name: CommonTape MCP server
  slug: com-commontape-booking
modified: '2026-11-04'
name: CommonTape
nav: Providers
network: true
overview: 'CommonTape publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Book API, Cancel API, Discover API, and 7 more. Tagged areas include Company, AI Agents, Booking, Home Services, and House Cleaning.


  The CommonTape catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  CommonTape''s developer surface includes sandbox, authentication, documentation, getting-started guide, support, and 38 more developer resources.'
plans:
- name: CommonTape Plans Pricing
  plan_count: 2
  slug: commontape-com-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 6
  name: CommonTape Rate Limits
  slug: commontape-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: CommonTape API Rules
  rule_count: 43
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 1
  slug: commontape-com-rules
score:
  band: strong
  composite: 57.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.66
  coverage:
    artifact_dirs: 34
    catalog_earned: 73.2
    catalog_earned_first_party: 20.0
    catalog_gap: 41.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 64.9
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CommonTape Authentication
  slug: commontape-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: CommonTape Domain Security
  slug: commontape-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CommonTape Vulnerability Disclosure
  slug: commontape-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: CommonTape Trust Center
  slug: commontape-com-trust-center
  summary_line: trust center published
slug: commontape-com
tags:
- Company
- AI Agents
- Booking
- Home Services
- House Cleaning
- MCP
- Marketplace
- Scheduling
website: https://commontape.com/
---
