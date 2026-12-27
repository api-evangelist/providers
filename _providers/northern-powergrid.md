---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Northern Powergrid Agentic Access
  operation_count: 32
  slug: northern-powergrid-agentic-access
  summary_line: 32 operations
api_count: 2
apis:
- description: The original Opendatasoft Search API, still live on the portal and still carrying its own interactive console. Confirmed anonymously on 2026-07-27 — GET /api/datasets/1.0/search/?rows=1 returned nhits
  name: Northern Powergrid Open Data Search API v1
  slug: northern-powergrid-open-data-search-api-v1
- baseURL: https://northernpowergrid.opendatasoft.com/api/explore/v2.1
  baseurl_source: declared
  conformant_ops: 0
  description: API to enumerate datasets
  name: Northern Powergrid Catalog API
  phrasing_intents:
  - id: getDatasets
    intent: Search the data catalog
    question: What datasets are available in the Northern Power Grid data catalog?
  - id: listExportFormats
    intent: List catalog export formats
    question: Which export formats can I download the catalog in?
  - id: exportDatasets
    intent: Export the catalog in a format
    question: How do I export the whole catalog as CSV or JSON?
  - id: exportCatalogCSV
    intent: Export the catalog as CSV
    question: Can I export the catalog as a CSV file?
  - id: exportCatalogDCAT
    intent: Export the catalog as DCAT RDF/XML
    question: How do I export the catalog as a DCAT-compliant RDF/XML file?
  - id: getDatasetsFacets
    intent: List facet values for the catalog
    question: Which values can I filter the catalog datasets by?
  - id: getDataset
    intent: Get a catalog dataset's endpoints
    question: What endpoints does a specific dataset expose?
  phrasing_ops: 7
  slug: northern-powergrid-catalog-api
- baseURL: https://northernpowergrid.opendatasoft.com/api/explore/v2.1
  baseurl_source: declared
  conformant_ops: 1
  description: API to work on records
  name: Northern Powergrid Dataset API
  phrasing_intents:
  - id: getRecords
    intent: Query records in a dataset
    question: How do I query a large dataset by a WHERE condition?
  - id: listDatasetExportFormats
    intent: List export formats for a dataset
    question: Which export formats are available for a dataset?
  - id: exportRecords
    intent: Export a dataset in a given format
    question: How do I export a whole dataset to CSV or Excel?
  - id: exportRecordsCSV
    intent: Export a dataset as CSV
    question: How do I export a dataset as a CSV file?
  - id: exportRecordsParquet
    intent: Export a dataset as Parquet
    question: How do I export a dataset as a Parquet file?
  - id: exportRecordsGPX
    intent: Export a dataset as GPX
    question: How do I export a dataset as a GPX file for GPS tracks?
  - id: getRecordsFacets
    intent: List facet values for a dataset
    question: What values exist for a field in a dataset, like city or year?
  - id: getDatasetAttachments
    intent: List attachments on a dataset
    question: What attachments are available on a dataset?
  phrasing_ops: 9
  slug: northern-powergrid-dataset-api
artifact_total: 15
collections:
- collection_type: open
  name: Explore API
  slug: open-northern-powergrid-open-data-explore-api-v2-0
- collection_type: open
  name: Explore API
  slug: open-northern-powergrid-open-data-explore-api-v2-1
common:
- group: other
  href: https://artifacts.apis.io/northern-powergrid/capabilities/northern-powergrid-capability-edges.yml
  title: Northern Powergrid Business Capability Map
  type: CapabilityMap
  url: capabilities/northern-powergrid-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/northern-powergrid/overlays/northern-powergrid-open-data-explore-api-v2-1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/northern-powergrid-open-data-explore-api-v2-1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/northern-powergrid/overlays/northern-powergrid-open-data-explore-api-v2-0-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/northern-powergrid-open-data-explore-api-v2-0-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/northern-powergrid/agentic-access/northern-powergrid-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/northern-powergrid-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/northern-powergrid/security/northern-powergrid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/northern-powergrid-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/northern-powergrid/authentication/northern-powergrid-authentication.yml
  title: ''
  type: Authentication
  url: authentication/northern-powergrid-authentication.yml
- group: auth
  href: https://artifacts.apis.io/northern-powergrid/scopes/northern-powergrid-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/northern-powergrid-scopes.yml
- group: design
  href: https://artifacts.apis.io/northern-powergrid/conventions/northern-powergrid-conventions.yml
  title: ''
  type: Conventions
  url: conventions/northern-powergrid-conventions.yml
- group: design
  href: https://artifacts.apis.io/northern-powergrid/conventions/northern-powergrid-conventions.yml
  title: All operations idempotent (read-only, GET-only API)
  type: Idempotency
  url: conventions/northern-powergrid-conventions.yml
