---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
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
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Jurisprudencia.io Agentic Access
  operation_count: 14
  slug: jurisprudencia-io-agentic-access
  summary_line: 14 operations
api_count: 1
apis:
- baseURL: https://jurisprudencia.io/api
  baseurl_source: declared
  description: The Administrative Documents API from Jurisprudencia.io, for administrative documents.
  name: Jurisprudencia.io Administrative Documents API
  slug: jurisprudencia-io-administrative-documents-api
- baseURL: https://jurisprudencia.io/api
  baseurl_source: declared
  description: The Case law API from Jurisprudencia.io, for case law.
  name: Jurisprudencia.io Case law API
  slug: jurisprudencia-io-case-law-api
- baseURL: https://jurisprudencia.io/api
  baseurl_source: declared
  description: The Decisions API from Jurisprudencia.io, for decisions.
  name: Jurisprudencia.io Decisions API
  slug: jurisprudencia-io-decisions-api
- baseURL: https://jurisprudencia.io/api
  baseurl_source: declared
  description: The Evidence API from Jurisprudencia.io, for evidence.
  name: Jurisprudencia.io Evidence API
  slug: jurisprudencia-io-evidence-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/jurisprudencia-io/agentic-access/jurisprudencia-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jurisprudencia-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/jurisprudencia-io/rate-limits/jurisprudencia-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jurisprudencia-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jurisprudencia-io/plans/jurisprudencia-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jurisprudencia-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/jurisprudencia-io/rules/jurisprudencia-io-rules.yml
  title: ''
  type: Spectral
  url: rules/jurisprudencia-io-rules.yml
- group: design
  href: https://artifacts.apis.io/jurisprudencia-io/json-ld/jurisprudencia-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jurisprudencia-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/jurisprudencia-io/vocabulary/jurisprudencia-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jurisprudencia-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/jurisprudencia-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/jurisprudencia-io/data-model/jurisprudencia-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jurisprudencia-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/jurisprudencia-io/conventions/jurisprudencia-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/jurisprudencia-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/jurisprudencia-io/lifecycle/jurisprudencia-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/jurisprudencia-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/jurisprudencia-io/errors/jurisprudencia-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jurisprudencia-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jurisprudencia-io/conformance/jurisprudencia-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jurisprudencia-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/jurisprudencia-io/overlays/jurisprudencia-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/jurisprudencia-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/jurisprudencia-io/llms/jurisprudencia-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jurisprudencia-io-llms.txt
- group: build
  href: https://artifacts.apis.io/jurisprudencia-io/mcp/jurisprudencia-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/jurisprudencia-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/jurisprudencia-io/mcp/jurisprudencia-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jurisprudencia-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/jurisprudencia-io/well-known/jurisprudencia-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jurisprudencia-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/jurisprudencia-io/hosts/jurisprudencia-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/jurisprudencia-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/jurisprudencia-io/integrations/jurisprudencia-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/jurisprudencia-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/jurisprudencia-io/authentication/jurisprudencia-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jurisprudencia-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/jurisprudencia-io/security/jurisprudencia-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jurisprudencia-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jurisprudencia.io/
- group: docs
  title: ''
  type: Documentation
  url: https://jurisprudencia.io/api/
- group: docs
  title: ''
  type: APIReference
  url: https://jurisprudencia.io/swagger/
- group: company
  title: ''
  type: Blog
  url: https://jurisprudencia.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://jurisprudencia.io/#planes
- group: start
  title: ''
  type: Login
  url: https://jurisprudencia.io/login/
- group: operate
  title: ''
  type: Support
  url: https://jurisprudencia.io/account/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jurisprudencia.io/terminos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jurisprudencia.io/privacidad/
created: '2026-12-25'
description: Jurisprudencia.io is a Spanish AI-assisted case-law search service for lawyers, tax advisers, in-house legal teams and public administrations in Spain. It lets users find Spanish and European Union court decisions in their own words from ChatGPT or Claude, returning resolutions with literal extracts, ECLI identifiers and links to official sources (CENDOJ, BOE, Tribunal Constitucional, CURIA, DYCTEA and DGT PETETE). It offers a remote MCP server, ChatGPT and Claude directory apps, and a JSON REST API with an OpenAPI contract and Swagger documentation for integrating case-law search into other products.
image: https://jurisprudencia.io/images/apple-touch-icon.png
json_schemas:
- name: CourtInstitution
  property_count: 7
  slug: jurisprudencia-io-court-institution
- name: Court
  property_count: 4
  slug: jurisprudencia-io-court
- name: Decision
  property_count: 30
  slug: jurisprudencia-io-decision
jsonld:
- class_count: 4
  name: Jurisprudencia Io Context
  property_count: 39
  slug: jurisprudencia-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at jurisprudencia.io over streamable HTTP requiring OAuth; 10 tools listed.
  name: Jurisprudencia.io MCP server
  slug: jurisprudencia-io
modified: '2026-12-25'
name: Jurisprudencia.io
nav: Providers
network: true
overview: 'Jurisprudencia.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Administrative Documents API, Case law API, Decisions API, and 1 more. Tagged areas include Company, Legal, Case Law, Legal Research, and Spain.


  The Jurisprudencia.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Jurisprudencia.io''s developer surface includes authentication, documentation, API reference, engineering blog, pricing, support, and 24 more developer resources.'
plans:
- name: Jurisprudencia.io Plans Pricing
  plan_count: 4
  slug: jurisprudencia-io-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 6
  name: Jurisprudencia.io Rate Limits
  slug: jurisprudencia-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Jurisprudencia.io API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: jurisprudencia-io-rules
score:
  band: developing
  composite: 50.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.56
  coverage:
    artifact_dirs: 26
    catalog_earned: 83.8
    catalog_earned_first_party: 24.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 69.6
    developer_ergonomics: 36.6
    discoverability: 75.0
    operational_transparency: 28.6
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
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Jurisprudencia.io Authentication
  slug: jurisprudencia-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Jurisprudencia.io Domain Security
  slug: jurisprudencia-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: gather-evidence-for-an-answer
  slug: jurisprudencia-io-gather-evidence-for-an-answer
  url: https://artifacts.apis.io/jurisprudencia-io/skills/jurisprudencia-io-gather-evidence-for-an-answer.md
- name: research-spanish-case-law
  slug: jurisprudencia-io-research-spanish-case-law
  url: https://artifacts.apis.io/jurisprudencia-io/skills/jurisprudencia-io-research-spanish-case-law.md
- name: research-tax-doctrine
  slug: jurisprudencia-io-research-tax-doctrine
  url: https://artifacts.apis.io/jurisprudencia-io/skills/jurisprudencia-io-research-tax-doctrine.md
- name: verify-a-citation
  slug: jurisprudencia-io-verify-a-citation
  url: https://artifacts.apis.io/jurisprudencia-io/skills/jurisprudencia-io-verify-a-citation.md
slug: jurisprudencia-io
tags:
- Company
- Legal
- Case Law
- Legal Research
- Spain
- European Union
- Artificial Intelligence
- MCP
website: https://jurisprudencia.io/
---
