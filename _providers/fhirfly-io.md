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
  - scopes
  - rate-limits
  - security
  - sandbox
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
    cli: full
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 61.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: FHIRfly Agentic Access
  operation_count: 50
  slug: fhirfly-io-agentic-access
  summary_line: 50 operations
api_count: 1
apis:
- description: Hosted Model Context Protocol server exposing FHIRfly healthcare reference-data tools (drug, provider, diagnosis, lab, claims and UK terminology lookups) to AI assistants over streamable HTTP, authent
  name: FHIRfly MCP Server
  slug: fhirfly-mcp-server
- baseURL: https://api.fhirfly.io
  baseurl_source: declared
  description: NCCI edits, MUE limits, fee schedule, and coverage determinations
  name: FHIRfly Claims API
  slug: fhirfly-io-claims-api
- baseURL: https://api.fhirfly.io
  baseurl_source: declared
  description: FHIR endpoints and Direct addresses for providers
  name: FHIRfly Connectivity API
  slug: fhirfly-io-connectivity-api
- baseURL: https://api.fhirfly.io
  baseurl_source: declared
  description: Vaccine code lookups
  name: FHIRfly CVX API
  slug: fhirfly-io-cvx-api
- baseURL: https://api.fhirfly.io
  baseurl_source: declared
  description: Drug-drug interaction reference data from FDA-approved labeling with RxNorm enrichment
  name: FHIRfly DDI API
  slug: fhirfly-io-ddi-api
- baseURL: https://api.fhirfly.io
  baseurl_source: declared
  description: UK Dictionary of Medicines and Devices (NHS)
  name: FHIRfly Dm+d API
  slug: fhirfly-io-dm-d-api
- baseURL: https://api.fhirfly.io
  baseurl_source: declared
  description: FDA drug label lookups
  name: FHIRfly FDA Labels API
  slug: fhirfly-io-fda-labels-api
- baseURL: https://api.fhirfly.io
  baseurl_source: declared
  description: CMS HCC risk adjustment crosswalk (ICD-10 to HCC mappings)
  name: FHIRfly HCC API
  slug: fhirfly-io-hcc-api
- baseURL: https://api.fhirfly.io
  baseurl_source: declared
  description: ICD-10-CM/PCS code lookups
  name: FHIRfly ICD 10 API
  slug: fhirfly-io-icd-10-api
- baseURL: https://api.fhirfly.io
  baseurl_source: declared
  description: LOINC observation code lookups
  name: FHIRfly LOINC API
  slug: fhirfly-io-loinc-api
- baseURL: https://api.fhirfly.io
  baseurl_source: declared
  description: Vaccine manufacturer lookups
  name: FHIRfly MVX API
  slug: fhirfly-io-mvx-api
- baseURL: https://api.fhirfly.io
  baseurl_source: declared
  description: National Drug Code lookups
  name: FHIRfly NDC API
  slug: fhirfly-io-ndc-api
- baseURL: https://api.fhirfly.io
  baseurl_source: declared
  description: National Provider Identifier lookups
  name: FHIRfly NPI API
  slug: fhirfly-io-npi-api
- baseURL: https://api.fhirfly.io
  baseurl_source: declared
  description: UK NHS OPCS-4 procedure classification codes
  name: FHIRfly OPCS 4 API
  slug: fhirfly-io-opcs-4-api
- baseURL: https://api.fhirfly.io
  baseurl_source: declared
  description: RxNorm drug nomenclature lookups
  name: FHIRfly Rx Norm API
  slug: fhirfly-io-rxnorm-api
- baseURL: https://api.fhirfly.io
  baseurl_source: declared
  description: Full-text search across code systems
  name: FHIRfly Search API
  slug: fhirfly-io-search-api
- baseURL: https://api.fhirfly.io
  baseurl_source: declared
  description: State Medicaid Agency FHIR endpoint directory
  name: FHIRfly SMA API
  slug: fhirfly-io-sma-api
- baseURL: https://api.fhirfly.io
  baseurl_source: declared
  description: SNOMED CT clinical terminology lookups (IPS free set)
  name: FHIRfly SNOMED CT API
  slug: fhirfly-io-snomed-ct-api
artifact_total: 37
common:
- group: agent
  href: https://artifacts.apis.io/fhirfly-io/agentic-access/fhirfly-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fhirfly-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/fhirfly-io/rate-limits/fhirfly-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fhirfly-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fhirfly-io/plans/fhirfly-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fhirfly-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fhirfly-io/rules/fhirfly-io-rules.yml
  title: ''
  type: Spectral
  url: rules/fhirfly-io-rules.yml
- group: design
  href: https://artifacts.apis.io/fhirfly-io/json-ld/fhirfly-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fhirfly-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/fhirfly-io/vocabulary/fhirfly-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fhirfly-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fhirfly-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fhirfly-io/data-model/fhirfly-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fhirfly-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/fhirfly-io/cli/fhirfly-io-cli.yml
  title: ''
  type: CLI
  url: cli/fhirfly-io-cli.yml
- group: design
  href: https://artifacts.apis.io/fhirfly-io/conventions/fhirfly-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fhirfly-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/fhirfly-io/sandbox/fhirfly-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fhirfly-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/fhirfly-io/scopes/fhirfly-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fhirfly-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/fhirfly-io/lifecycle/fhirfly-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fhirfly-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fhirfly-io/errors/fhirfly-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fhirfly-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fhirfly-io/conformance/fhirfly-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fhirfly-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fhirfly-io/llms/fhirfly-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fhirfly-io-llms.txt
