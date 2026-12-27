---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://data.reversinglabs.com
  baseurl_source: declared
  description: ReversingLabs API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-20); not the provider's own document.
  name: ReversingLabs API
  slug: reversinglabs-api
- baseURL_template: https://{portalUrl}/api/public/v1
  baseurl_source: spec_template
  description: ReversingLabs Spectra Assure Portal is a SaaS solution for comprehensive and collaborative software development management.
  name: ReversingLabs Spectra Assure Portal Public Api API
  slug: reversinglabs-spectra-assure-portal-public-api-api
artifact_total: 19
common:
- group: design
  href: https://artifacts.apis.io/reversinglabs/rules/reversinglabs-rules.yml
  title: ''
  type: Spectral
  url: rules/reversinglabs-rules.yml
- group: design
  href: https://artifacts.apis.io/reversinglabs/json-ld/reversinglabs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/reversinglabs-context.jsonld
- group: design
  href: https://artifacts.apis.io/reversinglabs/vocabulary/reversinglabs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/reversinglabs-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/reversinglabs/data-model/reversinglabs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reversinglabs-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.reversinglabs.com/
- group: auth
  href: https://artifacts.apis.io/reversinglabs/authentication/reversinglabs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reversinglabs-authentication.yml
- group: design
  href: https://artifacts.apis.io/reversinglabs/conformance/reversinglabs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reversinglabs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/reversinglabs/llms/reversinglabs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reversinglabs-llms.txt
- group: agent
  href: https://artifacts.apis.io/reversinglabs/well-known/reversinglabs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reversinglabs-well-known.yml
- group: other
  href: https://artifacts.apis.io/reversinglabs/hosts/reversinglabs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/reversinglabs-hosts.yml
- group: other
  href: https://artifacts.apis.io/reversinglabs/vendors/reversinglabs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/reversinglabs-vendors.yml
- group: build
  href: https://artifacts.apis.io/reversinglabs/packages/reversinglabs-packages.yml
  title: ''
  type: SDKs
  url: packages/reversinglabs-packages.yml
- group: build
  href: https://artifacts.apis.io/reversinglabs/packages/reversinglabs-packages.yml
  title: ''
  type: Packages
  url: packages/reversinglabs-packages.yml
- group: operate
  href: https://support.reversinglabs.com/hc/en-us
  title: ''
  type: Support
  url: https://support.reversinglabs.com/hc/en-us?_gl=1*1vm39n8*_gcl_au*MTUzMjk2NzIwMy4xNzQzNjI0Nzg1*_ga*MTY4MjYzNTI5OC4xNzA3MjM4MTY2*_ga_JVM9Z1XQPL*MTc0NjQ1Nzk4Mi4xNDguMS4xNzQ2NDU5Mzk3LjU4LjAuMTE1MTAwMzUy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.reversinglabs.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.reversinglabs.com/SpectraAnalyze/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.reversinglabs.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/reversinglabs
- group: auth
  href: https://artifacts.apis.io/reversinglabs/security/reversinglabs-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/reversinglabs-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/reversinglabs/security/reversinglabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reversinglabs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.reversinglabs.com/
created: '2026-12-20'
description: ReversingLabs provides software supply chain security and threat intelligence solutions, offering deep risk insights into binaries and packages. Their platform deconstructs software artifacts quickly, delivering actionable intelligence for secure software onboarding, release, and ongoing protection. With a suite of products like Spectra Assure, Spectra Detect, and Spectra Core, they help organizations verify, analyze, and protect software throughout its lifecycle, serving sectors such as finance, healthcare, and critical infrastructure.
image: https://www.reversinglabs.com/api/media/file/2400x380%20-%20Landing%20Page%20background-2-2400x380.jpg
json_schemas:
- name: ExportJob
  property_count: 8
  slug: reversinglabs-export-job
- name: ExternalCatalogDocument
  property_count: 2
  slug: reversinglabs-external-catalog-document
- name: FilestreamFile
  property_count: 8
  slug: reversinglabs-filestream-file
- name: GetApiGroupByRha1V1QueryRha1TypeHashvalueResponse
  property_count: 20
  slug: reversinglabs-get-api-group-by-rha1-v1-query-rha1-type-hashvalue-response
- name: GetApiV1AppliancesResponse
  property_count: 24
  slug: reversinglabs-get-api-v1-appliances-response
- name: GetSrvTiscaleV1StatsResponse
  property_count: 28
  slug: reversinglabs-get-srv-tiscale-v1-stats-response
- name: OrganizationUsage
  property_count: 12
  slug: reversinglabs-organization-usage
- name: PostApiCustomerUsageV1ManagementLimitsResponse
  property_count: 8
  slug: reversinglabs-post-api-customer-usage-v1-management-limits-response
- name: PostApiV1ConfigDirectoryRequest
  property_count: 15
  slug: reversinglabs-post-api-v1-config-directory-request
- name: PostApiV1TiscaleHubGroupCreateRequest
  property_count: 13
  slug: reversinglabs-post-api-v1-tiscale-hub-group-create-request
- name: ProfileExport
  property_count: 1
  slug: reversinglabs-profile-export
- name: SoftwareLicense
  property_count: 0
  slug: reversinglabs-software-license
jsonld:
- class_count: 120
  name: Reversinglabs Context
  property_count: 187
  slug: reversinglabs-context
layout: provider
modified: '2026-12-20'
name: ReversingLabs
nav: Providers
network: true
overview: 'ReversingLabs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Spectra Assure Portal Public Api API, and 1 more. Tagged areas include Software Supply Chain Security, Threat Intelligence, Malware Analysis, and Cloud Security.


  The ReversingLabs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ReversingLabs'' developer surface includes authentication, support, getting-started guide, documentation, and 17 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: ReversingLabs API Rules
  rule_count: 47
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 2
  slug: reversinglabs-rules
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 29.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.48
  coverage:
    artifact_dirs: 18
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 30.3
    developer_ergonomics: 44.2
    discoverability: 55.4
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: ReversingLabs Authentication
  slug: reversinglabs-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ReversingLabs Domain Security
  slug: reversinglabs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: ReversingLabs Trust Center
  slug: reversinglabs-trust-center
  summary_line: SOC 2
slug: reversinglabs
tags:
- Software Supply Chain Security
- Threat Intelligence
- Malware Analysis
- Cloud Security
website: https://www.reversinglabs.com/
---
