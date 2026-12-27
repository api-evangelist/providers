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
    agent_card: conformant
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 62.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 2
  name: 短.在线 Agentic Access
  operation_count: 43
  slug: xn-s7y-xn-3ds443g-agentic-access
  summary_line: 43 operations · 16 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://xn--s7y.xn--3ds443g
  baseurl_source: declared
  description: Click analytics for short links owned by the calling account.
  name: 短.在线 Analytics API
  slug: xn-s7y-xn-3ds443g-analytics-api
- baseURL: https://xn--s7y.xn--3ds443g
  baseurl_source: declared
  description: Prepare, retrieve, retry and delete campaign packs of short links and QR codes.
  name: 短.在线 Campaign packs API
  slug: xn-s7y-xn-3ds443g-campaign-packs-api
- baseURL: https://xn--s7y.xn--3ds443g
  baseurl_source: declared
  description: Machine discovery documents, including the static A2A Agent Card (discovery only, no A2A message endpoint), OAuth metadata and the capabilities snapshot.
  name: 短.在线 Discovery API
  slug: xn-s7y-xn-3ds443g-discovery-api
- baseURL: https://xn--s7y.xn--3ds443g
  baseurl_source: declared
  description: Create and poll short links
  name: 短.在线 Links API
  slug: xn-s7y-xn-3ds443g-links-api
- baseURL: https://xn--s7y.xn--3ds443g
  baseurl_source: declared
  description: Remote Model Context Protocol server
  name: 短.在线 MCP API
  slug: xn-s7y-xn-3ds443g-mcp-api
- baseURL: https://xn--s7y.xn--3ds443g
  baseurl_source: declared
  description: Authorization code + PKCE for public clients
  name: 短.在线 OAuth API
  slug: xn-s7y-xn-3ds443g-oauth-api
artifact_total: 30
common:
- group: build
  href: https://artifacts.apis.io/xn-s7y-xn-3ds443g/mcp/xn-s7y-xn-3ds443g-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/xn-s7y-xn-3ds443g-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/xn-s7y-xn-3ds443g/mcp/xn-s7y-xn-3ds443g-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/xn-s7y-xn-3ds443g-mcp.yml
- group: other
  href: https://artifacts.apis.io/xn-s7y-xn-3ds443g/capabilities/xn-s7y-xn-3ds443g-capability-edges.yml
  title: 短.在线 Business Capability Map
  type: CapabilityMap
  url: capabilities/xn-s7y-xn-3ds443g-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/xn-s7y-xn-3ds443g/agentic-access/xn-s7y-xn-3ds443g-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/xn-s7y-xn-3ds443g-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/xn-s7y-xn-3ds443g/plans/xn-s7y-xn-3ds443g-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xn-s7y-xn-3ds443g-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/xn-s7y-xn-3ds443g/rules/xn-s7y-xn-3ds443g-rules.yml
  title: ''
  type: Spectral
  url: rules/xn-s7y-xn-3ds443g-rules.yml
- group: design
  href: https://artifacts.apis.io/xn-s7y-xn-3ds443g/json-ld/xn-s7y-xn-3ds443g-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/xn-s7y-xn-3ds443g-context.jsonld
- group: design
  href: https://artifacts.apis.io/xn-s7y-xn-3ds443g/vocabulary/xn-s7y-xn-3ds443g-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/xn-s7y-xn-3ds443g-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/xn-s7y-xn-3ds443g/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/xn-s7y-xn-3ds443g/data-model/xn-s7y-xn-3ds443g-data-model.yml
  title: ''
  type: DataModel
  url: data-model/xn-s7y-xn-3ds443g-data-model.yml
- group: operate
  href: https://artifacts.apis.io/xn-s7y-xn-3ds443g/changelog/xn-s7y-xn-3ds443g-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/xn-s7y-xn-3ds443g-changelog.yml
- group: design
  href: https://artifacts.apis.io/xn-s7y-xn-3ds443g/conventions/xn-s7y-xn-3ds443g-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/xn-s7y-xn-3ds443g-conventions.yml
