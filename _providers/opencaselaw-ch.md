---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: OpenCaseLaw Agentic Access
  operation_count: 62
  slug: opencaselaw-ch-agentic-access
  summary_line: 62 operations · 10 acting
api_count: 1
apis:
- baseURL: https://mcp.opencaselaw.ch/api
  baseurl_source: declared
  description: The Admin API from OpenCaseLaw — 1 operation(s) for admin.
  name: OpenCaseLaw Admin API
  slug: opencaselaw-ch-admin-api
- baseURL: https://mcp.opencaselaw.ch/api
  baseurl_source: declared
  description: The Analysis API from OpenCaseLaw — 2 operation(s) for analysis.
  name: OpenCaseLaw Analysis API
  slug: opencaselaw-ch-analysis-api
- baseURL: https://mcp.opencaselaw.ch/api
  baseurl_source: declared
  description: The Billing API from OpenCaseLaw — 10 operation(s) for billing.
  name: OpenCaseLaw Billing API
  slug: opencaselaw-ch-billing-api
- baseURL: https://mcp.opencaselaw.ch/api
  baseurl_source: declared
  description: The Case Law API from OpenCaseLaw — 5 operation(s) for case law.
  name: OpenCaseLaw Case Law API
  slug: opencaselaw-ch-case-law-api
- baseURL: https://mcp.opencaselaw.ch/api
  baseurl_source: declared
  description: The Citation Graph API from OpenCaseLaw — 3 operation(s) for citation graph.
  name: OpenCaseLaw Citation Graph API
  slug: opencaselaw-ch-citation-graph-api
- baseURL: https://mcp.opencaselaw.ch/api
  baseurl_source: declared
  description: The Citation Integrity API from OpenCaseLaw — 3 operation(s) for citation integrity.
  name: OpenCaseLaw Citation Integrity API
  slug: opencaselaw-ch-citation-integrity-api
- baseURL: https://mcp.opencaselaw.ch/api
  baseurl_source: declared
  description: The Commentaries API from OpenCaseLaw — 2 operation(s) for commentaries.
  name: OpenCaseLaw Commentaries API
  slug: opencaselaw-ch-commentaries-api
- baseURL: https://mcp.opencaselaw.ch/api
  baseurl_source: declared
  description: The Coverage API from OpenCaseLaw — 2 operation(s) for coverage.
  name: OpenCaseLaw Coverage API
  slug: opencaselaw-ch-coverage-api
- baseURL: https://mcp.opencaselaw.ch/api
  baseurl_source: declared
  description: The Decision Structure API from OpenCaseLaw — 4 operation(s) for decision structure.
  name: OpenCaseLaw Decision Structure API
  slug: opencaselaw-ch-decision-structure-api
- baseURL: https://mcp.opencaselaw.ch/api
  baseurl_source: declared
  description: The Exports API from OpenCaseLaw — 5 operation(s) for exports.
  name: OpenCaseLaw Exports API
  slug: opencaselaw-ch-exports-api
- baseURL: https://mcp.opencaselaw.ch/api
  baseurl_source: declared
  description: The Legislation API from OpenCaseLaw — 3 operation(s) for legislation.
  name: OpenCaseLaw Legislation API
  slug: opencaselaw-ch-legislation-api
- baseURL: https://mcp.opencaselaw.ch/api
  baseurl_source: declared
  description: The Materialien API from OpenCaseLaw — 5 operation(s) for materialien.
  name: OpenCaseLaw Materialien API
  slug: opencaselaw-ch-materialien-api
- baseURL: https://mcp.opencaselaw.ch/api
  baseurl_source: declared
  description: The Research API from OpenCaseLaw — 5 operation(s) for research.
  name: OpenCaseLaw Research API
  slug: opencaselaw-ch-research-api
- baseURL: https://mcp.opencaselaw.ch/api
  baseurl_source: declared
  description: The Scholarship API from OpenCaseLaw — 8 operation(s) for scholarship.
  name: OpenCaseLaw Scholarship API
  slug: opencaselaw-ch-scholarship-api
- baseURL: https://mcp.opencaselaw.ch/api
  baseurl_source: declared
  description: The Statutes API from OpenCaseLaw — 4 operation(s) for statutes.
  name: OpenCaseLaw Statutes API
  slug: opencaselaw-ch-statutes-api
artifact_total: 29
common:
- group: other
  href: https://artifacts.apis.io/opencaselaw-ch/capabilities/opencaselaw-ch-capability-edges.yml
  title: OpenCaseLaw Business Capability Map
  type: CapabilityMap
  url: capabilities/opencaselaw-ch-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/opencaselaw-ch/agentic-access/opencaselaw-ch-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/opencaselaw-ch-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/opencaselaw-ch/plans/opencaselaw-ch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opencaselaw-ch-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/opencaselaw-ch/rules/opencaselaw-ch-rules.yml
  title: ''
  type: Spectral
  url: rules/opencaselaw-ch-rules.yml
- group: design
  href: https://artifacts.apis.io/opencaselaw-ch/json-ld/opencaselaw-ch-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/opencaselaw-ch-context.jsonld
