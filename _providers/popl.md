---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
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
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 1
  name: Popl Agentic Access
  operation_count: 7
  slug: popl-agentic-access
  summary_line: 7 operations · 2 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: The Popl MCP (formerly Ask Popl) is a remote Streamable HTTP MCP server that connects a Popl Event Lead Capture account to AI assistants, exposing leads, events, members, qualifiers, event ROI, person
  name: Popl Enrichment MCP
  slug: popl-mcp
- baseURL: https://target.popl.co
  baseurl_source: declared
  description: Trade shows, conferences, expos and summits, and their attendee, speaker and exhibitor lists.
  name: Popl Events API
  slug: popl-events-api
- baseURL: https://api.popl.co
  baseurl_source: declared
  description: The Pub API from Popl, for pub.
  name: Popl Pub API
  slug: popl-pub-api
artifact_total: 23
common:
- group: agent
  title: ''
  type: MCPServer
  url: https://target.popl.co/api/mcp
- group: agent
  href: https://artifacts.apis.io/popl/agentic-access/popl-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/popl-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/popl/rate-limits/popl-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/popl-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/popl/plans/popl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/popl-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/popl/rules/popl-rules.yml
  title: ''
  type: Spectral
  url: rules/popl-rules.yml
- group: design
  href: https://artifacts.apis.io/popl/json-ld/popl-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/popl-context.jsonld
- group: design
  href: https://artifacts.apis.io/popl/vocabulary/popl-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/popl-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/popl/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/popl/data-model/popl-data-model.yml
  title: ''
  type: DataModel
  url: data-model/popl-data-model.yml
- group: design
  href: https://artifacts.apis.io/popl/conventions/popl-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/popl-conventions.yml
- group: design
  href: https://artifacts.apis.io/popl/conventions/popl-conventions.yml
  title: ''
  type: Conventions
  url: conventions/popl-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.popl.co/
- group: auth
  href: https://artifacts.apis.io/popl/security/popl-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/popl-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/popl/security/popl-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/popl-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/popl/scopes/popl-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/popl-scopes.yml
- group: design
  href: https://artifacts.apis.io/popl/errors/popl-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/popl-error-codes.yml
- group: design
  href: https://artifacts.apis.io/popl/conformance/popl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/popl-conformance.yml
- group: agent
  href: https://artifacts.apis.io/popl/llms/popl-target-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/popl-target-llms.txt
- group: agent
  href: https://artifacts.apis.io/popl/llms/popl-site-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/popl-site-llms.txt
- group: agent
  href: https://artifacts.apis.io/popl/llms/popl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/popl-llms.txt
- group: build
  href: https://artifacts.apis.io/popl/mcp/popl-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/popl-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/popl/well-known/popl-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/popl-support-security.txt
- group: auth
  href: https://artifacts.apis.io/popl/well-known/popl-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/popl-security.txt
- group: auth
  href: https://artifacts.apis.io/popl/well-known/popl-security-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/popl-security-security.txt
- group: auth
  href: https://artifacts.apis.io/popl/well-known/popl-privacy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/popl-privacy-security.txt
- group: auth
  href: https://artifacts.apis.io/popl/well-known/popl-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/popl-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/popl/well-known/popl-dash-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/popl-dash-security.txt
- group: auth
  href: https://artifacts.apis.io/popl/well-known/popl-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/popl-api-security.txt
- group: agent
  href: https://artifacts.apis.io/popl/well-known/popl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/popl-well-known.yml
- group: other
  href: https://artifacts.apis.io/popl/hosts/popl-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/popl-hosts.yml
- group: build
  href: https://artifacts.apis.io/popl/integrations/popl-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/popl-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/popl/vendors/popl-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/popl-vendors.yml
- group: auth
  href: https://artifacts.apis.io/popl/authentication/popl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/popl-authentication.yml
- group: auth
  href: https://artifacts.apis.io/popl/security/popl-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/popl-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/popl/security/popl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/popl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://popl.co/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.popl.co/
- group: company
  title: ''
  type: Blog
  url: https://popl.co/blogs/all
