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
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 123
  human_in_the_loop: 0
  name: Google Dataplex Agentic Access
  operation_count: 206
  slug: google-dataplex-agentic-access
  summary_line: 206 operations · 123 acting
api_count: 3
apis:
- description: Google Dataplex REST API for managing lakes, zones, and assets.
  name: Dataplex REST API
  slug: dataplex-rest-api
- baseURL: https://dataplex.googleapis.com
  baseurl_source: declared
  description: The Projects API from Google Dataplex — 194 operation(s) for projects.
  name: Google Dataplex Projects API
  slug: google-dataplex-projects-api
- baseURL: https://dataplex.googleapis.com
  baseurl_source: declared
  description: The Dataplex Organizations API from Google Dataplex — 12 operation(s) for dataplex organizations.
  name: Google Dataplex Dataplex Organizations API
  slug: google-dataplex-organizations-api
artifact_total: 31
common:
- group: agent
  href: https://artifacts.apis.io/google-dataplex/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/google-dataplex/conventions/google-dataplex-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-dataplex-conventions.yml
- group: agent
  href: https://artifacts.apis.io/google-dataplex/agentic-access/google-dataplex-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-dataplex-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/google-dataplex/rate-limits/google-dataplex-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-dataplex-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-dataplex/plans/google-dataplex-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-dataplex-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/google-dataplex/cli/google-dataplex-cli.yml
  title: ''
  type: CLI
  url: cli/google-dataplex-cli.yml
- group: auth
  title: ''
  type: Security
  url: https://g.co/vrp
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: design
  href: https://artifacts.apis.io/google-dataplex/lifecycle/google-dataplex-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-dataplex-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-dataplex/errors/google-dataplex-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-dataplex-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/google-dataplex/llms/google-dataplex-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-dataplex-llms.txt
- group: build
  href: https://artifacts.apis.io/google-dataplex/mcp/google-dataplex-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/google-dataplex-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/google-dataplex/mcp/google-dataplex-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/google-dataplex-mcp.yml
- group: build
  href: https://artifacts.apis.io/google-dataplex/packages/google-dataplex-packages.yml
  title: ''
  type: SDKs
  url: packages/google-dataplex-packages.yml
- group: build
  href: https://artifacts.apis.io/google-dataplex/packages/google-dataplex-packages.yml
  title: ''
  type: Packages
  url: packages/google-dataplex-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.cloud.google.cn/knowledge-catalog/docs
- group: auth
  href: https://artifacts.apis.io/google-dataplex/scopes/google-dataplex-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-dataplex-scopes.yml
- group: auth
  href: https://artifacts.apis.io/google-dataplex/authentication/google-dataplex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-dataplex-authentication.yml
- group: design
  href: https://artifacts.apis.io/google-dataplex/rules/google-dataplex-rules.yml
  title: ''
  type: Spectral
  url: rules/google-dataplex-rules.yml
- group: design
  href: https://artifacts.apis.io/google-dataplex/json-ld/google-dataplex-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-dataplex-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-dataplex/vocabulary/google-dataplex-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-dataplex-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-dataplex/data-model/google-dataplex-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-dataplex-data-model.yml
- group: design
  href: https://artifacts.apis.io/google-dataplex/conformance/google-dataplex-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-dataplex-conformance.yml
- group: auth
  href: https://artifacts.apis.io/google-dataplex/well-known/google-dataplex-google-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-dataplex-google-security.txt
- group: agent
  href: https://artifacts.apis.io/google-dataplex/well-known/google-dataplex-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-dataplex-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-dataplex/hosts/google-dataplex-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-dataplex-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://policies.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: auth
  href: https://artifacts.apis.io/google-dataplex/security/google-dataplex-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-dataplex-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-dataplex/security/google-dataplex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-dataplex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cloud.google.com/dataplex
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cloud.google.com/knowledge-catalog/docs/reference
- group: start
  title: ''
  type: Login
  url: https://console.cloud.google.com/dataplex
- group: operate
  title: ''
  type: Support
  url: https://cloud.google.com/support
- group: company
  title: ''
  type: Blog
  url: https://cloud.google.com/blog/products/data-analytics
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleapis
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cloud.google.com/knowledge-catalog/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cloud.google.com/knowledge-catalog/docs/introduction
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/products/knowledge-catalog/pricing
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://docs.cloud.google.com/knowledge-catalog/docs/release-notes
- group: commercial
  href: https://artifacts.apis.io/google-dataplex/terms/google-dataplex-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-dataplex-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-dataplex/privacy/google-dataplex-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/google-dataplex-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/google-dataplex/eligibility/google-dataplex-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-dataplex-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/google-dataplex/ai-preferences/google-dataplex-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/google-dataplex-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/google-dataplex/data-license/google-dataplex-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-dataplex-data-license.yml
