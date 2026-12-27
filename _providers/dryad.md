---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Dryad Agentic Access
  operation_count: 25
  slug: dryad-agentic-access
  summary_line: 25 operations · 9 acting
api_count: 2
apis:
- baseURL: https://datadryad.org/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Dataset operations
  name: Dryad Datasets API
  slug: dryad-datasets-api
- baseURL: https://datadryad.org/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Operations on individual files of a dataset
  name: Dryad Files API
  slug: dryad-files-api
- baseURL: https://datadryad.org/api/v2
  baseurl_source: declared
  description: Internal APIs not of general interest to the public
  name: Dryad Internal API
  slug: dryad-internal-api
- baseURL: https://datadryad.org/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Reports on content in Dryad
  name: Dryad Reports API
  slug: dryad-reports-api
- baseURL: https://datadryad.org/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Root-level API calls
  name: Dryad Root API
  slug: dryad-root-api
- baseURL: https://datadryad.org/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Searching datasets
  name: Dryad Search API
  slug: dryad-search-api
- baseURL: https://datadryad.org/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Operations on individual versions of a dataset
  name: Dryad Versions API
  slug: dryad-versions-api
artifact_total: 76
collections:
- collection_type: open
  name: Dryad datasets API
  slug: open-dryad-datasets-api
- collection_type: open
  name: Dryad datasets files API
  slug: open-dryad-files-api
- collection_type: open
  name: Dryad datasets internal API
  slug: open-dryad-internal-api
- collection_type: open
  name: Dryad datasets reports API
  slug: open-dryad-reports-api
- collection_type: open
  name: Dryad datasets root API
  slug: open-dryad-root-api
- collection_type: open
  name: Dryad datasets search API
  slug: open-dryad-search-api
- collection_type: open
  name: Dryad datasets versions API
  slug: open-dryad-versions-api
common:
- group: design
  href: https://artifacts.apis.io/dryad/rules/dryad-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/dryad-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/dryad/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dryad/data-model/dryad-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dryad-data-model.yml
- group: start
  href: https://artifacts.apis.io/dryad/sandbox/dryad-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/dryad-sandbox.yml
- group: design
  href: https://artifacts.apis.io/dryad/errors/dryad-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dryad-problem-types.yml
- group: other
  href: https://artifacts.apis.io/dryad/hosts/dryad-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dryad-hosts.yml
- group: build
  href: https://artifacts.apis.io/dryad/integrations/dryad-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/dryad-integration-edges.yml
- group: operate
  title: ''
  type: Support
  url: https://datadryad.org/help
- group: start
  title: ''
  type: Sandbox
  url: https://sandbox.datadryad.org/sandbox
- group: docs
  title: ''
  type: Documentation
  url: https://dev.datadryad.org/
- group: commercial
  href: https://artifacts.apis.io/dryad/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/dryad/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dryad/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.datadryad.org/
- group: other
  href: https://artifacts.apis.io/dryad/capabilities/dryad-capability-edges.yml
  title: Dryad Business Capability Map
  type: X-CapabilityMap
  url: capabilities/dryad-capability-edges.yml
- group: operate
  title: ''
  type: Releases
  url: https://github.com/datadryad/dryad-app/releases
- group: commercial
  title: MIT
  type: License
  url: https://github.com/datadryad/dryad-app/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/dryad/agentic-access/dryad-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dryad-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dryad/security/dryad-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dryad-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dryad/authentication/dryad-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dryad-authentication.yml
- group: auth
  title: ''
  type: Authentication
  url: https://github.com/datadryad/dryad-app/blob/main/documentation/apis/api_accounts.md
- group: commercial
  title: ''
  type: TermsOfService
  url: https://datadryad.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://datadryad.org/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://datadryad.org/help/requirements/costs
- group: operate
  title: ''
  type: Contact
  url: https://datadryad.org/contact
- group: company
  title: ''
  type: Blog
  url: https://blog.datadryad.org
- group: build
  title: ''
  type: GitHub
  url: https://github.com/datadryad
- group: start
  title: ''
  type: Signup
  url: https://datadryad.org/account
- group: company
  title: ''
  type: InstitutionalPartners
  url: https://datadryad.org/institutions
- group: company
  title: ''
  type: PublisherPartners
  url: https://datadryad.org/publishers
- group: commercial
  href: https://artifacts.apis.io/dryad/terms/dryad-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dryad-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dryad/privacy/dryad-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dryad-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dryad/eligibility/dryad-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dryad-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/dryad/data-license/dryad-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dryad-data-license.yml
coverage:
  checked: '2026-12-21'
  detail: Homepage provides no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://datadryad.org
  reason: no-machine-readable-spec
  state: unreadable
description: Dryad is a nonprofit open data publishing platform and repository that enables researchers to publish, preserve, and access research datasets. It provides a REST API for submitting, updating, and retrieving datasets associated with peer-reviewed publications in biology, ecology, and related disciplines.
examples:
- key_count: 1
  name: Delete Files Id Response 403
  slug: delete-files-id-response-403
- key_count: 1
  name: Get Reports Name Response 404
  slug: get-reports-name-response-404
- key_count: 1
  name: Get Reports Name Response 500
  slug: get-reports-name-response-500
- key_count: 1
  name: Get Search Response 400
  slug: get-search-response-400
- key_count: 1
  name: Get Versions Id Download Response 404
  slug: get-versions-id-download-response-404
