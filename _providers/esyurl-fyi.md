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
    agentic_commerce: self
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
    mcp_registry_listing: listed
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 2
  name: esyURL Agentic Access
  operation_count: 42
  slug: esyurl-fyi-agentic-access
  summary_line: 42 operations · 21 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://esyurl.fyi
  baseurl_source: declared
  description: The auth API from esyURL — 7 operation(s) for auth.
  name: esyURL Auth API
  slug: esyurl-fyi-auth-api
- baseURL: https://esyurl.fyi
  baseurl_source: declared
  description: The domain API from esyURL — 2 operation(s) for domain.
  name: esyURL Domain API
  slug: esyurl-fyi-domain-api
- baseURL: https://esyurl.fyi
  baseurl_source: declared
  description: The groups API from esyURL — 5 operation(s) for groups.
  name: esyURL Groups API
  slug: esyurl-fyi-groups-api
- baseURL: https://esyurl.fyi
  baseurl_source: declared
  description: The links API from esyURL — 6 operation(s) for links.
  name: esyURL Links API
  slug: esyurl-fyi-links-api
- baseURL: https://esyurl.fyi
  baseurl_source: declared
  description: The Mcp API from esyURL — 1 operation(s) for mcp.
  name: esyURL MCP API
  slug: esyurl-fyi-mcp-api
- baseURL: https://esyurl.fyi
  baseurl_source: declared
  description: The Me API from esyURL — 1 operation(s) for me.
  name: esyURL Me API
  slug: esyurl-fyi-me-api
- baseURL: https://esyurl.fyi
  baseurl_source: declared
  description: The public API from esyURL — 7 operation(s) for public.
  name: esyURL Public API
  slug: esyurl-fyi-public-api
- baseURL: https://esyurl.fyi
  baseurl_source: declared
  description: The Render API from esyURL — 1 operation(s) for render.
  name: esyURL Render API
  slug: esyurl-fyi-render-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/esyurl-fyi/capabilities/esyurl-fyi-capability-edges.yml
  title: esyURL Business Capability Map
  type: CapabilityMap
  url: capabilities/esyurl-fyi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/esyurl-fyi/agentic-access/esyurl-fyi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/esyurl-fyi-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/esyurl-fyi/rules/esyurl-fyi-rules.yml
  title: ''
  type: Spectral
  url: rules/esyurl-fyi-rules.yml
- group: design
  href: https://artifacts.apis.io/esyurl-fyi/json-ld/esyurl-fyi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/esyurl-fyi-context.jsonld
- group: design
  href: https://artifacts.apis.io/esyurl-fyi/vocabulary/esyurl-fyi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/esyurl-fyi-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/esyurl-fyi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/esyurl-fyi/data-model/esyurl-fyi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/esyurl-fyi-data-model.yml
- group: design
  href: https://artifacts.apis.io/esyurl-fyi/errors/esyurl-fyi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/esyurl-fyi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/esyurl-fyi/conformance/esyurl-fyi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/esyurl-fyi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/esyurl-fyi/llms/esyurl-fyi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/esyurl-fyi-llms.txt
- group: agent
  href: https://artifacts.apis.io/esyurl-fyi/mcp/esyurl-fyi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/esyurl-fyi-mcp.yml
- group: agent
  href: https://artifacts.apis.io/esyurl-fyi/well-known/esyurl-fyi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/esyurl-fyi-well-known.yml
- group: other
  href: https://artifacts.apis.io/esyurl-fyi/hosts/esyurl-fyi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/esyurl-fyi-hosts.yml
- group: other
  href: https://artifacts.apis.io/esyurl-fyi/vendors/esyurl-fyi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/esyurl-fyi-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fboldo
- group: auth
  href: https://artifacts.apis.io/esyurl-fyi/authentication/esyurl-fyi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/esyurl-fyi-authentication.yml
- group: auth
  href: https://artifacts.apis.io/esyurl-fyi/security/esyurl-fyi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/esyurl-fyi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://esyurl.fyi/
- group: docs
  title: ''
  type: Documentation
  url: https://esyurl.fyi/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://esyurl.fyi/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://esyurl.fyi/llms.txt
- group: auth
  title: ''
  type: Auth
  url: https://esyurl.fyi/auth.md
- group: commercial
  title: ''
  type: TermsOfService
  url: https://esyurl.fyi/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://esyurl.fyi/legal/privacy
created: '2026-11-07'
description: esyURL provides a short‑link and QR‑code service designed for AI agents. Since 2007 it lets agents create custom domains, redirect rules, and QR styles via a REST‑style MCP API. The platform offers a llms.txt prompt interface, auth.md documentation, and openapi.json spec for programmatic use. It targets developers building autonomous agents that need reliable link shortening and tracking, with usage statistics and bot detection. The service is operated by Filipe Boldo and emphasizes privacy, terms of use, and a simple, dashboard‑free experience.
json_schemas:
- name: AgentRegistration
  property_count: 10
  slug: esyurl-fyi-agent-registration
- name: Domain
  property_count: 9
  slug: esyurl-fyi-domain
- name: LinkPageInput
  property_count: 9
  slug: esyurl-fyi-link-page-input
- name: LinkVisits
  property_count: 10
  slug: esyurl-fyi-link-visits
- name: Me
  property_count: 2
  slug: esyurl-fyi-me
- name: RenderRequest
  property_count: 12
  slug: esyurl-fyi-render-request
- name: ShortLink
  property_count: 19
  slug: esyurl-fyi-short-link
- name: UpdateLink
  property_count: 9
  slug: esyurl-fyi-update-link
jsonld:
- class_count: 27
  name: Esyurl Fyi Context
  property_count: 107
  slug: esyurl-fyi-context
layout: provider
mcp_servers:
- description: Remote MCP server at esyurl.fyi.
  name: esyURL MCP Server
  slug: esyurl-fyi-mcp-yml
modified: '2026-11-07'
name: esyURL
nav: Providers
network: true
overview: 'esyURL publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Auth API, Domain API, Groups API, and 5 more. Tagged areas include Company, Short Links, QR Codes, AI Agents, and MCP.


  The esyURL catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  esyURL''s developer surface includes authentication, documentation, API reference, getting-started guide, and 20 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: esyURL API Rules
  rule_count: 53
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 12
  slug: esyurl-fyi-rules
score:
  band: developing
  composite: 41.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.56
  coverage:
    artifact_dirs: 24
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 73.6
    developer_ergonomics: 45.8
    discoverability: 71.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/esyurl-fyi/esyurl-fyi-2026-12-08T204256.png
security:
- kind: authentication
  name: esyURL Authentication
  slug: esyurl-fyi-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: esyURL Domain Security
  slug: esyurl-fyi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: esyurl-fyi
tags:
- Company
- Short Links
- QR Codes
- AI Agents
- MCP
website: https://esyurl.fyi/
---
