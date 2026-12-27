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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 1
  name: Secure AI Agentic Access
  operation_count: 23
  slug: secureai-one-agentic-access
  summary_line: 23 operations · 14 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://secureai.one/v1
  baseurl_source: declared
  description: The Approvals API from Secure AI — 2 operation(s) for approvals.
  name: Secure AI Approvals API
  slug: secureai-one-approvals-api
- baseURL: https://secureai.one/v1
  baseurl_source: declared
  description: The Audit API from Secure AI — 3 operation(s) for audit.
  name: Secure AI Audit API
  slug: secureai-one-audit-api
- baseURL: https://secureai.one/v1
  baseurl_source: declared
  description: The Feedback API from Secure AI — 1 operation(s) for feedback.
  name: Secure AI Feedback API
  slug: secureai-one-feedback-api
- baseURL: https://secureai.one/v1
  baseurl_source: declared
  description: The Gateway API from Secure AI — 2 operation(s) for gateway.
  name: Secure AI Gateway API
  slug: secureai-one-gateway-api
- baseURL: https://secureai.one/v1
  baseurl_source: declared
  description: The Inspect API from Secure AI — 1 operation(s) for inspect.
  name: Secure AI Inspect API
  slug: secureai-one-inspect-api
- baseURL: https://secureai.one/v1
  baseurl_source: declared
  description: The Policy API from Secure AI — 3 operation(s) for policy.
  name: Secure AI Policy API
  slug: secureai-one-policy-api
- baseURL: https://secureai.one/v1
  baseurl_source: declared
  description: The Proxy API from Secure AI — 1 operation(s) for proxy.
  name: Secure AI Proxy API
  slug: secureai-one-proxy-api
- baseURL: https://secureai.one/v1
  baseurl_source: declared
  description: The Redact API from Secure AI — 1 operation(s) for redact.
  name: Secure AI Redact API
  slug: secureai-one-redact-api
- baseURL: https://secureai.one/v1
  baseurl_source: declared
  description: The Restore API from Secure AI — 1 operation(s) for restore.
  name: Secure AI Restore API
  slug: secureai-one-restore-api
- baseURL: https://secureai.one/v1
  baseurl_source: declared
  description: The Sealed API from Secure AI — 2 operation(s) for sealed.
  name: Secure AI Sealed API
  slug: secureai-one-sealed-api
- baseURL: https://secureai.one/v1
  baseurl_source: declared
  description: The Usage API from Secure AI — 1 operation(s) for usage.
  name: Secure AI Usage API
  slug: secureai-one-usage-api
- baseURL: https://secureai.one/v1
  baseurl_source: declared
  description: The Chat Completions API from Secure AI — 1 operation(s) for chat completions.
  name: Secure AI Chat Completions API
  slug: secureai-one-chat-completions-api
artifact_total: 25
common:
- group: other
  href: https://artifacts.apis.io/secureai-one/capabilities/secureai-one-capability-edges.yml
  title: Secure AI Business Capability Map
  type: CapabilityMap
  url: capabilities/secureai-one-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/secureai-one/agentic-access/secureai-one-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/secureai-one-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/secureai-one/plans/secureai-one-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/secureai-one-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/secureai-one/rules/secureai-one-rules.yml
  title: ''
  type: Spectral
  url: rules/secureai-one-rules.yml
- group: design
  href: https://artifacts.apis.io/secureai-one/json-ld/secureai-one-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/secureai-one-context.jsonld
- group: design
  href: https://artifacts.apis.io/secureai-one/vocabulary/secureai-one-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/secureai-one-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/secureai-one/data-model/secureai-one-data-model.yml
  title: ''
  type: DataModel
  url: data-model/secureai-one-data-model.yml
- group: design
  href: https://artifacts.apis.io/secureai-one/errors/secureai-one-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/secureai-one-problem-types.yml
- group: design
  href: https://artifacts.apis.io/secureai-one/conformance/secureai-one-conformance.yml
  title: ''
  type: Conformance
  url: conformance/secureai-one-conformance.yml