- key_count: 1
  name: Patch Datasets Doi Response 403
  slug: patch-datasets-doi-response-403
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://datadryad.org/images/logo.png
json_schemas:
- name: Error
  property_count: 1
  slug: Error
- name: Admin Values
  property_count: 11
  slug: admin_values
- name: Author
  property_count: 9
  slug: author
- name: Dataset
  property_count: 6
  slug: dataset
- name: Dataset Links
  property_count: 1
  slug: dataset_links
- name: Dataset Submission
  property_count: 3
  slug: dataset_submission
- name: Datasets
  property_count: 0
  slug: datasets
- name: Dc Metadata
  property_count: 11
  slug: dc_metadata
- name: Embargo
  property_count: 1
  slug: embargo
- name: Embedded Datasets
  property_count: 1
  slug: embedded_datasets
- name: Embedded Files
  property_count: 1
  slug: embedded_files
- name: Embedded Versions
  property_count: 1
  slug: embedded_versions
- name: File
  property_count: 7
  slug: file
- name: File Links
  property_count: 1
  slug: file_links
- name: Files
  property_count: 0
  slug: files
- name: Funder
  property_count: 6
  slug: funder
- name: Geolocation
  property_count: 3
  slug: geolocation
- name: Geolocationbox
  property_count: 4
  slug: geolocationBox
- name: Geolocationpoint
  property_count: 2
  slug: geolocationPoint
- name: Hal Curie
  property_count: 3
  slug: hal_curie
- name: Hal Dataset Links
  property_count: 4
  slug: hal_dataset_links
- name: Hal File Links
  property_count: 5
  slug: hal_file_links
- name: Hal Link
  property_count: 1
  slug: hal_link
- name: Hal Links
  property_count: 2
  slug: hal_links
- name: Hal Page Links
  property_count: 4
  slug: hal_page_links
- name: Hal Paged Response
  property_count: 1
  slug: hal_paged_response
- name: Hal Self Link
  property_count: 1
  slug: hal_self_link
- name: Hal Version Links
  property_count: 4
  slug: hal_version_links
- name: Paging Counts
  property_count: 2
  slug: paging_counts
- name: Processor Result
  property_count: 9
  slug: processor_result
- name: Processor Results
  property_count: 0
  slug: processor_results
- name: Relatedwork
  property_count: 3
  slug: relatedWork
- name: Related Type
  property_count: 1
  slug: related_type
- name: Reports
  property_count: 1
  slug: reports
- name: Root
  property_count: 1
  slug: root
- name: Root Links
  property_count: 4
  slug: root_links
- name: Simple Author
  property_count: 4
  slug: simple_author
- name: Simple Version
  property_count: 0
  slug: simple_version
- name: Tenant
  property_count: 5
  slug: tenant
- name: Url
  property_count: 1
  slug: url
- name: Url Json
  property_count: 1
  slug: url_json
- name: Version
  property_count: 7
  slug: version
- name: Version Links
  property_count: 1
  slug: version_links
- name: Versions
  property_count: 0
  slug: versions
jsonld:
- class_count: 29
  name: Api Context
  property_count: 7
  slug: api
- class_count: 29
  name: context Context
  property_count: 7
  slug: context
layout: provider
modified: '2026-06-13'
name: Dryad
nav: Providers
network: true
overview: 'Dryad publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Datasets API, Files API, Internal API, and 4 more. Tagged areas include Research Data, Open Science, Research Repository, Datasets, and Biology.


  The Dryad catalog on APIs.io includes 2 JSON-LD contexts and 1 Spectral governance ruleset.


  Dryad''s developer surface includes sandbox, support, documentation, authentication, pricing, engineering blog, GitHub presence, and 27 more developer resources.'
plans:
- name: Plans
  plan_count: 4
  slug: plans
random_paper: 12
rate_limits:
- limit_count: 5
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Dryad — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: dryad-jsonschema-spectral-rules
score:
  band: developing
  composite: 47.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: base
      contribution: -2.37
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 48.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.65
  coverage:
    artifact_dirs: 38
    catalog_earned: 64.2
    catalog_earned_first_party: 0.0
    catalog_gap: 50.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.0
  facets:
    access_clarity: 55.3
    contract_governance: 23.5
    contract_quality: 73.8
    developer_ergonomics: 32.0
    discoverability: 66.1
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 25.0
  previous_composite: 44.6
  provenance:
    agentic_access: derived
    conformance: unknown
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 85.7
      total: 7
    mcp: unknown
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
    score: 11.1
screenshot: https://apis.io/screenshots/dryad/dryad-2026-06-20T180256.png
security:
- kind: authentication
  name: Dryad Authentication
  slug: dryad-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Dryad Domain Security
  slug: dryad-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: dryad-create-and-retrieve-dataset
  slug: dryad-create-and-retrieve-dataset
  url: https://artifacts.apis.io/dryad/skills/dryad-create-and-retrieve-dataset.md
- name: dryad-create-and-retrieve-processor-results
  slug: dryad-create-and-retrieve-processor-results
  url: https://artifacts.apis.io/dryad/skills/dryad-create-and-retrieve-processor-results.md
- name: dryad-upload-and-download-file
  slug: dryad-upload-and-download-file
  url: https://artifacts.apis.io/dryad/skills/dryad-upload-and-download-file.md
slug: dryad
tags:
- Research Data
- Open Science
- Research Repository
- Datasets
- Biology
- Ecology
- Open Access
website: https://www.datadryad.org/
---
