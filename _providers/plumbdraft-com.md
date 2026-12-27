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
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: PlumbDraft Agentic Access
  operation_count: 7
  slug: plumbdraft-com-agentic-access
  summary_line: 7 operations · 5 acting
api_count: 1
apis:
- baseURL: https://www.plumbdraft.com
  baseurl_source: declared
  description: The Compile API from PlumbDraft, for compile.
  name: PlumbDraft Compile API
  slug: plumbdraft-com-compile-api
- baseURL: https://www.plumbdraft.com
  baseurl_source: declared
  description: The Ergonomics API from PlumbDraft, for ergonomics.
  name: PlumbDraft Ergonomics API
  slug: plumbdraft-com-ergonomics-api
- baseURL: https://www.plumbdraft.com
  baseurl_source: declared
  description: The Export API from PlumbDraft, for export.
  name: PlumbDraft Export API
  slug: plumbdraft-com-export-api
- baseURL: https://www.plumbdraft.com
  baseurl_source: declared
  description: The Sketch To Plan API from PlumbDraft, for sketch to plan.
  name: PlumbDraft Sketch To Plan API
  slug: plumbdraft-com-sketch-to-plan-api
- baseURL: https://www.plumbdraft.com
  baseurl_source: declared
  description: The Takeoff API from PlumbDraft, for takeoff.
  name: PlumbDraft Takeoff API
  slug: plumbdraft-com-takeoff-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/plumbdraft-com/agentic-access/plumbdraft-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/plumbdraft-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/plumbdraft-com/plans/plumbdraft-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plumbdraft-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/plumbdraft-com/rules/plumbdraft-com-rules.yml
  title: ''
  type: Spectral
  url: rules/plumbdraft-com-rules.yml
- group: design
  href: https://artifacts.apis.io/plumbdraft-com/json-ld/plumbdraft-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/plumbdraft-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/plumbdraft-com/vocabulary/plumbdraft-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/plumbdraft-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/plumbdraft-com/data-model/plumbdraft-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/plumbdraft-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/plumbdraft-com/security/plumbdraft-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/plumbdraft-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/plumbdraft-com/errors/plumbdraft-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/plumbdraft-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/plumbdraft-com/conformance/plumbdraft-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plumbdraft-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/plumbdraft-com/llms/plumbdraft-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plumbdraft-com-llms.txt
- group: other
  href: https://artifacts.apis.io/plumbdraft-com/a2a/plumbdraft-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/plumbdraft-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/plumbdraft-com/mcp/plumbdraft-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/plumbdraft-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/plumbdraft-com/mcp/plumbdraft-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/plumbdraft-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/plumbdraft-com/well-known/plumbdraft-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/plumbdraft-com-security.txt
- group: agent
  href: https://artifacts.apis.io/plumbdraft-com/well-known/plumbdraft-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/plumbdraft-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/plumbdraft-com/hosts/plumbdraft-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/plumbdraft-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/plumbdraft-com/vendors/plumbdraft-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/plumbdraft-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/plumbdraft-com/authentication/plumbdraft-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/plumbdraft-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/plumbdraft-com/security/plumbdraft-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/plumbdraft-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/plumbdraft-com/security/plumbdraft-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plumbdraft-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.plumbdraft.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.plumbdraft.com/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://www.plumbdraft.com/openapi.json
- group: other
  title: ''
  type: Developers
  url: https://www.plumbdraft.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://www.plumbdraft.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.plumbdraft.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.plumbdraft.com/terms
created: '2026-12-23'
description: PlumbDraft offers a US‑imperial 2D/3D architectural floor‑plan CAD platform that lets homeowners, remodelers, and builders create detailed blueprints, AutoCAD DXF files, and material takeoffs directly in the browser. The service includes AI‑driven agent templates, clearance checks for IRC/NKBA, and a streamable HTTP MCP server for programmatic access. Pricing is a one‑time $14 fee for exported PDFs and DXF files, with free studio use and limited daily API calls.
image: https://www.plumbdraft.com/og-studio.png
json_schemas:
- name: FloorPlanRequest
  property_count: 1
  slug: plumbdraft-com-floor-plan-request
- name: SketchRequest
  property_count: 4
  slug: plumbdraft-com-sketch-request
jsonld:
- class_count: 2
  name: Plumbdraft Com Context
  property_count: 5
  slug: plumbdraft-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.plumbdraft.com requiring an API key.
  name: PlumbDraft MCP Server
  slug: plumbdraft-com-mcp-yml
modified: '2026-12-23'
name: PlumbDraft
nav: Providers
network: true
overview: 'PlumbDraft publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Compile API, Ergonomics API, Export API, and 2 more. Tagged areas include CAD, Floor Plans, Construction Materials, Homeowners, and Remodelers.


  The PlumbDraft catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PlumbDraft''s developer surface includes authentication, documentation, API reference, pricing, and 23 more developer resources.'
plans:
- name: PlumbDraft Plans Pricing
  plan_count: 4
  slug: plumbdraft-com-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: PlumbDraft API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: plumbdraft-com-rules
score:
  band: developing
  composite: 44.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.8
  coverage:
    artifact_dirs: 22
    catalog_earned: 65.2
    catalog_earned_first_party: 12.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 59.2
    developer_ergonomics: 27.9
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PlumbDraft Authentication
  slug: plumbdraft-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PlumbDraft Domain Security
  slug: plumbdraft-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: PlumbDraft Vulnerability Disclosure
  slug: plumbdraft-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: plumbdraft-com
tags:
- CAD
- Floor Plans
- Construction Materials
- Homeowners
- Remodelers
website: https://www.plumbdraft.com
---
