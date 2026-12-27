---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    delegated_identity: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Vitef Agentic Access
  operation_count: 25
  slug: vitef-com-agentic-access
  summary_line: 25 operations · 11 acting
api_count: 1
apis:
- baseURL: https://api.vitef.com
  baseurl_source: declared
  description: Nos API (clé d’API, facturation à l’usage). Jamais de rupture sans nouvelle version majeure.
  name: Vitef B2B (v1) API
  slug: vitef-com-b2b-v1-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/vitef-com/agentic-access/vitef-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vitef-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/vitef-com/rules/vitef-com-rules.yml
  title: ''
  type: Spectral
  url: rules/vitef-com-rules.yml
- group: design
  href: https://artifacts.apis.io/vitef-com/json-ld/vitef-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vitef-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/vitef-com/vocabulary/vitef-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vitef-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vitef-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vitef-com/data-model/vitef-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vitef-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/vitef-com/conventions/vitef-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/vitef-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/vitef-com/conventions/vitef-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vitef-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/vitef-com/errors/vitef-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vitef-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vitef-com/conformance/vitef-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vitef-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vitef-com/llms/vitef-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vitef-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/vitef-com/mcp/vitef-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vitef-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/vitef-com/hosts/vitef-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vitef-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/vitef-com/vendors/vitef-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vitef-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vitef.com/mentions-legales
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vitef.com/confidentialite
- group: company
  title: ''
  type: Blog
  url: https://vitef.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://api.vitef.com/docs
- group: auth
  href: https://artifacts.apis.io/vitef-com/authentication/vitef-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vitef-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vitef-com/security/vitef-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vitef-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vitef.com/
created: '2026-11-28'
description: Vitef provides online tools for generating letters, attestations, and everyday calculations such as loan pre‑approvals, termination notices, and other legal documents. Users can quickly create PDFs without registration, with options for certified mailing. The service offers free, instant document generation in French, targeting individuals and small businesses needing quick administrative paperwork.
image: https://vitef.com/og/site
json_schemas:
- name: Catalogue
  property_count: 9
  slug: vitef-com-catalogue
- name: CompanyProfile
  property_count: 19
  slug: vitef-com-company-profile
- name: FuelStations
  property_count: 7
  slug: vitef-com-fuel-stations
- name: LetterDetail
  property_count: 20
  slug: vitef-com-letter-detail
- name: LetterRender
  property_count: 7
  slug: vitef-com-letter-render
- name: Shipment
  property_count: 20
  slug: vitef-com-shipment
jsonld:
- class_count: 61
  name: Vitef Com Context
  property_count: 178
  slug: vitef-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.vitef.com.
  name: Vitef MCP Server
  slug: vitef-com-mcp-yml
modified: '2026-11-28'
name: Vitef
nav: Providers
network: true
overview: 'Vitef publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: B2B (v1) API. Tagged areas include Company.


  The Vitef catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vitef''s developer surface includes engineering blog, API reference, authentication, and 18 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Vitef API Rules
  rule_count: 60
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 5
  slug: vitef-com-rules
score:
  band: thin
  composite: 35.3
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
    base: 35.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.29
  coverage:
    artifact_dirs: 24
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 71.5
    developer_ergonomics: 22.7
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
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
security:
- kind: authentication
  name: Vitef Authentication
  slug: vitef-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Vitef Domain Security
  slug: vitef-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: vitef-com-create-and-send-letter
  slug: vitef-com-create-and-send-letter
  url: https://artifacts.apis.io/vitef-com/skills/vitef-com-create-and-send-letter.md
slug: vitef-com
tags:
- Company
website: https://vitef.com/
---