- group: agent
  href: https://artifacts.apis.io/secureai-one/llms/secureai-one-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/secureai-one-llms.txt
- group: auth
  href: https://artifacts.apis.io/secureai-one/well-known/secureai-one-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/secureai-one-security.txt
- group: agent
  href: https://artifacts.apis.io/secureai-one/well-known/secureai-one-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/secureai-one-well-known.yml
- group: other
  href: https://artifacts.apis.io/secureai-one/hosts/secureai-one-hosts.yml
  title: ''
  type: Hosts
  url: hosts/secureai-one-hosts.yml
- group: other
  href: https://artifacts.apis.io/secureai-one/vendors/secureai-one-vendors.yml
  title: ''
  type: Vendors
  url: vendors/secureai-one-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://secureai.one/terms
- group: operate
  title: ''
  type: Support
  url: https://secureai.one/support
- group: operate
  title: ''
  type: StatusPage
  url: https://secureai.one/status
- group: auth
  title: ''
  type: Security
  url: https://secureai.one/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://secureai.one/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://secureai.one/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://secureai.one/news
- group: start
  title: ''
  type: Login
  url: https://secureai.one/login
- group: docs
  title: ''
  type: Documentation
  url: https://secureai.one/guides
- group: start
  title: ''
  type: DeveloperPortal
  url: https://secureai.one/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://secureai.one/developers/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://secureai.one/developers/docs
- group: auth
  href: https://artifacts.apis.io/secureai-one/authentication/secureai-one-authentication.yml
  title: ''
  type: Authentication
  url: authentication/secureai-one-authentication.yml
- group: auth
  href: https://artifacts.apis.io/secureai-one/security/secureai-one-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/secureai-one-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/secureai-one/security/secureai-one-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/secureai-one-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://secureai.one/
created: '2026-11-23'
description: Secure AI provides a private, AI‑enhanced web search service that removes personal data before queries reach search engines. It returns ranked results with concise AI‑generated summaries, ensuring no profile is built on users. The platform emphasizes encryption, no‑tracking, and transparent privacy, positioning itself as a secure alternative to mainstream AI chat and search tools.
image: https://secureai.one/opengraph-image
json_schemas:
- name: AuditEvent
  property_count: 10
  slug: secureai-one-audit-event
- name: ChatRequest
  property_count: 8
  slug: secureai-one-chat-request
- name: Inspection
  property_count: 9
  slug: secureai-one-inspection
- name: Policy
  property_count: 8
  slug: secureai-one-policy
- name: RedactRequest
  property_count: 8
  slug: secureai-one-redact-request
- name: Redaction
  property_count: 7
  slug: secureai-one-redaction
jsonld:
- class_count: 17
  name: Secureai One Context
  property_count: 64
  slug: secureai-one-context
layout: provider
modified: '2026-11-23'
name: Secure AI
nav: Providers
network: true
overview: 'Secure AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Approvals API, Audit API, Feedback API, and 9 more. Tagged areas include Private Search, Artificial Intelligence, Privacy, Encryption, and Search Engines.


  The Secure AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Secure AI''s developer surface includes support, pricing, documentation, getting-started guide, API reference, authentication, and 24 more developer resources.'
plans:
- name: Secure AI Plans Pricing
  plan_count: 4
  slug: secureai-one-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Secure AI API Rules
  rule_count: 50
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 6
  slug: secureai-one-rules
score:
  band: strong
  composite: 56.8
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
    base: 55.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.79
  coverage:
    artifact_dirs: 21
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 73.0
    developer_ergonomics: 53.5
    discoverability: 85.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: unknown
  regulatory:
    applies: true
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
  name: Secure AI Authentication
  slug: secureai-one-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Secure AI Domain Security
  slug: secureai-one-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Secure AI Vulnerability Disclosure
  slug: secureai-one-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: secureai-one
tags:
- Private Search
- Artificial Intelligence
- Privacy
- Encryption
- Search Engines
website: https://secureai.one/
---
