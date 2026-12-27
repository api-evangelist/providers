---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 1
  name: Presify Agentic Access
  operation_count: 20
  slug: presify-io-agentic-access
  summary_line: 20 operations · 5 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.presify.io
  baseurl_source: declared
  description: Machine-readable metadata (RFC 8414, RFC 9728, RFC 9116).
  name: Presify Discovery API
  slug: presify-io-discovery-api
- baseURL: https://app.presify.io
  baseurl_source: declared
  description: Agent-facing documents and Markdown representations.
  name: Presify Documents API
  slug: presify-io-documents-api
- baseURL: https://app.presify.io
  baseurl_source: declared
  description: Liveness and readiness probes.
  name: Presify Health API
  slug: presify-io-health-api
- baseURL: https://app.presify.io
  baseurl_source: declared
  description: Model Context Protocol endpoint (stateless Streamable HTTP, JSON responses).
  name: Presify MCP API
  slug: presify-io-mcp-api
- baseURL: https://app.presify.io
  baseurl_source: declared
  description: OAuth 2.0 authorization server for the MCP connector.
  name: Presify OAuth API
  slug: presify-io-oauth-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/presify-io/capabilities/presify-io-capability-edges.yml
  title: Presify Business Capability Map
  type: CapabilityMap
  url: capabilities/presify-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/presify-io/agentic-access/presify-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/presify-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/presify-io/plans/presify-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/presify-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/presify-io/rules/presify-io-rules.yml
  title: ''
  type: Spectral
  url: rules/presify-io-rules.yml
- group: design
  href: https://artifacts.apis.io/presify-io/json-ld/presify-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/presify-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/presify-io/vocabulary/presify-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/presify-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/presify-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/presify-io/data-model/presify-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/presify-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/presify-io/changelog/presify-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/presify-io-changelog.yml
- group: operate
  href: https://artifacts.apis.io/presify-io/lifecycle/presify-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/presify-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/presify-io/lifecycle/presify-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/presify-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/presify-io/errors/presify-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/presify-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/presify-io/conformance/presify-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/presify-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/presify-io/llms/presify-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/presify-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/presify-io/well-known/presify-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/presify-io-security.txt
- group: auth
  href: https://artifacts.apis.io/presify-io/well-known/presify-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/presify-io-app-security.txt
- group: agent
  href: https://artifacts.apis.io/presify-io/well-known/presify-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/presify-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/presify-io/hosts/presify-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/presify-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/presify-io/vendors/presify-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/presify-io-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://presify.io/signin
- group: docs
  title: ''
  type: APIReference
  url: https://presify.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/presify-io/scopes/presify-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/presify-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/presify-io/authentication/presify-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/presify-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/presify-io/security/presify-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/presify-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/presify-io/security/presify-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/presify-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://presify.io/
- group: docs
  title: ''
  type: Documentation
  url: https://presify.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://presify.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://presify.io/blog
- group: operate
  title: ''
  type: FAQ
  url: https://presify.io/faq
- group: company
  title: ''
  type: About
  url: https://presify.io/about
- group: operate
  title: ''
  type: Contact
  url: https://presify.io/contact
- group: operate
  title: ''
  type: StatusPage
  url: https://presify.io/status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://presify.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://presify.io/legal/privacy
- group: auth
  title: ''
  type: Security
  url: https://presify.io/security
created: '2026-11-21'
description: Presify provides a Microsoft Teams presence tracking solution that offers real‑time status monitoring, historical timelines, AI‑driven insights, and customizable alerts for teams of any size. It operates as a read‑only, no‑install service that integrates with Microsoft 365, delivering enterprise‑grade reporting, privacy‑focused data handling, and flexible pricing plans for small businesses to large organizations.
image: https://presify.io/opengraph-image
json_schemas:
- name: AuthorizationServerMetadata
  property_count: 14
  slug: presify-io-authorization-server-metadata
- name: ClientRegistrationRequest
  property_count: 9
  slug: presify-io-client-registration-request
- name: ClientRegistrationResponse
  property_count: 10
  slug: presify-io-client-registration-response
- name: McpServerCard
  property_count: 14
  slug: presify-io-mcp-server-card
- name: ProtectedResourceMetadata
  property_count: 5
  slug: presify-io-protected-resource-metadata
- name: TokenRequest
  property_count: 9
  slug: presify-io-token-request
jsonld:
- class_count: 18
  name: Presify Io Context
  property_count: 69
  slug: presify-io-context
layout: provider
modified: '2026-11-21'
name: Presify
nav: Providers
network: true
overview: 'Presify publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Discovery API, Documents API, Health API, and 2 more. Tagged areas include Company, Team, Presence, Monitoring, and Artificial Intelligence.


  The Presify catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Presify''s developer surface includes changelog, API reference, authentication, documentation, pricing, engineering blog, FAQ, and 29 more developer resources.'
plans:
- name: Presify Plans Pricing
  plan_count: 6
  slug: presify-io-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: Presify API Rules
  rule_count: 72
  severity_counts:
    error: 64
    hint: 0
    info: 2
    warn: 6
  slug: presify-io-rules
scopes:
- name: Presify Scopes
  scope_count: 1
  slug: presify-io-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 58.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.81
      facet: regulatory
      mean: 15.1
      score: 40.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.56
  coverage:
    artifact_dirs: 27
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 69.1
    developer_ergonomics: 36.5
    discoverability: 83.9
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Presify Authentication
  slug: presify-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Presify Domain Security
  slug: presify-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Presify Vulnerability Disclosure
  slug: presify-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: presify-io
tags:
- Company
- Team
- Presence
- Monitoring
- Artificial Intelligence
website: https://presify.io/
---