- group: commercial
  title: ''
  type: Pricing
  url: https://popl.co/pages/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.popl.co/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://support.popl.co/en/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://popl.co/pages/terms-of-service
- group: start
  title: ''
  type: Login
  url: https://dash.popl.co/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://popl.co/llms.txt
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://privacy.popl.co/privacy-policy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://privacy.popl.co/privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://security.popl.co/
created: '2026-12-23'
description: Popl is an in-person AI go-to-market platform for B2B teams that drive revenue from trade shows, conferences and live events, covering event lead capture (badge scanning, digital business cards), CRM sync, enrichment, prospecting and event ROI reporting. Developers can reach Popl through the Popl open API (members, leads and analytics, keyed per team), the Popl Enrichment MCP server for existing Event Lead Capture customers, and Target, an event agent exposing verified attendee, speaker and exhibitor lists as both a REST API with a published OpenAPI and a remote MCP server.
image: https://popl.co/cdn/shop/files/OG_static_1.png?v=1738598058&width=2048
json_schemas:
- name: GetApiPubAnalyticsGetanalyticsResponse
  property_count: 11
  slug: popl-get-api-pub-analytics-getanalytics-response
- name: GetApiPubV2LeadsLeadidResponse
  property_count: 16
  slug: popl-get-api-pub-v2-leads-leadid-response
- name: PostApiPubMembersInvitememberRequest
  property_count: 19
  slug: popl-post-api-pub-members-invitemember-request
- name: PostApiPubV2LeadsSearchRequest
  property_count: 5
  slug: popl-post-api-pub-v2-leads-search-request
- name: PostApiPubV2LeadsSearchResponse
  property_count: 3
  slug: popl-post-api-pub-v2-leads-search-response
- name: PutApiPubMembersUpdatemembercardRequest
  property_count: 40
  slug: popl-put-api-pub-members-updatemembercard-request
jsonld:
- class_count: 16
  name: Popl Context
  property_count: 96
  slug: popl-context
layout: provider
mcp_servers:
- description: ''
  name: Popl MCP Server
  slug: mcp
- description: ''
  name: Popl MCP Server
  slug: mcp-2
modified: '2026-12-23'
name: Popl
nav: Providers
network: true
overview: 'Popl publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Events API, Pub API, and 1 more. Tagged areas include Company, Event Lead Capture, Trade Shows, Lead Generation, and Digital Business Cards.


  The Popl catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Popl''s developer surface includes authentication, documentation, engineering blog, pricing, support, and 42 more developer resources.'
plans:
- name: Popl Plans Pricing
  plan_count: 1
  slug: popl-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 1
  name: Popl Rate Limits
  slug: popl-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Popl API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: popl-rules
scopes:
- name: Popl Scopes
  scope_count: 2
  slug: popl-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 50.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.45
      facet: regulatory
      mean: 15.1
      score: 58.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.4
  coverage:
    artifact_dirs: 24
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 57.4
    contract_governance: 35.6
    contract_quality: 43.0
    developer_ergonomics: 29.7
    discoverability: 85.0
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 66.7
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 58.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Popl Authentication
  slug: popl-authentication
  summary_line: http/apiKey/oauth2 · 4 schemes
- kind: domain-security
  name: Popl Domain Security
  slug: popl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Popl Vulnerability Disclosure
  slug: popl-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Popl Trust Center
  slug: popl-trust-center
  summary_line: SOC 2 Type II
skill_count: 2
skills:
- name: popl-event-attendee-list
  slug: popl-event-attendee-list
  url: https://artifacts.apis.io/popl/skills/popl-event-attendee-list.md
- name: popl-lead-export
  slug: popl-lead-export
  url: https://artifacts.apis.io/popl/skills/popl-lead-export.md
slug: popl
tags:
- Company
- Event Lead Capture
- Trade Shows
- Lead Generation
- Digital Business Cards
- CRM Integration
- Data Enrichment
- MCP
- Sales Prospecting
website: https://popl.co/
---
