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
    event_surface_described: documented
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 72.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 40
  human_in_the_loop: 2
  name: TracePass Agentic Access
  operation_count: 79
  slug: tracepass-eu-agentic-access
  summary_line: 79 operations · 40 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.tracepass.eu
  baseurl_source: declared
  description: 'Digital Product Passport REST API (v1): passports, products, parties, lifecycle, batches, access grants, EPCIS 2.0 events and JSON-LD exports.'
  name: TracePass API
  slug: tracepass-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/tracepass-eu/agentic-access/tracepass-eu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tracepass-eu-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tracepass-eu/rules/tracepass-eu-rules.yml
  title: ''
  type: Spectral
  url: rules/tracepass-eu-rules.yml
- group: design
  href: https://artifacts.apis.io/tracepass-eu/json-ld/tracepass-eu-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tracepass-eu-context.jsonld
- group: design
  href: https://artifacts.apis.io/tracepass-eu/vocabulary/tracepass-eu-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tracepass-eu-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tracepass-eu/data-model/tracepass-eu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tracepass-eu-data-model.yml
- group: design
  href: https://artifacts.apis.io/tracepass-eu/conventions/tracepass-eu-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tracepass-eu-conventions.yml
- group: design
  href: https://artifacts.apis.io/tracepass-eu/conventions/tracepass-eu-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tracepass-eu-conventions.yml
- group: design
  href: https://artifacts.apis.io/tracepass-eu/errors/tracepass-eu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tracepass-eu-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/tracepass-eu/mcp/tracepass-eu-hosted-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tracepass-eu-hosted-mcp.yml
- group: build
  href: https://artifacts.apis.io/tracepass-eu/integrations/tracepass-eu-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/tracepass-eu-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/tracepass-eu/scopes/tracepass-eu-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tracepass-eu-scopes.yml
- group: auth
  href: https://artifacts.apis.io/tracepass-eu/authentication/tracepass-eu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tracepass-eu-authentication.yml
- group: agent
  href: https://artifacts.apis.io/tracepass-eu/mcp/tracepass-eu-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/tracepass-eu-hosted-mcp.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.tracepass.eu/docs/quickstart
- group: commercial
  href: https://artifacts.apis.io/tracepass-eu/plans/tracepass-eu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tracepass-eu-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/tracepass-eu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.tracepass.eu/trust
- group: auth
  href: https://artifacts.apis.io/tracepass-eu/security/tracepass-eu-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/tracepass-eu-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/tracepass-eu/conformance/tracepass-eu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tracepass-eu-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tracepass-eu/llms/tracepass-eu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tracepass-eu-llms.txt
- group: auth
  href: https://artifacts.apis.io/tracepass-eu/well-known/tracepass-eu-tracepass-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tracepass-eu-tracepass-security.txt
- group: auth
  href: https://artifacts.apis.io/tracepass-eu/well-known/tracepass-eu-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tracepass-eu-security.txt
- group: agent
  href: https://artifacts.apis.io/tracepass-eu/well-known/tracepass-eu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tracepass-eu-well-known.yml
- group: other
  href: https://artifacts.apis.io/tracepass-eu/hosts/tracepass-eu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tracepass-eu-hosts.yml
- group: other
  href: https://artifacts.apis.io/tracepass-eu/vendors/tracepass-eu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tracepass-eu-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.tracepass.eu/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.tracepass.eu/regulatory/changelog
- group: auth
  href: https://artifacts.apis.io/tracepass-eu/security/tracepass-eu-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tracepass-eu-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tracepass-eu/security/tracepass-eu-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tracepass-eu-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tracepass-eu/security/tracepass-eu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tracepass-eu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tracepass.eu/
- group: docs
  title: ''
  type: Documentation
  url: https://www.tracepass.eu/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tracepass.eu/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tracepass.eu/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tracepass.eu/privacy
