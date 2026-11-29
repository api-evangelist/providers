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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: unknown
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: paginated
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 7
  human_in_the_loop: 1
  name: Lead Radar Agentic Access
  operation_count: 15
  slug: lead-radar-fr-agentic-access
  summary_line: 15 operations · 7 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: B2B lead generation from Google Maps, search businesses, deduplicate, enrich emails.
  name: Lead Radar API
  slug: lead-radar-api
- baseURL: https://lead-radar.fr
  baseurl_source: declared
  description: 'B2B lead generation from Google Maps: search businesses, deduplicate, enrich emails. Fully usable by AI agents: create an account and get an API key in a single call. Human-readable docs: https://lead'
  name: Lead Radar API API
  slug: lead-radar-api-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/lead-radar-fr/plans/lead-radar-fr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lead-radar-fr-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lead-radar-fr/rules/lead-radar-fr-rules.yml
  title: ''
  type: Spectral
  url: rules/lead-radar-fr-rules.yml
- group: design
  href: https://artifacts.apis.io/lead-radar-fr/json-ld/lead-radar-fr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lead-radar-fr-context.jsonld
- group: design
  href: https://artifacts.apis.io/lead-radar-fr/vocabulary/lead-radar-fr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lead-radar-fr-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lead-radar-fr/data-model/lead-radar-fr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lead-radar-fr-data-model.yml
- group: design
  href: https://artifacts.apis.io/lead-radar-fr/errors/lead-radar-fr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lead-radar-fr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lead-radar-fr/conformance/lead-radar-fr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lead-radar-fr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lead-radar-fr/llms/lead-radar-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lead-radar-fr-llms.txt
- group: build
  href: https://artifacts.apis.io/lead-radar-fr/mcp/lead-radar-fr-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/lead-radar-fr-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/lead-radar-fr/mcp/lead-radar-fr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lead-radar-fr-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lead-radar-fr/well-known/lead-radar-fr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lead-radar-fr-well-known.yml
- group: other
  href: https://artifacts.apis.io/lead-radar-fr/hosts/lead-radar-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lead-radar-fr-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://lead-radar.fr/login
- group: auth
  href: https://artifacts.apis.io/lead-radar-fr/security/lead-radar-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lead-radar-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lead-radar.fr/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://lead-radar.fr/developers
- group: docs
  title: ''
  type: Documentation
  url: https://lead-radar.fr/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://lead-radar.fr/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lead-radar.fr/cgu
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lead-radar.fr/confidentialite
created: '2026-11-15'
description: Lead Radar provides a B2B prospecting platform for French businesses, allowing users to search companies by location, extract contact details, and enrich leads with email addresses. The service offers a free trial with credits, various subscription plans, and integrates with AI assistants via an MCP endpoint. It aggregates public data from Google Maps and other sources to deliver comprehensive lead information.
image: http://localhost:3000/logo.png
json_schemas:
- name: Lead
  property_count: 9
  slug: lead-radar-fr-lead
- name: Search
  property_count: 8
  slug: lead-radar-fr-search
jsonld:
- class_count: 3
  name: Lead Radar Fr Context
  property_count: 17
  slug: lead-radar-fr-context
layout: provider
mcp_servers:
- description: Remote MCP server at lead-radar.fr.
  name: Lead Radar MCP Server
  slug: lead-radar-fr-mcp-yml
modified: '2026-11-15'
name: Lead Radar
nav: Providers
network: true
overview: 'Lead Radar publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include B2B, Lead Generation, French Market, Software-as-a-Service, and Prospecting.


  The Lead Radar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lead Radar''s developer surface includes documentation, API reference, and 18 more developer resources.'
plans:
- name: Lead Radar Plans Pricing
  plan_count: 6
  slug: lead-radar-fr-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Lead Radar API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: lead-radar-fr-rules
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.51
  coverage:
    artifact_dirs: 21
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 66.7
    developer_ergonomics: 26.2
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 42.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Lead Radar Authentication
  slug: lead-radar-fr-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Lead Radar Domain Security
  slug: lead-radar-fr-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: search
  slug: lead-radar-fr-search
slug: lead-radar-fr
tags:
- B2B
- Lead Generation
- French Market
- Software-as-a-Service
- Prospecting
website: https://lead-radar.fr/
---
