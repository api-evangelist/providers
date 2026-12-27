---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: PatentRef Agentic Access
  operation_count: 121
  slug: patentref-io-agentic-access
  summary_line: 121 operations · 19 acting
api_count: 1
apis:
- description: patentref-mcp, PatentRef's MCP server with read-only tools for US patent claim trees, briefs, status records, search, similar patents, build facts, registry disclosures and patent office rules. Hosted
  name: PatentRef MCP Server
  slug: patentref-mcp
- baseURL: https://patentref.io
  baseurl_source: declared
  description: The assignees API from PatentRef, for assignees.
  name: PatentRef Assignees API
  slug: patentref-io-assignees-api
- baseURL: https://patentref.io
  baseurl_source: declared
  description: The attorneys API from PatentRef, for attorneys.
  name: PatentRef Attorneys API
  slug: patentref-io-attorneys-api
- baseURL: https://patentref.io
  baseurl_source: declared
  description: The cpc_classes API from PatentRef, for cpc_classes.
  name: PatentRef Cpc Classes API
  slug: patentref-io-cpc-classes-api
- baseURL: https://patentref.io
  baseurl_source: declared
  description: The cpc_groups API from PatentRef, for cpc_groups.
  name: PatentRef Cpc Groups API
  slug: patentref-io-cpc-groups-api
- baseURL: https://patentref.io
  baseurl_source: declared
  description: The cpc_subclasses API from PatentRef, for cpc_subclasses.
  name: PatentRef Cpc Subclasses API
  slug: patentref-io-cpc-subclasses-api
- baseURL: https://patentref.io
  baseurl_source: declared
  description: The Filing (PatentRef additions) API from PatentRef, for filing (patentref additions).
  name: PatentRef Filing (PatentRef additions) API
  slug: patentref-io-filing-patentref-additions-api
- baseURL: https://patentref.io
  baseurl_source: declared
  description: The foreign_citations API from PatentRef, for foreign_citations.
  name: PatentRef Foreign Citations API
  slug: patentref-io-foreign-citations-api
- baseURL: https://patentref.io
  baseurl_source: declared
  description: The g_brf_sum_texts API from PatentRef, for g_brf_sum_texts.
  name: PatentRef G Brf Sum Texts API
  slug: patentref-io-g-brf-sum-texts-api
- baseURL: https://patentref.io
  baseurl_source: declared
  description: The g_claims API from PatentRef, for g_claims.
  name: PatentRef G Claims API
  slug: patentref-io-g-claims-api
- baseURL: https://patentref.io
  baseurl_source: declared
  description: The g_detail_desc_texts API from PatentRef, for g_detail_desc_texts.
  name: PatentRef G Detail Desc Texts API
  slug: patentref-io-g-detail-desc-texts-api
- baseURL: https://patentref.io
  baseurl_source: declared
  description: The g_draw_desc_texts API from PatentRef, for g_draw_desc_texts.
  name: PatentRef G Draw Desc Texts API
  slug: patentref-io-g-draw-desc-texts-api
- baseURL: https://patentref.io
  baseurl_source: declared
  description: The inventors API from PatentRef, for inventors.
  name: PatentRef Inventors API
  slug: patentref-io-inventors-api
- baseURL: https://patentref.io
  baseurl_source: declared
  description: The ipcr API from PatentRef, for ipcr.
  name: PatentRef Ipcr API
  slug: patentref-io-ipcr-api
- baseURL: https://patentref.io
  baseurl_source: declared
  description: 'PatentRef additions: expiry and maintenance-fee status, nearest patents, the record page'
  name: PatentRef Lapse API
  slug: patentref-io-lapse-api
- baseURL: https://patentref.io
  baseurl_source: declared
  description: The locations API from PatentRef, for locations.
  name: PatentRef Locations API
  slug: patentref-io-locations-api
- baseURL: https://patentref.io
  baseurl_source: declared
  description: 'PatentRef additions: build facts, health, status, keys, usage'
  name: PatentRef Meta API
  slug: patentref-io-meta-api
- baseURL: https://patentref.io
  baseurl_source: declared
  description: The nber_categories API from PatentRef, for nber_categories.
  name: PatentRef Nber Categories API
  slug: patentref-io-nber-categories-api
- baseURL: https://patentref.io
  baseurl_source: declared
  description: The nber_subcategories API from PatentRef, for nber_subcategories.
  name: PatentRef Nber Subcategories API
  slug: patentref-io-nber-subcategories-api
- baseURL: https://patentref.io
  baseurl_source: declared
  description: The other_references API from PatentRef, for other_references.
  name: PatentRef Other References API
  slug: patentref-io-other-references-api
