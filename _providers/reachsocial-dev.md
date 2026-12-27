---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Free trial · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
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
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: ReachSocial Agentic Access
  operation_count: 27
  slug: reachsocial-dev-agentic-access
  summary_line: 27 operations · 20 acting
api_count: 1
apis:
- baseURL: https://reachsocial.dev
  baseurl_source: declared
  description: 'Public social data API: discover services, execute profile/post/feed/highlight/video lookups across six platforms with an account key or keyless x402, run batches and asynchronous jobs, recover result'
  name: ReachSocial API
  slug: reachsocial-dev-api
- description: Remote Streamable HTTP MCP server for ReachSocial public social data, protected by OAuth (scope reachsocial:requests) per its RFC 9728 resource metadata.
  name: ReachSocial MCP Server
  slug: reachsocial-dev-mcp
artifact_total: 26
common:
- group: other
  href: https://artifacts.apis.io/reachsocial-dev/capabilities/reachsocial-dev-capability-edges.yml
  title: ReachSocial Business Capability Map
  type: CapabilityMap
  url: capabilities/reachsocial-dev-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/reachsocial-dev/rate-limits/reachsocial-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/reachsocial-dev-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/reachsocial-dev/well-known/reachsocial-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/reachsocial-dev-security.txt
- group: auth
  title: ''
  type: Security
  url: https://reachsocial.dev/security
- group: auth
  href: https://artifacts.apis.io/reachsocial-dev/security/reachsocial-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/reachsocial-dev-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/reachsocial-dev/agentic-access/reachsocial-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/reachsocial-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/reachsocial-dev/plans/reachsocial-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reachsocial-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/reachsocial-dev/rules/reachsocial-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/reachsocial-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/reachsocial-dev/json-ld/reachsocial-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/reachsocial-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/reachsocial-dev/vocabulary/reachsocial-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/reachsocial-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/reachsocial-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/reachsocial-dev/data-model/reachsocial-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reachsocial-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/reachsocial-dev/conventions/reachsocial-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/reachsocial-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/reachsocial-dev/conventions/reachsocial-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/reachsocial-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/reachsocial-dev/authentication/reachsocial-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reachsocial-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/reachsocial-dev/lifecycle/reachsocial-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/reachsocial-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/reachsocial-dev/errors/reachsocial-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/reachsocial-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/reachsocial-dev/conformance/reachsocial-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reachsocial-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/reachsocial-dev/llms/reachsocial-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reachsocial-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/reachsocial-dev/mcp/reachsocial-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/reachsocial-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/reachsocial-dev/well-known/reachsocial-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reachsocial-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/reachsocial-dev/hosts/reachsocial-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reachsocial-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/reachsocial-dev/vendors/reachsocial-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reachsocial-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reachsocial.dev/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reachsocial.dev/legal/privacy
- group: auth
  href: https://artifacts.apis.io/reachsocial-dev/security/reachsocial-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reachsocial-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reachsocial.dev
- group: docs
  title: ''
  type: Documentation
  url: https://reachsocial.dev/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://reachsocial.dev/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://reachsocial.dev/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://reachsocial.dev/status
- group: commercial
  href: https://artifacts.apis.io/reachsocial-dev/terms/reachsocial-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/reachsocial-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/reachsocial-dev/privacy/reachsocial-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/reachsocial-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/reachsocial-dev/eligibility/reachsocial-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/reachsocial-dev-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/reachsocial-dev/data-license/reachsocial-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/reachsocial-dev-data-license.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://reachsocial.dev/app
- group: start
  title: ''
  type: SignUp
  url: https://reachsocial.dev/app
- group: start
  title: ''
  type: GettingStarted
  url: https://reachsocial.dev/docs/api#quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://reachsocial.dev/changelog
- group: build
  title: ''
  type: Postman
  url: https://reachsocial.dev/docs/examples/reachsocial.postman_collection.json
- group: other
  title: ''
  type: APIsJSON
  url: https://reachsocial.dev/.well-known/apis.json
