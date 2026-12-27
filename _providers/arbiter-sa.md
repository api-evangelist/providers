---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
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
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.8
  scored_at: '2026-12-26'
api_count: 4
apis:
- baseURL: https://ahkam.arbiter.sa/api/v1
  baseurl_source: declared
  description: 'Server-to-server partner API over the Ahkam index of published Saudi court rulings: hybrid search across rulings and analysis of redacted facts grounded only in the retrieved rulings, with a determini'
  name: Ahkam Knowledge REST API
  slug: ahkam-rest-api
- description: 'Stateless Streamable HTTP MCP server that lets AI agents search published Saudi court rulings, read a ruling (full text for registered accounts), search unofficial translations of foreign arbitration '
  name: Ahkam MCP Server
  slug: ahkam-mcp-server
- description: Remote MCP server for the Saudi Law Portal (البوابة الميسرة للأنظمة) that lets AI assistants search Saudi statute provisions, read full provisions or whole statutes, search government circulars and de
  name: Saudi Law Portal MCP Server
  slug: law-portal-mcp-server
- description: Remote MCP server for TicketBack (تيكت باك), Arbiter Company's passenger compensation service for flights, rail and ferries in Saudi Arabia. Public tools estimate compensation with its legal basis, li
  name: TicketBack MCP Server
  slug: ticketback-mcp-server
artifact_total: 22
common:
- group: operate
  href: https://artifacts.apis.io/arbiter-sa/rate-limits/arbiter-sa-ahkam-connector-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/arbiter-sa-ahkam-connector-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/arbiter-sa/plans/arbiter-sa-ahkam-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arbiter-sa-ahkam-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/arbiter-sa/rate-limits/arbiter-sa-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/arbiter-sa-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/arbiter-sa/plans/arbiter-sa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arbiter-sa-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/arbiter-sa/rules/arbiter-sa-rules.yml
  title: ''
  type: Spectral
  url: rules/arbiter-sa-rules.yml
- group: design
  href: https://artifacts.apis.io/arbiter-sa/json-ld/arbiter-sa-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/arbiter-sa-context.jsonld
- group: design
  href: https://artifacts.apis.io/arbiter-sa/vocabulary/arbiter-sa-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/arbiter-sa-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/arbiter-sa/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/arbiter-sa/data-model/arbiter-sa-data-model.yml
  title: ''
  type: DataModel
  url: data-model/arbiter-sa-data-model.yml
- group: design
  href: https://artifacts.apis.io/arbiter-sa/conventions/arbiter-sa-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/arbiter-sa-conventions.yml
- group: design
  href: https://artifacts.apis.io/arbiter-sa/conventions/arbiter-sa-conventions.yml
  title: ''
  type: Conventions
  url: conventions/arbiter-sa-conventions.yml
- group: start
  href: https://artifacts.apis.io/arbiter-sa/sandbox/arbiter-sa-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/arbiter-sa-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/arbiter-sa/authentication/arbiter-sa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arbiter-sa-authentication.yml
- group: auth
  href: https://artifacts.apis.io/arbiter-sa/scopes/arbiter-sa-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/arbiter-sa-scopes.yml
- group: design
  href: https://artifacts.apis.io/arbiter-sa/lifecycle/arbiter-sa-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/arbiter-sa-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/arbiter-sa/errors/arbiter-sa-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/arbiter-sa-error-codes.yml
- group: design
  href: https://artifacts.apis.io/arbiter-sa/conformance/arbiter-sa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arbiter-sa-conformance.yml
- group: other
  href: https://artifacts.apis.io/arbiter-sa/overlays/arbiter-sa-ahkam-rest-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/arbiter-sa-ahkam-rest-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/arbiter-sa/llms/arbiter-sa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arbiter-sa-llms.txt
- group: agent
  href: https://artifacts.apis.io/arbiter-sa/llms/arbiter-sa-law-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arbiter-sa-law-llms.txt
- group: agent
  href: https://artifacts.apis.io/arbiter-sa/llms/arbiter-sa-ahkam-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arbiter-sa-ahkam-llms.txt
- group: build
  href: https://artifacts.apis.io/arbiter-sa/mcp/arbiter-sa-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/arbiter-sa-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/arbiter-sa/mcp/arbiter-sa-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/arbiter-sa-mcp.yml
- group: auth
  href: https://artifacts.apis.io/arbiter-sa/well-known/arbiter-sa-ticketback-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arbiter-sa-ticketback-security.txt
- group: agent
  href: https://artifacts.apis.io/arbiter-sa/well-known/arbiter-sa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arbiter-sa-well-known.yml
- group: other
  href: https://artifacts.apis.io/arbiter-sa/hosts/arbiter-sa-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/arbiter-sa-hosts.yml
- group: build
  href: https://artifacts.apis.io/arbiter-sa/integrations/arbiter-sa-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/arbiter-sa-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/arbiter-sa/vendors/arbiter-sa-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/arbiter-sa-vendors.yml
- group: auth
  href: https://artifacts.apis.io/arbiter-sa/security/arbiter-sa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arbiter-sa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arbiter.sa/
- group: docs
  title: ''
  type: Documentation
  url: https://ahkam.arbiter.sa/developers