- baseURL: https://patentref.io
  baseurl_source: declared
  description: The patents API from PatentRef, for patents.
  name: PatentRef Patents API
  slug: patentref-io-patents-api
- baseURL: https://patentref.io
  baseurl_source: declared
  description: The pg_brf_sum_texts API from PatentRef, for pg_brf_sum_texts.
  name: PatentRef Pg Brf Sum Texts API
  slug: patentref-io-pg-brf-sum-texts-api
- baseURL: https://patentref.io
  baseurl_source: declared
  description: The pg_claims API from PatentRef, for pg_claims.
  name: PatentRef Pg Claims API
  slug: patentref-io-pg-claims-api
- baseURL: https://patentref.io
  baseurl_source: declared
  description: The pg_detail_desc_texts API from PatentRef, for pg_detail_desc_texts.
  name: PatentRef Pg Detail Desc Texts API
  slug: patentref-io-pg-detail-desc-texts-api
- baseURL: https://patentref.io
  baseurl_source: declared
  description: The pg_draw_desc_texts API from PatentRef, for pg_draw_desc_texts.
  name: PatentRef Pg Draw Desc Texts API
  slug: patentref-io-pg-draw-desc-texts-api
- baseURL: https://patentref.io
  baseurl_source: declared
  description: The publications API from PatentRef, for publications.
  name: PatentRef Publications API
  slug: patentref-io-publications-api
- baseURL: https://patentref.io
  baseurl_source: declared
  description: The rel_app_texts API from PatentRef, for rel_app_texts.
  name: PatentRef Rel App Texts API
  slug: patentref-io-rel-app-texts-api
- baseURL: https://patentref.io
  baseurl_source: declared
  description: 'PatentRef additions: office rules, fees and windows with their citations'
  name: PatentRef Rules API
  slug: patentref-io-rules-api
- baseURL: https://patentref.io
  baseurl_source: declared
  description: 'PatentRef additions: claim trees, briefs, claim counts, the triage table and S1-D (experimental), every part located in the published text'
  name: PatentRef Structure API
  slug: patentref-io-structure-api
- baseURL: https://patentref.io
  baseurl_source: declared
  description: The us_application_citations API from PatentRef, for us_application_citations.
  name: PatentRef Us Application Citations API
  slug: patentref-io-us-application-citations-api
- baseURL: https://patentref.io
  baseurl_source: declared
  description: The us_patent_citations API from PatentRef, for us_patent_citations.
  name: PatentRef Us Patent Citations API
  slug: patentref-io-us-patent-citations-api
- baseURL: https://patentref.io
  baseurl_source: declared
  description: The uspc_mainclasses API from PatentRef, for uspc_mainclasses.
  name: PatentRef Uspc Mainclasses API
  slug: patentref-io-uspc-mainclasses-api
- baseURL: https://patentref.io
  baseurl_source: declared
  description: The uspc_subclasses API from PatentRef, for uspc_subclasses.
  name: PatentRef Uspc Subclasses API
  slug: patentref-io-uspc-subclasses-api
- baseURL: https://patentref.io
  baseurl_source: declared
  description: The wipo API from PatentRef, for wipo.
  name: PatentRef Wipo API
  slug: patentref-io-wipo-api
artifact_total: 49
common:
- group: agent
  href: https://artifacts.apis.io/patentref-io/agentic-access/patentref-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/patentref-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/patentref-io/rate-limits/patentref-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/patentref-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/patentref-io/plans/patentref-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/patentref-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/patentref-io/rules/patentref-io-rules.yml
  title: ''
  type: Spectral
  url: rules/patentref-io-rules.yml
- group: design
  href: https://artifacts.apis.io/patentref-io/json-ld/patentref-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/patentref-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/patentref-io/vocabulary/patentref-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/patentref-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/patentref-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/patentref-io/data-model/patentref-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/patentref-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/patentref-io/changelog/patentref-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/patentref-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/patentref-io/conventions/patentref-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/patentref-io-conventions.yml
- group: operate
  href: https://artifacts.apis.io/patentref-io/lifecycle/patentref-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/patentref-io-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://patentref.io/api/v1/meta/status/
- group: design
  href: https://artifacts.apis.io/patentref-io/lifecycle/patentref-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/patentref-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/patentref-io/errors/patentref-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/patentref-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/patentref-io/conformance/patentref-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/patentref-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/patentref-io/overlays/patentref-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/patentref-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/patentref-io/llms/patentref-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/patentref-io-llms.txt