- group: build
  href: https://artifacts.apis.io/fhirfly-io/mcp/fhirfly-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/fhirfly-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fhirfly-io/mcp/fhirfly-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fhirfly-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fhirfly-io/well-known/fhirfly-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fhirfly-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/fhirfly-io/hosts/fhirfly-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fhirfly-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/fhirfly-io/integrations/fhirfly-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/fhirfly-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fhirfly-io/vendors/fhirfly-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fhirfly-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/fhirfly-io/packages/fhirfly-io-packages.yml
  title: ''
  type: SDKs
  url: packages/fhirfly-io-packages.yml
- group: build
  href: https://artifacts.apis.io/fhirfly-io/packages/fhirfly-io-packages.yml
  title: ''
  type: Packages
  url: packages/fhirfly-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/fhirfly-io/authentication/fhirfly-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fhirfly-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fhirfly-io/security/fhirfly-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fhirfly-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fhirfly.io/
- group: docs
  title: ''
  type: Documentation
  url: https://fhirfly.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://fhirfly.io/docs/sma/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://fhirfly.io/docs/getting-started/quickstart
- group: company
  title: ''
  type: Blog
  url: https://fhirfly.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://fhirfly.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fhirfly.io/docs/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fhirfly.io/docs/legal/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FHIRfly-io
- group: start
  title: ''
  type: SignUp
  url: https://fhirfly.io/dashboard
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://fhirfly.io/docs/legal/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://fhirfly.io/status
created: '2026-12-25'
description: FHIRfly (FHIRfly.io LLC) is a healthcare reference-data API for developers and AI agents. One API key gives structured lookups, full-text search, batch lookups and crosswalks across US and UK healthcare code systems - NPI providers, NDC, RxNorm, FDA drug labels, ICD-10, SNOMED CT, LOINC, CVX/MVX, HCC risk adjustment, OPCS-4, dm+d, NCCI/MUE/Physician Fee Schedule claims data, drug-drug interactions and State Medicaid Agency FHIR endpoint directories - with codes resolved to human-readable names and refreshed from primary sources. It also ships a hosted MCP server (OAuth or API key), a local npm MCP server, a Node.js terminology SDK and a SMART Health Links SDK and CLI.
image: https://fhirfly.io/og-image.png
json_schemas:
- name: DdiBatchResponse
  property_count: 3
  slug: fhirfly-io-ddi-batch-response
- name: DmdResponse
  property_count: 8
  slug: fhirfly-io-dmd-response
- name: HccResponse
  property_count: 3
  slug: fhirfly-io-hcc-response
- name: LoincResponse
  property_count: 11
  slug: fhirfly-io-loinc-response
- name: NdcResponse
  property_count: 10
  slug: fhirfly-io-ndc-response
- name: Opcs4Response
  property_count: 7
  slug: fhirfly-io-opcs4-response
jsonld:
- class_count: 30
  name: Fhirfly Io Context
  property_count: 100
  slug: fhirfly-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.fhirfly.io requiring OAuth; 62 tools listed.
  name: FHIRfly MCP Server
  slug: fhirfly-mcp-server
modified: '2026-12-25'
name: FHIRfly
nav: Providers
network: true
overview: 'FHIRfly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Claims API, Connectivity API, CVX API, and 15 more. Tagged areas include Company, Healthcare, Clinical Terminology, Drug Data, and Medical Coding.


  The FHIRfly catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FHIRfly''s developer surface includes CLI, sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, and 31 more developer resources.'
plans:
- name: FHIRfly Plans Pricing
  plan_count: 4
  slug: fhirfly-io-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 9
  name: FHIRfly Rate Limits
  slug: fhirfly-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: FHIRfly API Rules
  rule_count: 69
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 6
  slug: fhirfly-io-rules
scopes:
- name: FHIRfly Scopes
  scope_count: 57
  slug: fhirfly-io-scopes
  summary_line: 57 scopes
score:
  band: strong
  composite: 63.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.01
      facet: regulatory
      mean: 12.1
      score: 25.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.68
  coverage:
    artifact_dirs: 28
    catalog_earned: 83.2
    catalog_earned_first_party: 24.0
    catalog_gap: 31.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 81.3
    developer_ergonomics: 66.9
    discoverability: 75.0
    operational_transparency: 47.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 17
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: FHIRfly Authentication
  slug: fhirfly-io-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: FHIRfly Domain Security
  slug: fhirfly-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: claims-check
  slug: fhirfly-io-claims-check
  url: https://artifacts.apis.io/fhirfly-io/skills/fhirfly-io-claims-check.md
- name: diagnosis-coding
  slug: fhirfly-io-diagnosis-coding
  url: https://artifacts.apis.io/fhirfly-io/skills/fhirfly-io-diagnosis-coding.md
- name: drug-lookup
  slug: fhirfly-io-drug-lookup
  url: https://artifacts.apis.io/fhirfly-io/skills/fhirfly-io-drug-lookup.md
- name: provider-lookup
  slug: fhirfly-io-provider-lookup
  url: https://artifacts.apis.io/fhirfly-io/skills/fhirfly-io-provider-lookup.md
slug: fhirfly-io
tags:
- Company
- Healthcare
- Clinical Terminology
- Drug Data
- Medical Coding
- FHIR
- MCP
- Reference Data
website: https://fhirfly.io/
---