- group: commercial
  href: https://artifacts.apis.io/tracepass-eu/terms/tracepass-eu-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tracepass-eu-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tracepass-eu/privacy/tracepass-eu-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tracepass-eu-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tracepass-eu/compliance/tracepass-eu-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tracepass-eu-compliance.yml
- group: other
  href: https://artifacts.apis.io/tracepass-eu/eligibility/tracepass-eu-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tracepass-eu-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/tracepass-eu/data-license/tracepass-eu-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tracepass-eu-data-license.yml
- group: other
  title: ''
  type: APIsJSON
  url: https://www.tracepass.eu/apis.json
- group: other
  title: ''
  type: APICatalog
  url: https://www.tracepass.eu/.well-known/api-catalog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tracepass.eu
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.tracepass.eu/trust
created: '2026-10-30'
description: TracePass (TracePass LTD) is an EU Digital Product Passport platform for manufacturers. Its REST API creates, publishes and manages passports, products, supply-chain parties, batches, access grants and EPCIS 2.0 events with GS1 Digital Link identifiers and JSON-LD exports, secured by tp_ API keys or OAuth 2.0 with PKCE. A hosted remote MCP server at ai.tracepass.eu gives AI assistants the same access, and the company publishes an APIs.json, an OpenAPI 3.1 contract and an RFC 9727 api-catalog.
image: https://www.tracepass.eu/opengraph-image
json_schemas:
- name: ComplianceVerdict
  property_count: 8
  slug: tracepass-eu-compliance-verdict
- name: Party
  property_count: 11
  slug: tracepass-eu-party
- name: PassportField
  property_count: 14
  slug: tracepass-eu-passport-field
- name: Passport
  property_count: 36
  slug: tracepass-eu-passport
- name: QrJsonEnvelope
  property_count: 10
  slug: tracepass-eu-qr-json-envelope
- name: SnapshotList
  property_count: 6
  slug: tracepass-eu-snapshot-list
jsonld:
- class_count: 60
  name: Tracepass Eu Context
  property_count: 188
  slug: tracepass-eu-context
layout: provider
mcp_servers:
- description: Remote MCP server at ai.tracepass.eu.
  name: TracePass MCP Server
  slug: tracepass-eu-hosted-mcp-yml
modified: '2026-12-03'
name: TracePass
nav: Providers
network: true
overview: 'TracePass publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Digital Product Passport, EU-Regulation, and Sustainability.


  The TracePass catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TracePass'' developer surface includes authentication, getting-started guide, changelog, documentation, pricing, and 39 more developer resources.'
plans:
- name: TracePass Plans Pricing
  plan_count: 7
  slug: tracepass-eu-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 123
  extends:
  - spectral:oas
  name: TracePass API Rules
  rule_count: 82
  severity_counts:
    error: 65
    hint: 0
    info: 4
    warn: 13
  slug: tracepass-eu-rules
scopes:
- name: TracePass Scopes
  scope_count: 10
  slug: tracepass-eu-scopes
  summary_line: 10 scopes · authorizationCode
score:
  band: strong
  composite: 66.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 60.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.19
  coverage:
    artifact_dirs: 31
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 22.0
    contract_quality: 74.7
    developer_ergonomics: 38.8
    discoverability: 91.7
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 66.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/tracepass-eu/tracepass-eu-2026-11-03T144941.png
security:
- kind: authentication
  name: TracePass Authentication
  slug: tracepass-eu-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: TracePass Domain Security
  slug: tracepass-eu-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: TracePass Vulnerability Disclosure
  slug: tracepass-eu-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: TracePass Trust Center
  slug: tracepass-eu-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: passport-management
  slug: tracepass-eu-passport-management
  url: https://artifacts.apis.io/tracepass-eu/skills/tracepass-eu-passport-management.md
slug: tracepass-eu
tags:
- Company
- Artificial Intelligence
- Digital Product Passport
- EU-Regulation
- Sustainability
website: https://tracepass.eu/
---
