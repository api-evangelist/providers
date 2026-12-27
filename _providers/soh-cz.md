---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: SOH Agentic Access
  operation_count: 18
  slug: soh-cz-agentic-access
  summary_line: 18 operations · 8 acting
api_count: 1
apis:
- baseURL: https://www.soh.cz/api/v1
  baseurl_source: declared
  description: 'REST API for the SOH sound and lighting rental catalogue: product search and details, rental estimates in CZK, inquiry previews and visualizations without a key, plus OAuth-authorized drafts and non-b'
  name: SOH Rental API
  slug: soh-rental-api
- description: Remote Streamable HTTP MCP server (registry name cz.soh/rental) exposing the rental catalogue, estimates, visualizations and authorized inquiry tools to AI assistants.
  name: SOH Rental MCP Server
  slug: soh-rental-mcp
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/soh-cz/agentic-access/soh-cz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/soh-cz-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/soh-cz/rate-limits/soh-cz-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/soh-cz-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/soh-cz/rules/soh-cz-rules.yml
  title: ''
  type: Spectral
  url: rules/soh-cz-rules.yml
- group: design
  href: https://artifacts.apis.io/soh-cz/json-ld/soh-cz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/soh-cz-context.jsonld
- group: design
  href: https://artifacts.apis.io/soh-cz/vocabulary/soh-cz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/soh-cz-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/soh-cz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/soh-cz/data-model/soh-cz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/soh-cz-data-model.yml
- group: operate
  href: https://artifacts.apis.io/soh-cz/changelog/soh-cz-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/soh-cz-changelog.yml
- group: design
  href: https://artifacts.apis.io/soh-cz/conventions/soh-cz-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/soh-cz-conventions.yml
- group: design
  href: https://artifacts.apis.io/soh-cz/conventions/soh-cz-conventions.yml
  title: ''
  type: Conventions
  url: conventions/soh-cz-conventions.yml
- group: design
  href: https://artifacts.apis.io/soh-cz/errors/soh-cz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/soh-cz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/soh-cz/conformance/soh-cz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/soh-cz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/soh-cz/llms/soh-cz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/soh-cz-llms.txt
- group: build
  href: https://artifacts.apis.io/soh-cz/mcp/soh-cz-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/soh-cz-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/soh-cz/mcp/soh-cz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/soh-cz-mcp.yml
- group: other
  href: https://artifacts.apis.io/soh-cz/hosts/soh-cz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/soh-cz-hosts.yml
- group: auth
  href: https://artifacts.apis.io/soh-cz/scopes/soh-cz-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/soh-cz-scopes.yml
- group: auth
  href: https://artifacts.apis.io/soh-cz/authentication/soh-cz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/soh-cz-authentication.yml
- group: auth
  href: https://artifacts.apis.io/soh-cz/security/soh-cz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soh-cz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.soh.cz/
- group: docs
  title: ''
  type: Documentation
  url: https://www.soh.cz/mcp/about#en
- group: docs
  title: ''
  type: APIReference
  url: https://www.soh.cz/mcp/about
- group: operate
  title: ''
  type: Support
  url: https://www.soh.cz/en/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.soh.cz/mcp/about#terms
created: '2026-12-17'
description: SOH is a Prague, Czech Republic company that develops light-to-music control software and hardware and runs a sound and lighting equipment rental business with transport, installation and service. Its public SOH rental API and remote MCP server let applications and AI assistants search the rental catalogue, get indicative CZK rental price estimates including VAT and preview inquiries without a key; saving drafts and submitting a non-binding inquiry require customer OAuth authorization with PKCE.
image: https://www.soh.cz/data_images/Image/uvod/DMX-Music-Visualization-Light-Control-by-Music-dmx512-og.jpg
json_schemas:
- name: Catalog
  property_count: 5
  slug: soh-cz-catalog
- name: ChatHandoffPreview
  property_count: 6
  slug: soh-cz-chat-handoff-preview
- name: Draft
  property_count: 19
  slug: soh-cz-draft
- name: InquiryStatus
  property_count: 9
  slug: soh-cz-inquiry-status
- name: Preview
  property_count: 9
  slug: soh-cz-preview
- name: Quote
  property_count: 14
  slug: soh-cz-quote
jsonld:
- class_count: 20
  name: Soh Cz Context
  property_count: 104
  slug: soh-cz-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.soh.cz over streamable HTTP requiring OAuth; 9 tools listed.
  name: SOH rental MCP server
  slug: soh-rental-mcp-server
modified: '2026-12-17'
name: SOH
nav: Providers
network: true
overview: 'SOH publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Rental API, and 1 more. Tagged areas include Company, Equipment Rental, Audio, Lighting, and Event.


  The SOH catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SOH''s developer surface includes changelog, authentication, documentation, API reference, support, and 19 more developer resources.'
plans:
- name: SOH Plans Pricing
  plan_count: 0
  slug: soh-cz-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 1
  name: SOH Rate Limits
  slug: soh-cz-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: SOH API Rules
  rule_count: 59
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 5
  slug: soh-cz-rules
scopes:
- name: SOH Scopes
  scope_count: 6
  slug: soh-cz-scopes
  summary_line: 6 scopes · clientCredentials/authorizationCode
score:
  band: developing
  composite: 41.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.62
      facet: regulatory
      mean: 15.1
      score: 25.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.72
  coverage:
    artifact_dirs: 25
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 71.1
    developer_ergonomics: 34.3
    discoverability: 75.0
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - czech-republic
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SOH Authentication
  slug: soh-cz-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: SOH Domain Security
  slug: soh-cz-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: soh-estimate-rental
  slug: soh-cz-estimate-rental
  url: https://artifacts.apis.io/soh-cz/skills/soh-cz-estimate-rental.md
- name: soh-submit-inquiry
  slug: soh-cz-submit-inquiry
  url: https://artifacts.apis.io/soh-cz/skills/soh-cz-submit-inquiry.md
slug: soh-cz
tags:
- Company
- Equipment Rental
- Audio
- Lighting
- Event
- MCP
- Czech Republic
website: https://www.soh.cz/
---