- group: design
  href: https://artifacts.apis.io/northern-powergrid/errors/northern-powergrid-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/northern-powergrid-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/northern-powergrid/rate-limits/northern-powergrid-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/northern-powergrid-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/northern-powergrid/lifecycle/northern-powergrid-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/northern-powergrid-lifecycle.yml
- group: operate
  title: Versioning and deprecation policy (ODS-Explore-API-Deprecation header)
  type: Deprecation
  url: https://help.huwise.com/apis/ods-explore-v2/#section/Versioning
- group: operate
  href: https://artifacts.apis.io/northern-powergrid/changelog/northern-powergrid-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/northern-powergrid-changelog.yml
- group: design
  href: https://artifacts.apis.io/northern-powergrid/conformance/northern-powergrid-conformance.yml
  title: ''
  type: Conformance
  url: conformance/northern-powergrid-conformance.yml
- group: design
  href: https://artifacts.apis.io/northern-powergrid/data-model/northern-powergrid-data-model.yml
  title: ''
  type: DataModel
  url: data-model/northern-powergrid-data-model.yml
- group: build
  href: https://artifacts.apis.io/northern-powergrid/examples/northern-powergrid-examples.yml
  title: ''
  type: Examples
  url: examples/northern-powergrid-examples.yml
- group: start
  href: https://artifacts.apis.io/northern-powergrid/sandbox/northern-powergrid-sandbox.yml
  title: Interactive API console and public example portal
  type: Sandbox
  url: sandbox/northern-powergrid-sandbox.yml
- group: build
  href: https://artifacts.apis.io/northern-powergrid/packages/northern-powergrid-packages.yml
  title: ''
  type: Packages
  url: packages/northern-powergrid-packages.yml
- group: build
  href: https://artifacts.apis.io/northern-powergrid/packages/northern-powergrid-packages.yml
  title: '@opendatasoft/api-client — platform client for the Explore API v2.1'
  type: SDKs
  url: packages/northern-powergrid-packages.yml
- group: design
  href: https://artifacts.apis.io/northern-powergrid/components/northern-powergrid-components.yml
  title: ''
  type: Components
  url: components/northern-powergrid-components.yml
- group: agent
  href: https://artifacts.apis.io/northern-powergrid/mcp/northern-powergrid-mcp.yml
  title: Candidate MCP tool set derived from the OpenAPI (no server published)
  type: X-MCPServerCandidate
  url: mcp/northern-powergrid-mcp.yml
- group: build
  href: https://artifacts.apis.io/northern-powergrid/mcp/northern-powergrid-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/northern-powergrid-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/northern-powergrid/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/northern-powergrid/llms/northern-powergrid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/northern-powergrid-llms.txt
- group: agent
  href: https://artifacts.apis.io/northern-powergrid/well-known/northern-powergrid-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/northern-powergrid-well-known.yml
- group: auth
  href: https://artifacts.apis.io/northern-powergrid/well-known/northern-powergrid-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/northern-powergrid-security.txt
- group: auth
  href: https://artifacts.apis.io/northern-powergrid/security/northern-powergrid-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/northern-powergrid-vulnerability-disclosure.yml
- group: auth
  title: security.txt (RFC 9116) on the open data portal host
  type: Security
  url: https://northernpowergrid.opendatasoft.com/.well-known/security.txt
- group: docs
  title: ''
  type: APIReference
  url: https://help.huwise.com/apis/ods-explore-v2/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.huwise.com/apis/ods-explore-v2/#section/Getting-Started
- group: operate
  title: ''
  type: Support
  url: https://northernpowergrid.opendatasoft.com/pages/contactform/
- group: start
  title: ''
  type: SignUp
  url: https://northernpowergrid.opendatasoft.com/signup/
- group: start
  title: ''
  type: Login
  url: https://northernpowergrid.opendatasoft.com/account/login/
- group: operate
  title: Open data portal Data Roadmap
  type: Roadmap
  url: https://northernpowergrid.opendatasoft.com/explore/dataset/data-roadmap/information/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.northernpowergrid.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.northernpowergrid.com/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://www.northernpowergrid.com/
- group: start
  title: ''
  type: Portal
  url: https://northernpowergrid.opendatasoft.com/
- group: docs
  title: ''
  type: Documentation
  url: https://northernpowergrid.opendatasoft.com/pages/tutorial_page/
- group: start
  title: ''
  type: APIConsole
  url: https://northernpowergrid.opendatasoft.com/api-console/explore/v2.1/
