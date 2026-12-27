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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 109
  human_in_the_loop: 0
  name: Synergieloc Agentic Access
  operation_count: 176
  slug: synergieloc-fr-agentic-access
  summary_line: 176 operations · 109 acting
api_count: 1
apis:
- baseURL: https://synergieloc.fr
  baseurl_source: declared
  description: The acquisition API from Synergieloc, for acquisition.
  name: Synergieloc Acquisition API
  slug: synergieloc-fr-acquisition-api
- baseURL: https://synergieloc.fr
  baseurl_source: declared
  description: The api-ia API from Synergieloc, for api-ia.
  name: Synergieloc API Ia API
  slug: synergieloc-fr-api-ia-api
- baseURL: https://synergieloc.fr
  baseurl_source: declared
  description: The api-ia-industrial API from Synergieloc, for api-ia-industrial.
  name: Synergieloc API Ia Industrial API
  slug: synergieloc-fr-api-ia-industrial-api
- baseURL: https://synergieloc.fr
  baseurl_source: declared
  description: The cao-indus API from Synergieloc, for cao-indus.
  name: Synergieloc Cao Indus API
  slug: synergieloc-fr-cao-indus-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/synergieloc-fr/agentic-access/synergieloc-fr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/synergieloc-fr-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/synergieloc-fr/rules/synergieloc-fr-rules.yml
  title: ''
  type: Spectral
  url: rules/synergieloc-fr-rules.yml
- group: design
  href: https://artifacts.apis.io/synergieloc-fr/json-ld/synergieloc-fr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/synergieloc-fr-context.jsonld
- group: design
  href: https://artifacts.apis.io/synergieloc-fr/vocabulary/synergieloc-fr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/synergieloc-fr-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/synergieloc-fr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/synergieloc-fr/data-model/synergieloc-fr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/synergieloc-fr-data-model.yml
- group: design
  href: https://artifacts.apis.io/synergieloc-fr/errors/synergieloc-fr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/synergieloc-fr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/synergieloc-fr/conformance/synergieloc-fr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/synergieloc-fr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/synergieloc-fr/llms/synergieloc-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/synergieloc-fr-llms.txt
- group: agent
  href: https://artifacts.apis.io/synergieloc-fr/mcp/synergieloc-fr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/synergieloc-fr-mcp.yml
- group: agent
  href: https://artifacts.apis.io/synergieloc-fr/well-known/synergieloc-fr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/synergieloc-fr-well-known.yml
- group: other
  href: https://artifacts.apis.io/synergieloc-fr/hosts/synergieloc-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/synergieloc-fr-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://synergieloc.fr/mentions-legales
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://synergieloc.fr/en/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://synergieloc.fr/portal/tiers/login
- group: docs
  title: ''
  type: Documentation
  url: https://synergieloc.fr/guides
- group: docs
  title: ''
  type: APIReference
  url: https://synergieloc.fr/llms.txt
- group: auth
  href: https://artifacts.apis.io/synergieloc-fr/authentication/synergieloc-fr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/synergieloc-fr-authentication.yml
- group: auth
  href: https://artifacts.apis.io/synergieloc-fr/security/synergieloc-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synergieloc-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://synergieloc.fr/
created: '2026-11-25'
description: Synergieloc provides a secure rental management software platform featuring automated rent collection, accounting, lease management, and syndic services. It leverages dedicated VPN WireGuard connections and two‑factor authentication to ensure data protection for agencies and private landlords.
jsonld:
- class_count: 2
  name: Synergieloc Fr Context
  property_count: 6
  slug: synergieloc-fr-context
layout: provider
mcp_servers:
- description: Remote MCP server at synergieloc.fr requiring an API key.
  name: Synergieloc MCP Server
  slug: synergieloc-fr-mcp-yml
modified: '2026-11-25'
name: Synergieloc
nav: Providers
network: true
overview: 'Synergieloc publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Acquisition API, API Ia API, API Ia Industrial API, and 1 more. Tagged areas include Company, Real Estate, Software-as-a-Service, Property Management, and Rentals.


  The Synergieloc catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Synergieloc''s developer surface includes documentation, API reference, authentication, and 17 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Synergieloc API Rules
  rule_count: 56
  severity_counts:
    error: 45
    hint: 0
    info: 4
    warn: 7
  slug: synergieloc-fr-rules
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.54
  coverage:
    artifact_dirs: 19
    catalog_earned: 45.8
    catalog_earned_first_party: 0.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 59.7
    developer_ergonomics: 29.7
    discoverability: 71.7
    operational_transparency: 0.0
  previous_composite: 36.5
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
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Synergieloc Authentication
  slug: synergieloc-fr-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Synergieloc Domain Security
  slug: synergieloc-fr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: synergieloc-fr-acquisition-webhook-flow
  slug: synergieloc-fr-acquisition-webhook-flow
  url: https://artifacts.apis.io/synergieloc-fr/skills/synergieloc-fr-acquisition-webhook-flow.md
- name: synergieloc-fr-create-project-run-simulation
  slug: synergieloc-fr-create-project-run-simulation
  url: https://artifacts.apis.io/synergieloc-fr/skills/synergieloc-fr-create-project-run-simulation.md
- name: synergieloc-fr-signup-and-get-profile
  slug: synergieloc-fr-signup-and-get-profile
  url: https://artifacts.apis.io/synergieloc-fr/skills/synergieloc-fr-signup-and-get-profile.md
slug: synergieloc-fr
tags:
- Company
- Real Estate
- Software-as-a-Service
- Property Management
- Rentals
website: https://synergieloc.fr/
---