created: '2026-11-06'
description: ReachSocial is a provider-neutral public social data API returning normalized profiles, posts, feeds, highlights and media from Instagram, X, TikTok, YouTube, Facebook and Reddit. Developers sign up publicly with an email code (no card or wallet) and get 100 free successful calls once; prepaid credit packs (Starter, Growth, Scale) are bought by card or native USDC on Base, and keyless x402 pay-per-call costs 0.01 USDC per successful call. Access is via scoped API keys, OAuth, or a remote Streamable HTTP MCP server.
json_schemas:
- name: BatchQuoteResult
  property_count: 10
  slug: reachsocial-dev-batch-quote-result
- name: BatchStatusResult
  property_count: 9
  slug: reachsocial-dev-batch-status-result
- name: Consent
  property_count: 7
  slug: reachsocial-dev-consent
- name: CustomerAccountResult
  property_count: 13
  slug: reachsocial-dev-customer-account-result
- name: CustomerBalanceResult
  property_count: 12
  slug: reachsocial-dev-customer-balance-result
- name: EmbeddedCheckoutResult
  property_count: 8
  slug: reachsocial-dev-embedded-checkout-result
- name: ExecuteRequest
  property_count: 1
  slug: reachsocial-dev-execute-request
- name: Instagram Profile Posts request
  property_count: 1
  slug: reachsocial-dev-instagram-feed-input
- name: Instagram Highlight request
  property_count: 1
  slug: reachsocial-dev-instagram-highlight-input
- name: JobStatus
  property_count: 7
  slug: reachsocial-dev-job-status
- name: TikTok Profile Videos request
  property_count: 1
  slug: reachsocial-dev-tiktok-feed-input
- name: X Public Posts request
  property_count: 1
  slug: reachsocial-dev-xfeed-input
- name: YouTube Channel Videos request
  property_count: 1
  slug: reachsocial-dev-youtube-feed-input
jsonld:
- class_count: 32
  name: Reachsocial Dev Context
  property_count: 54
  slug: reachsocial-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at reachsocial.dev over streamable HTTP requiring OAuth.
  name: ReachSocial MCP Server
  slug: reachsocial-dev-mcp-yml
modified: '2026-12-05'
name: ReachSocial
nav: Providers
network: true
overview: 'ReachSocial publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Social, Data, Public, Payments, and MCP.


  The ReachSocial catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ReachSocial''s developer surface includes authentication, documentation, API reference, pricing, signup flow, getting-started guide, changelog, and 34 more developer resources.'
plans:
- name: ReachSocial Plans Pricing
  plan_count: 5
  slug: reachsocial-dev-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 9
  name: ReachSocial Rate Limits
  slug: reachsocial-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: ReachSocial API Rules
  rule_count: 66
  severity_counts:
    error: 51
    hint: 0
    info: 7
    warn: 8
  slug: reachsocial-dev-rules
score:
  band: exemplar
  composite: 67.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 19.5
      score: 28.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.25
  coverage:
    artifact_dirs: 34
    catalog_earned: 84.8
    catalog_earned_first_party: 24.0
    catalog_gap: 30.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 82.2
    developer_ergonomics: 55.2
    discoverability: 88.3
    operational_transparency: 66.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 67.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ReachSocial Authentication
  slug: reachsocial-dev-authentication
  summary_line: apiKey/http · 7 schemes
- kind: domain-security
  name: ReachSocial Domain Security
  slug: reachsocial-dev-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: ReachSocial Vulnerability Disclosure
  slug: reachsocial-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: list-services
  slug: reachsocial-dev-list-services
  url: https://artifacts.apis.io/reachsocial-dev/skills/reachsocial-dev-list-services.md
- name: resolve
  slug: reachsocial-dev-resolve
  url: https://artifacts.apis.io/reachsocial-dev/skills/reachsocial-dev-resolve.md
slug: reachsocial-dev
tags:
- Social
- Data
- Public
- Payments
- MCP
- Agents
- x402
website: https://reachsocial.dev
---