created: '2026-10-13'
description: Google Dataplex, now known as Google Cloud Knowledge Catalog, is a unified data governance and metadata management service that helps organizations discover, curate, and manage data assets across Google Cloud services and external sources. It provides automated metadata harvesting, semantic enrichment, data lineage, and policy enforcement, enabling AI agents and users to reliably access high‑quality, contextualized data. The platform supports integration with BigQuery, Cloud Storage, Looker, and third‑party catalogs, offering searchable, governed data products for analytics and machine learning workloads.
image: https://www.gstatic.com/bricks/image/cloud_google_com__static_cloud_images_social_icon_google_cloud_1200_630_png.png
json_schemas:
- name: GetComputemetadataV1InstanceServiceAccountsDefaultDefaultidR
  property_count: 3
  slug: google-dataplex-get-computemetadata-v1-instance-service-accounts-default-defaultid-r
- name: GoogleCloudDataplexV1ChangeRequest
  property_count: 31
  slug: google-dataplex-google-cloud-dataplex-v1-change-request
- name: GoogleCloudDataplexV1DataProduct
  property_count: 13
  slug: google-dataplex-google-cloud-dataplex-v1-data-product
- name: GoogleCloudDataplexV1DataScanJob
  property_count: 17
  slug: google-dataplex-google-cloud-dataplex-v1-data-scan-job
- name: GoogleCloudDataplexV1DataScan
  property_count: 21
  slug: google-dataplex-google-cloud-dataplex-v1-data-scan
- name: GoogleCloudDataplexV1EncryptionConfig
  property_count: 8
  slug: google-dataplex-google-cloud-dataplex-v1-encryption-config
- name: GoogleCloudDataplexV1Entity
  property_count: 18
  slug: google-dataplex-google-cloud-dataplex-v1-entity
- name: GoogleCloudDataplexV1ListEncryptionConfigsResponse
  property_count: 3
  slug: google-dataplex-google-cloud-dataplex-v1-list-encryption-configs-response
- name: GoogleIamV1Policy
  property_count: 4
  slug: google-dataplex-google-iam-v1-policy
- name: GoogleIamV1SetIamPolicyRequest
  property_count: 2
  slug: google-dataplex-google-iam-v1-set-iam-policy-request
- name: GoogleLongrunningListOperationsResponse
  property_count: 3
  slug: google-dataplex-google-longrunning-list-operations-response
- name: GoogleLongrunningOperation
  property_count: 5
  slug: google-dataplex-google-longrunning-operation
- name: PostRequest
  property_count: 4
  slug: google-dataplex-post-request
- name: PostV1BetaModelsGemini35FlashGeneratecontentRequest
  property_count: 1
  slug: google-dataplex-post-v1-beta-models-gemini35-flash-generatecontent-request
- name: PostV1ProjectsServiceaccountsRequest
  property_count: 2
  slug: google-dataplex-post-v1-projects-serviceaccounts-request
- name: PostV2ProjectsRequest
  property_count: 2
  slug: google-dataplex-post-v2-projects-request
jsonld:
- class_count: 5
  name: Google Dataplex Context
  property_count: 12
  slug: google-dataplex-context
layout: provider
mcp_servers:
- description: Remote MCP server at dataplex.googleapis.com requiring OAuth; 28 tools listed.
  name: Google Dataplex (Knowledge Catalog) MCP servers
  slug: google-dataplex-knowledge-catalog-mcp-servers
modified: '2026-11-12'
name: Google Dataplex
nav: Providers
network: true
overview: 'Google Dataplex is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Projects API, Dataplex Organizations API, and 1 more. Tagged areas include Company, Data Governance, Metadata Management, Google Cloud, and AI Agents.


  The Google Dataplex catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Google Dataplex''s developer surface includes CLI, authentication, API reference, support, engineering blog, documentation, getting-started guide, and 38 more developer resources.'
plans:
- name: Google Dataplex Plans Pricing
  plan_count: 5
  slug: google-dataplex-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 4
  name: Google Dataplex Rate Limits
  slug: google-dataplex-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Google Dataplex API Rules
  rule_count: 63
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 7
  slug: google-dataplex-rules
scopes:
- name: Google Dataplex Scopes
  scope_count: 4
  slug: google-dataplex-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: exemplar
  composite: 74.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 70.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.98
  coverage:
    artifact_dirs: 37
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 83.0
    developer_ergonomics: 73.8
    discoverability: 80.0
    operational_transparency: 71.4
  previous_composite: 74.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-dataplex/google-dataplex-2026-11-03T132934.png
security:
- kind: authentication
  name: Google Dataplex Authentication
  slug: google-dataplex-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Dataplex Domain Security
  slug: google-dataplex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Dataplex Vulnerability Disclosure
  slug: google-dataplex-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: manage-data-products
  slug: google-dataplex-manage-data-products
  url: https://artifacts.apis.io/google-dataplex/skills/google-dataplex-manage-data-products.md
- name: search-catalog
  slug: google-dataplex-search-catalog
  url: https://artifacts.apis.io/google-dataplex/skills/google-dataplex-search-catalog.md
slug: google-dataplex
tags:
- Company
- Data Governance
- Metadata Management
- Google Cloud
- AI Agents
website: https://cloud.google.com/dataplex
---