- group: commercial
  title: ''
  type: License
  url: https://northernpowergrid.opendatasoft.com/p/opendatalicence/
- group: other
  title: ''
  type: Explore
  url: https://northernpowergrid.opendatasoft.com/explore/
- group: other
  title: ''
  type: Map
  url: https://northernpowergrid.opendatasoft.com/map/
- group: other
  title: ''
  type: Dashboards
  url: https://northernpowergrid.opendatasoft.com/pages/portal_dashboards/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/northernpowergrid
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/northern-powergrid/
- group: other
  title: ''
  type: ParentCompany
  url: https://www.brkenergy.com/our-businesses/northern-powergrid
created: '2026-07-27'
description: 'Northern Powergrid is the electricity distribution network operator (DNO) for the North East of England, Yorkshire and northern Lincolnshire, owning and running the poles, wires, substations and low-voltage network that deliver power to 4 million homes and businesses across roughly 10,000 square miles. It is a Berkshire Hathaway Energy company and it does not sell electricity — it moves it, so it holds no retail customer accounts and no billing relationship. Its API posture reflects that split exactly: the market and network side is genuinely open, with a live Opendatasoft-hosted open data portal publishing 102 datasets under the Northern Powergrid Open Data Licence v1.0 and a fully documented Explore REST API that answers anonymously at 5,000 requests a day, including live power cut incidents, operational metering, embedded capacity registers, network capacity headroom and aggregated smart meter consumption; the consumer side is empty, because Britain has no energy consumer
  data right equivalent to the Australian Consumer Data Right and a DNO would not be the obligated party if it did. The open data programme exists because Ofgem''s Data Best Practice Guidance is a licence condition under the RIIO-ED2 price control, and unlike many mandates in this sector it is visibly implemented rather than merely claimed. Roughly 44 of the 102 datasets are metadata-visible but records-gated to anonymous callers and require a free self-serve portal registration to read.'
image: https://s3-eu-central-1.amazonaws.com/aws-ec2-eu-central-1-opendatasoft-staticfileset/northernpowergrid/logo?tstamp=1668505636764573
layout: provider
modified: '2026-07-27'
name: Northern Powergrid
nav: Providers
network: true
overview: 'Northern Powergrid publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Catalog API, Dataset API, and 1 more. Tagged areas include Energy, United Kingdom, Utilities, Electricity, and Grid.


  The Northern Powergrid catalog on APIs.io includes 1 Spectral governance ruleset.


  Northern Powergrid''s developer surface includes authentication, changelog, code examples, sandbox, API reference, getting-started guide, support, and 41 more developer resources.'
random_paper: 24
rate_limits:
- limit_count: 1
  name: Northern Powergrid Rate Limits
  slug: northern-powergrid-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Northern Powergrid API Rules
  rule_count: 57
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 2
  slug: northern-powergrid-rules
scopes:
- name: Northern Powergrid Scopes
  scope_count: 1
  slug: northern-powergrid-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 56.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.39
      facet: regulatory
      mean: 13.2
      score: 35.8
      weight: 0.15
    base: 52.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.97
  coverage:
    artifact_dirs: 33
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 66.7
    developer_ergonomics: 69.2
    discoverability: 66.1
    operational_transparency: 59.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 56.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 35.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/northern-powergrid/northern-powergrid-2026-08-07T185523.png
security:
- kind: authentication
  name: Northern Powergrid Authentication
  slug: northern-powergrid-authentication
  summary_line: none/apiKey/oauth2 · 4 schemes
- kind: domain-security
  name: Northern Powergrid Domain Security
  slug: northern-powergrid-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Northern Powergrid Vulnerability Disclosure
  slug: northern-powergrid-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 3
skills:
- name: Bulk export Northern Powergrid datasets and federate the catalogue
  slug: northern-powergrid-bulk-export-and-federate
  url: https://artifacts.apis.io/northern-powergrid/skills/northern-powergrid-bulk-export-and-federate.md
- name: Discover and query the Northern Powergrid open data catalogue
  slug: northern-powergrid-discover-and-query-datasets
  url: https://artifacts.apis.io/northern-powergrid/skills/northern-powergrid-discover-and-query-datasets.md
- name: Track live power cuts on the Northern Powergrid network
  slug: northern-powergrid-track-live-power-cuts
  url: https://artifacts.apis.io/northern-powergrid/skills/northern-powergrid-track-live-power-cuts.md
slug: northern-powergrid
tags:
- Energy
- United Kingdom
- Utilities
- Electricity
- Grid
- Open Data
- Distribution Network Operator
- Smart Metering
- Network Capacity
- Flexibility
- DER
- Renewables
website: https://www.northernpowergrid.com/
---