- group: design
  href: https://artifacts.apis.io/xn-s7y-xn-3ds443g/conventions/xn-s7y-xn-3ds443g-conventions.yml
  title: ''
  type: Conventions
  url: conventions/xn-s7y-xn-3ds443g-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://xn--s7y.xn--3ds443g/security
- group: auth
  href: https://artifacts.apis.io/xn-s7y-xn-3ds443g/authentication/xn-s7y-xn-3ds443g-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xn-s7y-xn-3ds443g-authentication.yml
- group: design
  href: https://artifacts.apis.io/xn-s7y-xn-3ds443g/errors/xn-s7y-xn-3ds443g-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/xn-s7y-xn-3ds443g-problem-types.yml
- group: design
  href: https://artifacts.apis.io/xn-s7y-xn-3ds443g/conformance/xn-s7y-xn-3ds443g-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xn-s7y-xn-3ds443g-conformance.yml
- group: agent
  href: https://artifacts.apis.io/xn-s7y-xn-3ds443g/llms/xn-s7y-xn-3ds443g-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xn-s7y-xn-3ds443g-llms.txt
- group: other
  href: https://artifacts.apis.io/xn-s7y-xn-3ds443g/a2a/xn-s7y-xn-3ds443g-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/xn-s7y-xn-3ds443g-a2a.yml
- group: auth
  href: https://artifacts.apis.io/xn-s7y-xn-3ds443g/well-known/xn-s7y-xn-3ds443g-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/xn-s7y-xn-3ds443g-security.txt
- group: agent
  href: https://artifacts.apis.io/xn-s7y-xn-3ds443g/well-known/xn-s7y-xn-3ds443g-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xn-s7y-xn-3ds443g-well-known.yml
- group: other
  href: https://artifacts.apis.io/xn-s7y-xn-3ds443g/hosts/xn-s7y-xn-3ds443g-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xn-s7y-xn-3ds443g-hosts.yml
- group: other
  href: https://artifacts.apis.io/xn-s7y-xn-3ds443g/vendors/xn-s7y-xn-3ds443g-vendors.yml
  title: ''
  type: Vendors
  url: vendors/xn-s7y-xn-3ds443g-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://xn--s7y.xn--3ds443g/en/docs/changelog
- group: auth
  href: https://artifacts.apis.io/xn-s7y-xn-3ds443g/scopes/xn-s7y-xn-3ds443g-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/xn-s7y-xn-3ds443g-scopes.yml
- group: auth
  href: https://artifacts.apis.io/xn-s7y-xn-3ds443g/security/xn-s7y-xn-3ds443g-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/xn-s7y-xn-3ds443g-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/xn-s7y-xn-3ds443g/security/xn-s7y-xn-3ds443g-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xn-s7y-xn-3ds443g-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xn--s7y.xn--3ds443g/
- group: docs
  title: ''
  type: Documentation
  url: https://xn--s7y.xn--3ds443g/en/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://xn--s7y.xn--3ds443g/en/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xn--s7y.xn--3ds443g/en/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xn--s7y.xn--3ds443g/en/legal/privacy
- group: operate
  title: ''
  type: Support
  url: https://xn--s7y.xn--3ds443g/en/security
created: '2026-11-28'
description: 短.在线 (Duan Online) is a public-beta link shortener and QR-code service operated by 短.在线, a company in Finland. It publishes an OpenAPI 3.1.0 REST API for creating, batching, listing, updating, disabling and analysing short links and QR codes, a remote MCP Streamable HTTP server at https://xn--s7y.xn--3ds443g/mcp for AI agents, OAuth authorization code + PKCE for public clients, and a static A2A Agent Card that is a discovery document only, with no A2A message transport. Redirects carry no ads; there is no SLA during the beta.
image: https://xn--s7y.xn--3ds443g/og/home-en.png
json_schemas:
- name: BatchCreateLinksResponse
  property_count: 6
  slug: xn-s7y-xn-3ds443g-batch-create-links-response
- name: CampaignPackPrepareRequest
  property_count: 3
  slug: xn-s7y-xn-3ds443g-campaign-pack-prepare-request