- group: build
  href: https://artifacts.apis.io/patentref-io/mcp/patentref-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/patentref-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/patentref-io/mcp/patentref-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/patentref-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/patentref-io/hosts/patentref-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/patentref-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/patentref-io/integrations/patentref-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/patentref-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/patentref-io/packages/patentref-io-packages.yml
  title: ''
  type: SDKs
  url: packages/patentref-io-packages.yml
- group: build
  href: https://artifacts.apis.io/patentref-io/packages/patentref-io-packages.yml
  title: ''
  type: Packages
  url: packages/patentref-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/patentref-io/authentication/patentref-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/patentref-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/patentref-io/security/patentref-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/patentref-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://patentref.io/
- group: docs
  title: ''
  type: Documentation
  url: https://patentref.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://patentref.io/docs/quickstart.html
- group: docs
  title: ''
  type: APIReference
  url: https://patentref.io/docs/endpoints
- group: start
  title: ''
  type: SignUp
  url: https://patentref.io/api/v1/meta/signup/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://patentref.io/docs/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://patentref.io/docs/legal/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/patentref
- group: operate
  title: ''
  type: Support
  url: mailto:hello@patentref.io
- group: operate
  title: ''
  type: ChangeLog
  url: https://patentref.io/changes.txt
- group: build
  title: ''
  type: Examples
  url: https://patentref.io/docs/examples.html
- group: other
  title: ''
  type: Playground
  url: https://patentref.io/try/
- group: commercial
  title: ''
  type: License
  url: https://patentref.io/LICENSES.md
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://patentref.io/docs/legal/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://patentref.io/docs/legal/processors
- group: other
  title: ''
  type: DataResidency
  url: https://patentref.io/docs/legal/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://patentref.io/docs/legal/privacy
created: '2026-12-25'
description: PatentRef is an independent, hosted, PatentsView-compatible API for US patents granted from 1976 on, served from its own snapshot of USPTO PatentsView bulk data after the USPTO PatentSearch API was paused in March 2026. It keeps the PatentSearch v1 paths, q/f/s/o query grammar, response shapes and error codes so existing clients switch by changing the base URL and adding a key, and adds claim trees, patent briefs, expiry and maintenance-fee status records, similar-patent search, patent office rules data and an MCP server (hosted at patentref.io/mcp and on PyPI) for agents. Free beta keys; data under CC BY 4.0.
image: https://patentref.io/og/site.png
json_schemas:
- name: check_patent_status
  property_count: 15
  slug: patentref-io-check-patent-status
- name: Meta
  property_count: 23
  slug: patentref-io-meta
- name: PatentBrief
  property_count: 18
  slug: patentref-io-patent-brief
- name: PatentFields
  property_count: 0
  slug: patentref-io-patent-fields
- name: SimilarStructuredResponse
  property_count: 15
  slug: patentref-io-similar-structured-response
- name: TriageTable
  property_count: 16
  slug: patentref-io-triage-table
jsonld:
- class_count: 107
  name: Patentref Io Context
  property_count: 514
  slug: patentref-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at patentref.io requiring an API key; 19 tools listed.
  name: PatentRef MCP server
  slug: patentref-mcp
modified: '2026-12-25'
name: PatentRef
nav: Providers
network: true
overview: 'PatentRef publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including Assignees API, Attorneys API, Cpc Classes API, and 31 more. Tagged areas include Company, Patents, Intellectual Property, USPTO, and PatentsView.


  The PatentRef catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PatentRef''s developer surface includes changelog, authentication, documentation, getting-started guide, API reference, signup flow, support, and 35 more developer resources.'
plans:
- name: PatentRef Plans Pricing
  plan_count: 1
  slug: patentref-io-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 3
  name: PatentRef Rate Limits
  slug: patentref-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: PatentRef API Rules
  rule_count: 69
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 18
  slug: patentref-io-rules
score:
  band: exemplar
  composite: 68.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.36
      facet: regulatory
      mean: 13.3
      score: 35.7
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 62.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.81
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 84.8
    developer_ergonomics: 65.1
    discoverability: 75.0
    operational_transparency: 69.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 33
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: PatentRef Authentication
  slug: patentref-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: PatentRef Domain Security
  slug: patentref-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: patentref-patent-data
  slug: patentref-io-patent-data
  url: https://artifacts.apis.io/patentref-io/skills/patentref-io-patent-data.md
slug: patentref-io
tags:
- Company
- Patents
- Intellectual Property
- USPTO
- PatentsView
- Legal Data
- MCP
- Open Data
website: https://patentref.io/
---