- group: design
  href: https://artifacts.apis.io/opencaselaw-ch/vocabulary/opencaselaw-ch-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/opencaselaw-ch-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/opencaselaw-ch/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/opencaselaw-ch/data-model/opencaselaw-ch-data-model.yml
  title: ''
  type: DataModel
  url: data-model/opencaselaw-ch-data-model.yml
- group: build
  href: https://artifacts.apis.io/opencaselaw-ch/cli/opencaselaw-ch-cli.yml
  title: ''
  type: CLI
  url: cli/opencaselaw-ch-cli.yml
- group: design
  href: https://artifacts.apis.io/opencaselaw-ch/errors/opencaselaw-ch-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/opencaselaw-ch-problem-types.yml
- group: design
  href: https://artifacts.apis.io/opencaselaw-ch/conformance/opencaselaw-ch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opencaselaw-ch-conformance.yml
- group: agent
  href: https://artifacts.apis.io/opencaselaw-ch/llms/opencaselaw-ch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opencaselaw-ch-llms.txt
- group: build
  href: https://artifacts.apis.io/opencaselaw-ch/mcp/opencaselaw-ch-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/opencaselaw-ch-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/opencaselaw-ch/mcp/opencaselaw-ch-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/opencaselaw-ch-mcp.yml
- group: other
  href: https://artifacts.apis.io/opencaselaw-ch/hosts/opencaselaw-ch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/opencaselaw-ch-hosts.yml
- group: other
  href: https://artifacts.apis.io/opencaselaw-ch/vendors/opencaselaw-ch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/opencaselaw-ch-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opencaselaw.ch/datenschutz/
- group: auth
  href: https://artifacts.apis.io/opencaselaw-ch/security/opencaselaw-ch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opencaselaw-ch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opencaselaw.ch/
- group: docs
  title: ''
  type: Documentation
  url: https://opencaselaw.ch/api/
- group: docs
  title: ''
  type: APIReference
  url: https://mcp.opencaselaw.ch/api/docs
- group: docs
  title: ''
  type: OpenAPI
  url: https://mcp.opencaselaw.ch/api/openapi.json
created: '2026-11-19'
description: OpenCaseLaw provides an open, searchable record of Swiss legal decisions and legislation. It aggregates over 1,040,000 court decisions dating back to 1875, including federal, cantonal, and European Court of Human Rights judgments, as well as more than 21,000 laws. All content is released under CC0 and rebuilt daily, making it accessible to both humans and machines for research, analysis, and public transparency. The platform supports multilingual access and offers APIs for programmatic retrieval of legal documents.
image: https://opencaselaw.ch/og-image.png
json_schemas:
- name: _AttestBody
  property_count: 6
  slug: opencaselaw-ch-attest-body
- name: FindSupportRequest
  property_count: 3
  slug: opencaselaw-ch-find-support-request
- name: MockDecisionRequest
  property_count: 8
  slug: opencaselaw-ch-mock-decision-request
- name: ReflectRequest
  property_count: 5
  slug: opencaselaw-ch-reflect-request
- name: StrengthenRequest
  property_count: 5
  slug: opencaselaw-ch-strengthen-request
- name: VerifyRequest
  property_count: 7
  slug: opencaselaw-ch-verify-request
jsonld:
- class_count: 9
  name: Opencaselaw Ch Context
  property_count: 28
  slug: opencaselaw-ch-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.opencaselaw.ch.
  name: OpenCaseLaw MCP Server
  slug: opencaselaw-ch-mcp-yml
modified: '2026-11-19'
name: OpenCaseLaw
nav: Providers
network: true
overview: 'OpenCaseLaw publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Admin API, Analysis API, Billing API, and 12 more. Tagged areas include Legal, Open Data, Switzerland, Court Decisions, and Legislation.


  The OpenCaseLaw catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OpenCaseLaw''s developer surface includes CLI, documentation, API reference, and 19 more developer resources.'
plans:
- name: OpenCaseLaw Plans Pricing
  plan_count: 1
  slug: opencaselaw-ch-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: OpenCaseLaw API Rules
  rule_count: 45
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 8
  slug: opencaselaw-ch-rules
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 13.3
      score: 9.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.91
  coverage:
    artifact_dirs: 23
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 62.0
    developer_ergonomics: 27.3
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: OpenCaseLaw Domain Security
  slug: opencaselaw-ch-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: opencaselaw-ch-billing-checkout-get-license
  slug: opencaselaw-ch-billing-checkout-get-license
  url: https://artifacts.apis.io/opencaselaw-ch/skills/opencaselaw-ch-billing-checkout-get-license.md
- name: opencaselaw-ch-citation-integrity
  slug: opencaselaw-ch-citation-integrity
  url: https://artifacts.apis.io/opencaselaw-ch/skills/opencaselaw-ch-citation-integrity.md
slug: opencaselaw-ch
tags:
- Legal
- Open Data
- Switzerland
- Court Decisions
- Legislation
website: https://opencaselaw.ch/
---