- name: CampaignPackResponse
  property_count: 6
  slug: xn-s7y-xn-3ds443g-campaign-pack-response
- name: CampaignPackRetryRequest
  property_count: 1
  slug: xn-s7y-xn-3ds443g-campaign-pack-retry-request
- name: CampaignSetupApplyRequest
  property_count: 3
  slug: xn-s7y-xn-3ds443g-campaign-setup-apply-request
- name: CampaignSetupResponse
  property_count: 4
  slug: xn-s7y-xn-3ds443g-campaign-setup-response
- name: CampaignSetupSaveRequest
  property_count: 4
  slug: xn-s7y-xn-3ds443g-campaign-setup-save-request
- name: Capabilities
  property_count: 12
  slug: xn-s7y-xn-3ds443g-capabilities
- name: CreateLinkRequest
  property_count: 0
  slug: xn-s7y-xn-3ds443g-create-link-request
- name: LinkAnalyticsResponse
  property_count: 12
  slug: xn-s7y-xn-3ds443g-link-analytics-response
- name: NonActiveLinkCreated
  property_count: 7
  slug: xn-s7y-xn-3ds443g-non-active-link-created
- name: OAuthAuthorizationServerMetadata
  property_count: 12
  slug: xn-s7y-xn-3ds443g-oauth-authorization-server-metadata
jsonld:
- class_count: 37
  name: Xn S7Y Xn 3Ds443G Context
  property_count: 135
  slug: xn-s7y-xn-3ds443g-context
layout: provider
mcp_servers:
- description: Remote MCP server at xn--s7y.xn--3ds443g requiring OAuth; 17 tools listed.
  name: 短.在线 MCP server
  slug: mcp-server
modified: '2026-12-18'
name: 短.在线
nav: Providers
network: true
overview: '短.在线 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Analytics API, Campaign packs API, Discovery API, and 3 more. Tagged areas include Company, Short Links, QR Codes, and Finland.


  The 短.在线 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  短.在线''s developer surface includes changelog, authentication, API reference, documentation, pricing, support, and 27 more developer resources.'
plans:
- name: 短.在线 Plans Pricing
  plan_count: 3
  slug: xn-s7y-xn-3ds443g-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: 短.在线 API Rules
  rule_count: 68
  severity_counts:
    error: 56
    hint: 0
    info: 5
    warn: 7
  slug: xn-s7y-xn-3ds443g-rules
scopes:
- name: 短.在线 Scopes
  scope_count: 6
  slug: xn-s7y-xn-3ds443g-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: developing
  composite: 53.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.05
      facet: regulatory
      mean: 15.1
      score: 42.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.89
  coverage:
    artifact_dirs: 27
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 73.7
    developer_ergonomics: 34.3
    discoverability: 76.7
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - finland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: 短.在线 Authentication
  slug: xn-s7y-xn-3ds443g-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: 短.在线 Domain Security
  slug: xn-s7y-xn-3ds443g-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: 短.在线 Vulnerability Disclosure
  slug: xn-s7y-xn-3ds443g-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: xn-s7y-xn-3ds443g-create-and-deploy-campaign
  slug: xn-s7y-xn-3ds443g-create-and-deploy-campaign
  url: https://artifacts.apis.io/xn-s7y-xn-3ds443g/skills/xn-s7y-xn-3ds443g-create-and-deploy-campaign.md
- name: xn-s7y-xn-3ds443g-create-link-with-qr
  slug: xn-s7y-xn-3ds443g-create-link-with-qr
  url: https://artifacts.apis.io/xn-s7y-xn-3ds443g/skills/xn-s7y-xn-3ds443g-create-link-with-qr.md
- name: xn-s7y-xn-3ds443g-register-and-obtain-token
  slug: xn-s7y-xn-3ds443g-register-and-obtain-token
  url: https://artifacts.apis.io/xn-s7y-xn-3ds443g/skills/xn-s7y-xn-3ds443g-register-and-obtain-token.md
slug: xn-s7y-xn-3ds443g
tags:
- Company
- Short Links
- QR Codes
- Finland
website: https://xn--s7y.xn--3ds443g/
---