- group: docs
  title: ''
  type: APIReference
  url: https://ahkam.arbiter.sa/developers/rest
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ahkam.arbiter.sa/services/developers
- group: docs
  title: ''
  type: Documentation
  url: https://law.arbiter.sa/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://arbiter.sa/ar/pricing
- group: commercial
  title: ''
  type: Pricing
  url: https://ahkam.arbiter.sa/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arbiter.sa/ar/terms
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ahkam.arbiter.sa/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arbiter.sa/ar/privacy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ahkam.arbiter.sa/privacy
- group: start
  title: ''
  type: SignUp
  url: https://adel.arbiter.sa/portal/register?lang=ar
- group: operate
  title: ''
  type: Support
  url: https://arbiter.sa/en/contact
- group: other
  title: ''
  type: Leadership
  url: https://arbiter.sa/ar/team
- group: company
  title: ''
  type: Newsroom
  url: https://arbiter.sa/ar/news
- group: company
  title: ''
  type: About
  url: https://arbiter.sa/en/about
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/arbiter-sa
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://ahkam.arbiter.sa/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://ahkam.arbiter.sa/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://ahkam.arbiter.sa/privacy
- group: other
  title: ''
  type: AITransparency
  url: https://ahkam.arbiter.sa/developers/rest
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://mcp.ahkam.arbiter.sa/mcp
  - status: 401
    url: https://mcp.law.arbiter.sa/mcp
  - status: 200
    url: https://arbiter.sa/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'Arbiter (ARBITER COMPANY, شركة آربيتر) is a Saudi legal services company based in Madinah that delivers legal consultations, contract drafting, litigation, notarization and compliance services online through its Adel client portal. It also operates two public legal knowledge platforms with developer surfaces: Ahkam (أحكام, ahkam.arbiter.sa), a search engine over published Saudi court and quasi-judicial rulings with an HMAC-signed partner REST API and an OAuth or key-authenticated remote MCP server, and the Saudi Law Portal (البوابة الميسرة للأنظمة, law.arbiter.sa), which exposes Saudi statutes, regulations and government circulars to AI assistants through a remote MCP server. Analysis tools are grounded only in retrieved rulings or provisions and are labelled as research aids, not legal advice.'
image: https://arbiter.sa/media/01M6AJKKDGF89K1PGV8C706A69/w1080.webp
json_schemas:
- name: PostApiV1AnalyzeRequest
  property_count: 9
  slug: arbiter-sa-post-api-v1-analyze-request
- name: PostApiV1AnalyzeResponse
  property_count: 8
  slug: arbiter-sa-post-api-v1-analyze-response
- name: PostApiV1SandboxSearchRequest
  property_count: 6
  slug: arbiter-sa-post-api-v1-sandbox-search-request
- name: PostApiV1SandboxSearchResponse
  property_count: 8
  slug: arbiter-sa-post-api-v1-sandbox-search-response
- name: PostApiV1SearchRequest
  property_count: 6
  slug: arbiter-sa-post-api-v1-search-request
- name: PostApiV1SearchResponse
  property_count: 8
  slug: arbiter-sa-post-api-v1-search-response
jsonld:
- class_count: 6
  name: Arbiter Sa Context
  property_count: 19
  slug: arbiter-sa-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.ahkam.arbiter.sa over streamable HTTP requiring OAuth; 8 tools listed.
  name: Arbiter MCP Server
  slug: sa-arbiter-ahkam
modified: '2026-12-24'
name: Arbiter
nav: Providers
network: true
overview: 'Arbiter is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Ahkam Knowledge REST API, and 3 more. Tagged areas include Company, Legal, Legal Research, Court Rulings, and Saudi Arabia.


  The Arbiter catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Arbiter''s developer surface includes sandbox, authentication, documentation, API reference, pricing, signup flow, support, and 43 more developer resources.'
plans:
- name: Arbiter Ahkam Plans Pricing
  plan_count: 3
  slug: arbiter-sa-ahkam-plans-pricing
- name: Arbiter Plans Pricing
  plan_count: 2
  slug: arbiter-sa-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 2
  name: Arbiter Ahkam Connector Rate Limits
  slug: arbiter-sa-ahkam-connector-rate-limits
- limit_count: 5
  name: Arbiter Rate Limits
  slug: arbiter-sa-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Arbiter API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: arbiter-sa-rules
scopes:
- name: Arbiter Scopes
  scope_count: 2
  slug: arbiter-sa-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 53.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.8
      facet: regulatory
      mean: 15.1
      score: 47.1
      weight: 0.15
    base: 48.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.34
  coverage:
    artifact_dirs: 27
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 27.6
    developer_ergonomics: 50.6
    discoverability: 93.3
    operational_transparency: 42.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Arbiter Authentication
  slug: arbiter-sa-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Arbiter Domain Security
  slug: arbiter-sa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: analyze-redacted-facts
  slug: arbiter-sa-analyze-redacted-facts
  url: https://artifacts.apis.io/arbiter-sa/skills/arbiter-sa-analyze-redacted-facts.md
- name: search-saudi-rulings
  slug: arbiter-sa-search-saudi-rulings
  url: https://artifacts.apis.io/arbiter-sa/skills/arbiter-sa-search-saudi-rulings.md
slug: arbiter-sa
tags:
- Company
- Legal
- Legal Research
- Court Rulings
- Saudi Arabia
- MCP
- Artificial Intelligence
- Regulations
website: https://arbiter.sa/
---
