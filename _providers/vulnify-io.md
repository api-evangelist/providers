---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 1
  name: Vulnify Agentic Access
  operation_count: 27
  slug: vulnify-io-agentic-access
  summary_line: 27 operations · 15 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.vulnify.io
  baseurl_source: declared
  description: The Email API from Vulnify, for email.
  name: Vulnify Email API
  slug: vulnify-io-email-api
- baseURL: https://api.vulnify.io
  baseurl_source: declared
  description: Called by agents with an API key (Bearer vln_live_... / vln_test_... or X-API-Key), except /v1/mcp which requires an OAuth access token (Bearer vln_oat_...). Contract v1.
  name: Vulnify Machine API
  slug: vulnify-io-machine-api-api
- baseURL: https://api.vulnify.io
  baseurl_source: declared
  description: OAuth 2.1 authorization server for MCP clients (public clients, PKCE S256, RFC 7591 registration, RFC 7662 introspection). Consent and connected-apps routes use the dashboard session.
  name: Vulnify OAuth API
  slug: vulnify-io-oauth-api
- baseURL: https://api.vulnify.io
  baseurl_source: declared
  description: The Public API from Vulnify, for public.
  name: Vulnify Public API
  slug: vulnify-io-public-api
artifact_total: 16
asyncapis:
- description: ''
  name: Vulnify Io Webhooks
  slug: vulnify-io-webhooks
common:
- group: other
  href: https://artifacts.apis.io/vulnify-io/capabilities/vulnify-io-capability-edges.yml
  title: Vulnify Business Capability Map
  type: CapabilityMap
  url: capabilities/vulnify-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/vulnify-io/agentic-access/vulnify-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vulnify-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/vulnify-io/rules/vulnify-io-rules.yml
  title: ''
  type: Spectral
  url: rules/vulnify-io-rules.yml
- group: design
  href: https://artifacts.apis.io/vulnify-io/json-ld/vulnify-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vulnify-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/vulnify-io/vocabulary/vulnify-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vulnify-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vulnify-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vulnify-io/asyncapi/vulnify-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vulnify-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/vulnify-io/data-model/vulnify-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vulnify-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/vulnify-io/conventions/vulnify-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/vulnify-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/vulnify-io/conventions/vulnify-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vulnify-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://www.vulnify.io/disclosure
- group: auth
  href: https://artifacts.apis.io/vulnify-io/authentication/vulnify-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vulnify-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/vulnify-io/errors/vulnify-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vulnify-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vulnify-io/conformance/vulnify-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vulnify-io-conformance.yml
- group: auth
  href: https://artifacts.apis.io/vulnify-io/well-known/vulnify-io-vulnify-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vulnify-io-vulnify-security.txt
- group: auth
  href: https://artifacts.apis.io/vulnify-io/well-known/vulnify-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vulnify-io-security.txt
- group: auth
  href: https://artifacts.apis.io/vulnify-io/well-known/vulnify-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vulnify-io-app-security.txt
- group: agent
  href: https://artifacts.apis.io/vulnify-io/well-known/vulnify-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vulnify-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/vulnify-io/hosts/vulnify-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vulnify-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/vulnify-io/packages/vulnify-io-packages.yml
  title: ''
  type: Packages
  url: packages/vulnify-io-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.vulnify.io/trust
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@vulnify/sdk
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vulnify
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.vulnify.io/quickstart/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.vulnify.io/changelog/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.vulnify.io/api/
- group: auth
  href: https://artifacts.apis.io/vulnify-io/security/vulnify-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vulnify-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vulnify-io/security/vulnify-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vulnify-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vulnify.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vulnify.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.vulnify.io/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://www.vulnify.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.vulnify.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.vulnify.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.vulnify.io/privacy
created: '2026-11-28'
description: Vulnify provides a runtime authorization layer for AI agents, enabling fine‑grained control over which actions agents can perform, where they can act, and how many records they can access. The platform offers tools such as an MCP scanner, audit logs, and integrations with popular AI services, helping organizations enforce security policies and compliance while maintaining flexibility for AI‑driven workflows.
image: https://www.vulnify.io/og/og-default.png
json_schemas:
- name: PolicyRecord
  property_count: 11
  slug: vulnify-io-policy-record
- name: PolicySpec
  property_count: 9
  slug: vulnify-io-policy-spec
- name: PolicyTestCase
  property_count: 3
  slug: vulnify-io-policy-test-case
jsonld:
- class_count: 11
  name: Vulnify Io Context
  property_count: 44
  slug: vulnify-io-context
layout: provider
modified: '2026-11-28'
name: Vulnify
nav: Providers
network: true
overview: 'Vulnify publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Email API, Machine API, OAuth API, and 1 more. Tagged areas include Artificial Intelligence, Security, Authorization, Runtime, and Platform.


  The Vulnify catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Vulnify''s developer surface includes authentication, getting-started guide, changelog, API reference, documentation, pricing, engineering blog, and 28 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Vulnify API Rules
  rule_count: 54
  severity_counts:
    error: 43
    hint: 0
    info: 5
    warn: 6
  slug: vulnify-io-rules
score:
  band: developing
  composite: 51.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.55
      facet: regulatory
      mean: 15.1
      score: 32.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.42
  coverage:
    artifact_dirs: 25
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 65.0
    developer_ergonomics: 59.9
    discoverability: 76.8
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Vulnify Authentication
  slug: vulnify-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Vulnify Domain Security
  slug: vulnify-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Vulnify Vulnerability Disclosure
  slug: vulnify-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: vulnify-io-apply-and-test-policies
  slug: vulnify-io-apply-and-test-policies
  url: https://artifacts.apis.io/vulnify-io/skills/vulnify-io-apply-and-test-policies.md
- name: vulnify-io-oauth-authorization-code-flow
  slug: vulnify-io-oauth-authorization-code-flow
  url: https://artifacts.apis.io/vulnify-io/skills/vulnify-io-oauth-authorization-code-flow.md
slug: vulnify-io
tags:
- Artificial Intelligence
- Security
- Authorization
- Runtime
- Platform
website: https://vulnify.io/
---
