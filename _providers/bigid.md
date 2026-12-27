---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    mcp_server: verified
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 32.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: BigID Agentic Access
  operation_count: 27
  slug: bigid-agentic-access
  summary_line: 27 operations · 9 acting
api_count: 3
apis:
- baseURL: https://sandbox.bigid.tools/api/v1
  baseurl_source: spec
  description: Authenticate against a BigID deployment using either username/password or a long-lived user token. Exchange a user token for a short-lived system token (JWT) used to authorize subsequent REST API call
  name: BigID Authentication API
  phrasing_intents:
  - id: createSession
    intent: Log in with username and password
    question: How do I get an auth token to call the BigID REST API?
  - id: refreshAccessToken
    intent: Exchange a user token for a system token
    question: How do I get a short-lived system token from my long-lived user token?
  phrasing_ops: 2
  slug: bigid-authentication-api
- baseURL: https://sandbox.bigid.tools/api/v1
  baseurl_source: spec
  description: Programmatically manage data source connections in BigID. List, create, test, and export data sources, and inspect the catalog of available connector templates (e.g. rdb-mysql, s3-v2, snowflake, share
  name: BigID Data Sources API
  phrasing_intents:
  - id: listDataSources
    intent: List configured data sources
    question: Which data sources are configured in my BigID deployment?
  - id: createDataSource
    intent: Create a data source connection
    question: How do I connect a new database or cloud storage to BigID?
  - id: testDataSourceConnection
    intent: Test a data source connection
    question: Can I check connectivity to a data source before saving it?
  - id: exportDataSources
    intent: Export configured data sources
    question: Can I download all configured data sources as a JSON file?
  phrasing_ops: 4
  slug: bigid-data-sources-api
- baseURL: https://sandbox.bigid.tools/api/v1
  baseurl_source: spec
  description: Configure and execute BigID scans. Create scan profiles to control which data sources are scanned and using which classifier template, then start and monitor scan executions and parent-scan rollups.
  name: BigID Scans API
  phrasing_intents:
  - id: listScans
    intent: List data discovery scan executions
    question: Which data discovery scans have run on our tenant?
  - id: startScan
    intent: Start a data discovery scan
    question: How do I kick off a data discovery scan?
  - id: listParentScans
    intent: List parent scans
    question: What parent scans are available for filtering?
  - id: getScanStatus
    intent: Check a scan's status
    question: Is my data discovery scan still running or has it finished?
  phrasing_ops: 4
  slug: bigid-scans-api
- baseURL: https://sandbox.bigid.tools/api/v1
  baseurl_source: spec
  description: Run Data Subject Access Requests (DSARs) and retrieve the resulting reports. Inspect available DSAR profiles and identifier attributes, submit new DSAR scans, poll status, and download short or full r
  name: BigID DSAR API
  phrasing_intents:
  - id: listDsarProfiles
    intent: List DSAR profiles
    question: Which DSAR profiles are configured in my BigID environment?
  - id: listDsarAttributes
    intent: List attributes for a DSAR profile
    question: What identifier attributes does a DSAR profile use?
  - id: createDsarReport
    intent: Submit a DSAR scan request
    question: How do I submit a data subject access request scan?
  - id: getDsarReportStatus
    intent: Check a DSAR request status
    question: Has my data subject access request finished?
  - id: getDsarShortReport
    intent: Download a DSAR short report
    question: Can I get a DSAR result as JSON or CSV?
  phrasing_ops: 5
  slug: bigid-dsar-api
- baseURL_template: https://{deployment}.bigid.com/api/v1
  baseurl_source: spec_template
  description: DSPM cases and remediation.
  name: BigID Actionable Insights API
  phrasing_intents:
  - id: listActionableInsightsCases
    intent: List security issues from actionable insights
    question: Which data security issues are still open in actionable insights?
  - id: bulkUpdateActionableInsightsCases
    intent: Resolve or update actionable insights cases in bulk
    question: How do I resolve several actionable insights cases at once?
  - id: updateActionableInsightsCaseStatus
    intent: Resolve an actionable insights case with a reason
    question: How do I close a single actionable insights case?
  phrasing_ops: 3
  slug: bigid-actionable-insights-api
- baseURL_template: https://{deployment}.bigid.com/api/v1
  baseurl_source: spec_template
  description: Browse catalog objects.
  name: BigID Catalog API
  phrasing_intents:
  - id: queryDataCatalog
    intent: Query the data catalog
    question: Which data catalog entries match a filter like has_duplicates="true"?
  - id: listSimilarClusterColumns
    intent: List columns in a similarity cluster
    question: Which columns belong to a given similarity cluster?
  phrasing_ops: 2
  slug: bigid-catalog-api
- baseURL_template: https://{deployment}.bigid.com/api/v1
  baseurl_source: spec_template
  description: Cluster analysis operations.
  name: BigID Clusters API
  phrasing_intents:
  - id: listClusters
    intent: List data clusters
    question: What clusters of similar data has BigID found?
  phrasing_ops: 1
  slug: bigid-clusters-api
- baseURL: https://sandbox.bigid.tools/api/v1
  baseurl_source: spec
  description: Inspect available connector templates.
  name: BigID Connector Templates API
  phrasing_intents:
  - id: listConnectorTemplates
    intent: List data source connector templates
    question: Which data source connector templates are available in my BigID deployment?
  - id: getConnectorTemplate
    intent: Get a connector template for a data source type
    question: What does the connector template look like for a specific data source type?
  phrasing_ops: 2
  slug: bigid-connector-templates-api
- baseURL_template: https://{deployment}.bigid.com/api/v1
  baseurl_source: spec_template
  description: Export catalog metadata.
  name: BigID Metadata Export API
  phrasing_intents:
  - id: getCatalogObjectColumns
    intent: Get column-level metadata for catalog objects
    question: What column-level metadata is available for my data catalog objects?
  - id: getCatalogObjectAttributes
    intent: Get attribute-level metadata for unstructured objects
    question: Which classifier hits were found for unstructured catalog objects?
  phrasing_ops: 2
  slug: bigid-metadata-export-api
- baseURL: https://sandbox.bigid.tools/api/v1
  baseurl_source: spec
  description: Configure recurring scan profiles.
  name: BigID Scan Profiles API
  phrasing_intents:
  - id: createScanProfile
    intent: Create a data scan profile
    question: How do I create a scan profile that runs against specific data sources?
  - id: getScanProfile
    intent: Get a scan profile
    question: What data sources and schedule does a scan profile use?
  phrasing_ops: 2
  slug: bigid-scan-profiles-api
artifact_total: 87
collections:
- collection_type: postman
  name: BigID Authentication Actionable Insights API
  slug: postman-bigid-actionable-insights-api
- collection_type: postman
  name: BigID Actionable Insights Authentication API
  slug: postman-bigid-authentication-api
- collection_type: postman
  name: BigID Authentication Actionable Insights Catalog API
  slug: postman-bigid-catalog-api
- collection_type: postman
  name: BigID Authentication Actionable Insights Clusters API
  slug: postman-bigid-clusters-api
- collection_type: postman
  name: BigID Authentication Actionable Insights Connector Templates API
  slug: postman-bigid-connector-templates-api
- collection_type: postman
  name: BigID Authentication Actionable Insights Data Sources API
  slug: postman-bigid-data-sources-api
- collection_type: postman
  name: BigID Authentication Actionable Insights DSAR API
  slug: postman-bigid-dsar-api
- collection_type: postman
  name: BigID Authentication Actionable Insights Metadata Export API
  slug: postman-bigid-metadata-export-api
- collection_type: postman
  name: BigID Authentication Actionable Insights Scan Profiles API
  slug: postman-bigid-scan-profiles-api
- collection_type: postman
  name: BigID Authentication Actionable Insights Scans API
  slug: postman-bigid-scans-api
- collection_type: open
  name: BigID Authentication Actionable Insights API
  slug: open-bigid-actionable-insights-api
- collection_type: open
  name: BigID Actionable Insights Authentication API
  slug: open-bigid-authentication-api
- collection_type: open
  name: BigID Authentication Actionable Insights Catalog API
  slug: open-bigid-catalog-api
- collection_type: open
  name: BigID Cluster Analysis API
  slug: open-bigid-cluster-analysis-api
- collection_type: open
  name: BigID Authentication Actionable Insights Clusters API
  slug: open-bigid-clusters-api
- collection_type: open
  name: BigID Authentication Actionable Insights Connector Templates API
  slug: open-bigid-connector-templates-api
- collection_type: open
  name: BigID Data Catalog API
  slug: open-bigid-data-catalog-api
- collection_type: open
  name: BigID Data Posture API
  slug: open-bigid-data-posture-api
- collection_type: open
  name: BigID Authentication Actionable Insights Data Sources API
  slug: open-bigid-data-sources-api
- collection_type: open
  name: BigID Authentication Actionable Insights DSAR API
  slug: open-bigid-dsar-api
- collection_type: open
  name: BigID Authentication Actionable Insights Metadata Export API
  slug: open-bigid-metadata-export-api
- collection_type: open
  name: BigID Authentication Actionable Insights Scan Profiles API
  slug: open-bigid-scan-profiles-api
- collection_type: open
  name: BigID Authentication Actionable Insights Scans API
  slug: open-bigid-scans-api
common:
- group: other
  href: https://artifacts.apis.io/bigid/capabilities/bigid-capability-edges.yml
  title: BigID Business Capability Map
  type: CapabilityMap
  url: capabilities/bigid-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.bigid.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/bigid/overview
- group: agent
  href: https://artifacts.apis.io/bigid/agentic-access/bigid-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bigid-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bigid/security/bigid-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bigid-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bigid/security/bigid-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bigid-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bigid/security/bigid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bigid-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bigid/authentication/bigid-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bigid-authentication.yml
- group: start
  title: BigID Developer Portal
  type: DeveloperPortal
  url: https://developer.bigid.com/
- group: start
  title: BigID Get Started Guide
  type: GettingStarted
  url: https://developer.bigid.com/guides/get-started/
- group: docs
  title: BigID REST API Reference
  type: APIReference
  url: https://developer.bigid.com/api/bigid-api/
- group: docs
  title: BigID App Framework
  type: Documentation
  url: https://developer.bigid.com/apps/building-a-bigid-app/
- group: docs
  title: BigID Connector Framework
  type: Documentation
  url: https://developer.bigid.com/connectors/what-is-a-bigid-connector/
- group: docs
  title: BigID MCP and LLM Integration
  type: Documentation
  url: https://developer.bigid.com/llms/llms/
- group: build
  title: BigExchange GitHub Organization
  type: GitHubOrganization
  url: https://github.com/bigexchange
- group: build
  title: BigID JavaScript SDK
  type: SDKs
  url: https://github.com/bigexchange/sdk-javascript
- group: build
  title: BigID iOS Consent SDK
  type: SDKs
  url: https://github.com/bigexchange/consent-sdk-ios
- group: start
  title: BigID Simple App Quickstart (TypeScript)
  type: GettingStarted
  url: https://github.com/bigexchange/quickstart-simple-ts
- group: start
  title: BigID DSPM Quickstart (TypeScript)
  type: GettingStarted
  url: https://github.com/bigexchange/quickstart-utility-dspm-ts
- group: build
  title: BigID App Framework Hello-World App (Java)
  type: CodeExamples
  url: https://github.com/bigexchange/app-framework-helloworld-app
- group: build
  title: BigID External-Service Helm Template
  type: CodeExamples
  url: https://github.com/bigexchange/helm-template
- group: build
  title: BigID Azure Key Vault App
  type: Integrations
  url: https://github.com/bigexchange/bigid-azure-key-vault-app
- group: build
  title: BigID AWS Control Tower Integration
  type: Integrations
  url: https://github.com/bigexchange/bigid-aws-control-tower
- group: build
  title: BigID AWS Security Hub Integration
  type: Integrations
  url: https://github.com/bigexchange/aws-security-hub
- group: build
  title: BigID XSOAR Content Pack
  type: Integrations
  url: https://github.com/bigexchange/content
- group: build
  title: BigID GTM Consent Template
  type: Integrations
  url: https://github.com/bigexchange/gtm-consent-template
- group: start
  title: BigID Website
  type: Portal
  url: https://bigid.com/
- group: company
  title: BigID Blog
  type: Blog
  url: https://bigid.com/blog/
- group: other
  title: About BigID
  type: Hub
  url: https://bigid.com/about/
- group: operate
  title: Contact BigID
  type: Contact
  url: https://bigid.com/contact/
- group: commercial
  title: BigID Terms and Conditions
  type: TermsOfService
  url: https://bigid.com/terms/
- group: commercial
  title: BigID Privacy Notice
  type: PrivacyPolicy
  url: https://bigid.com/privacy-notice/
- group: commercial
  title: BigID Cookies Policy
  type: Legal
  url: https://bigid.com/cookies/
- group: auth
  title: BigID Sub-processors
  type: Compliance
  url: https://bigid.com/sub-processors/
- group: auth
  title: BigID Certifications and Assessments
  type: Compliance
  url: https://bigid.com/certifications-and-assessments/
- group: company
  title: BigID on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/bigid/
- group: design
  href: https://artifacts.apis.io/bigid/rules/bigid-rules.yml
  title: BigID Spectral Ruleset
  type: SpectralRules
  url: rules/bigid-rules.yml
- group: design
  href: https://artifacts.apis.io/bigid/vocabulary/bigid-vocabulary.yml
  title: BigID Vocabulary
  type: Vocabulary
  url: vocabulary/bigid-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bigid/json-ld/bigid-context.jsonld
  title: BigID JSON-LD Context
  type: JSONLD
  url: json-ld/bigid-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/bigid/plans/bigid-plans-pricing.yml
  title: BigID Plans and Pricing
  type: Plans
  url: plans/bigid-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bigid/rate-limits/bigid-rate-limits.yml
  title: BigID Rate Limits
  type: RateLimits
  url: rate-limits/bigid-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bigid/finops/bigid-finops.yml
  title: BigID FinOps Profile
  type: FinOps
  url: finops/bigid-finops.yml
- group: commercial
  href: https://artifacts.apis.io/bigid/terms/bigid-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bigid-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bigid/compliance/bigid-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bigid-compliance.yml
- group: other
  href: https://artifacts.apis.io/bigid/eligibility/bigid-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bigid-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bigid/ai-preferences/bigid-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bigid-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bigid/data-license/bigid-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bigid-data-license.yml
created: '2026-05-25'
description: BigID is a New York City-headquartered data security platform that combines Data Security Posture Management (DSPM), Data Loss Prevention (DLP), access governance, AI security & governance (AISPM), privacy automation, and a unified Data & AI Catalog. Founded in 2016 by Dimitri Sirota and Nimrod Vax, BigID exposes every action available in its UI through a REST API rooted at /api/v1 — covering data sources, scans, catalog, cluster analysis, DSPM cases, and DSARs — plus an App Framework for building custom apps, a connector framework (Java and REST) for new data sources, and an MCP surface for AI agents.
examples:
- key_count: 2
  name: BigID Create Dsar Report Example
  slug: bigid-create-dsar-report-example
- key_count: 2
  name: BigID Create Session Example
  slug: bigid-create-session-example
- key_count: 2
  name: BigID List Data Sources Example
  slug: bigid-list-data-sources-example
- key_count: 2
  name: BigID List Posture Cases Example
  slug: bigid-list-posture-cases-example
features:
- description: Continuous risk detection across cloud, on-prem, and SaaS data with severity-based remediation workflows.
  name: Data Security Posture Management (DSPM)
- description: ML-enhanced DLP with custom labeling by sensitivity, residency, and risk; integrates with MIP and Google labels.
  name: Data Loss Prevention (DLP)
- description: Identify over-privileged access, enable zero-trust controls, and mitigate insider risk.
  name: Access Governance
- description: Shadow AI detection, AI model inventory, prompt and response governance, TRiSM (Trust, Risk & Security Management for AI).
  name: AI Security & Governance (AISPM)
- description: DSAR fulfillment, retention, deletion, consent, and 190,000+ out-of-the-box retention policies.
  name: Privacy Automation
- description: Unified catalog of structured and unstructured data, AI models, prompts, and agents; federates with third-party catalogs.
  name: Data & AI Catalog
- description: Cloud, SaaS, on-prem, and developer-environment connectors. Java-based or REST-based connector framework for custom sources.
  name: 100+ Data Source Connectors
- description: Patented AI classification across 100+ languages, plus regex, NLP, and customer-built classifiers.
  name: 1000+ Pre-Trained Classifiers
- description: Build custom apps that integrate with BigID via /manifest, /execute, and /ui HTTP endpoints; deploy alongside BigID on Kubernetes.
  name: App Framework
- description: BigID exposes its data governance and connector surface through the Model Context Protocol so AI agents can drive it.
  name: MCP for Agents
finops:
- has_sources: true
  method: generated
  name: BigID Finops
  primary_unit: subscription
  service_category: Security
  slug: bigid-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bigid.png
integrations:
- description: Bidirectional integrations with AWS Security Hub, Control Tower, S3, RDS, and more.
  name: AWS
- description: Discover, classify, and govern data inside Snowflake warehouses.
  name: Snowflake
- description: Catalog and protect data in Databricks Lakehouse and Unity Catalog.
  name: Databricks
- description: Stream BigID findings into Splunk for SOC monitoring and SIEM correlation.
  name: Splunk
- description: Combine BigID data context with Wiz cloud-posture findings.
  name: Wiz
- description: Discover and govern PII in Salesforce orgs.
  name: Salesforce
- description: Drive remediation workflows via ServiceNow tickets.
  name: ServiceNow
- description: Federate BigID's catalog with Collibra's governance platform.
  name: Collibra
- description: Sync BigID metadata into Alation's data intelligence platform.
  name: Alation
- description: Federate with Informatica IDMC for data management workflows.
  name: Informatica
- description: Sync classifications and lineage with Atlan.
  name: Atlan
- description: Apply MIP sensitivity labels driven by BigID classifications.
  name: Microsoft Information Protection (MIP)
- description: SOAR playbooks for managing data permissions and scans (via bigexchange/content).
  name: Cortex XSOAR
- description: Cookie consent template for GTM (via bigexchange/gtm-consent-template).
  name: Google Tag Manager
json_schemas:
- name: BigID Actionable Insights Case
  property_count: 8
  slug: bigid-case
- name: BigID Catalog Object
  property_count: 10
  slug: bigid-catalog-object
- name: BigID Data Source
  property_count: 8
  slug: bigid-data-source
jsonld:
- class_count: 0
  name: Bigid Context
  property_count: 6
  slug: bigid-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.bigid.com over HTTP; 5 tools listed.
  name: BigID MCP Server
  slug: bigid
modified: '2026-05-25'
name: BigID
nav: Providers
network: true
overview: 'BigID publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Authentication API, Data Sources API, Scans API, and 7 more. Tagged areas include Data Security, DSPM, DLP, Privacy, and AI Security.


  The BigID catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  BigID''s developer surface includes authentication, getting-started guide, API reference, documentation, code examples, developer portal, engineering blog, and 40 more developer resources.'
plans:
- name: BigID Plans Pricing
  plan_count: 4
  slug: bigid-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: BigID Rate Limits
  slug: bigid-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: BigID — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: bigid-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: BigID API Rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 4
  slug: bigid-rules
score:
  band: strong
  composite: 54.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.75
  coverage:
    artifact_dirs: 31
    catalog_earned: 64.0
    catalog_earned_first_party: 0.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 27.3
    contract_quality: 66.3
    developer_ergonomics: 59.3
    discoverability: 71.7
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 54.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bigid/bigid-2026-06-20T173239.png
security:
- kind: authentication
  name: BigID Authentication
  slug: bigid-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: BigID Domain Security
  slug: bigid-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: BigID Vulnerability Disclosure
  slug: bigid-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: BigID Trust Center
  slug: bigid-trust-center
  summary_line: PCI DSS, HIPAA, GDPR
slug: bigid
solutions:
- description: DSPM + DLP + access governance in one platform.
  name: Data Security Platform
- description: DSAR, retention, deletion, consent, and regulatory reporting.
  name: Privacy Automation Suite
- description: Shadow AI, model inventory, prompt/response governance, TRiSM.
  name: AI Security & Governance
- description: Unified catalog spanning structured, unstructured, and AI assets.
  name: Data & AI Catalog
tags:
- Data Security
- DSPM
- DLP
- Privacy
- AI Security
- Data Catalog
- DSAR
- Data Discovery
- Compliance
use_cases:
- description: Discover, govern, and secure AI models, training data, prompts, and agent surfaces across the enterprise.
  name: AI Risk Management and TRiSM
- description: Find and remediate exposed PII, PHI, PCI, and other sensitive data in S3, GCS, Azure Storage, Snowflake, and Databricks.
  name: Cloud Data Security
- description: Surface duplicate and stale data to shrink the sensitive-data footprint.
  name: Data Minimization
- description: Operationalize HIPAA, GDPR, CCPA, LGPD, and other privacy regimes with DSAR, retention, and consent automation.
  name: Privacy Compliance
- description: Spot suspicious access to sensitive data based on behavior, role, and policy.
  name: Insider Risk Detection
- description: Determine what sensitive data was implicated in an incident and notify accordingly.
  name: Breach Investigation
- description: Prevent exfiltration of source code and credentials from code repositories and developer environments.
  name: Source Code DLP
website: https://www.bigid.com/
---
