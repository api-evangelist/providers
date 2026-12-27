---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 4
  name: Immuta Agentic Access
  operation_count: 95
  slug: immuta-agentic-access
  summary_line: 95 operations · 36 acting · 4 human-in-the-loop
api_count: 1
apis:
- description: The Immuta Govern app API — the tenant-hosted REST surface for registering data sources and connections, authoring data, subscription and write policies, managing domains, projects, purposes, tags, fr
  name: Immuta Govern API
  slug: govern-api
- baseURL: https://na.api.immutacloud.com/marketplace
  baseurl_source: declared
  description: APIs for managing data access
  name: Immuta Access Request API
  phrasing_intents:
  - id: searchDataProductAccessRequests
    intent: Search access requests for a data product
    question: Which users have requested access to a data product, and what's their review status?
  - id: requestAccess
    intent: Request access to a data product
    question: How do I request access to a data product for a specific user?
  - id: searchDataProductMembers
    intent: List users with access to a data product
    question: Who currently has approved access to a data product?
  - id: requestMaskingException
    intent: Request a masking exception on columns
    question: How do I request that certain columns in a data product be masked for a user?
  - id: revokeAccess
    intent: Revoke access to a data product
    question: How do I revoke a user's access to a data product?
  - id: recentDeterminations
    intent: List recent access determinations
    question: What were the five most recent access decisions for a data product?
  - id: searchAccessRequests
    intent: Search users' access requests
    question: Which requests for a data product or column have I made?
  - id: getApprovedMaskingExceptionColumns
    intent: List approved masking exceptions for a user
    question: Which columns have been approved for masking for a given user?
  phrasing_ops: 15
  slug: immuta-access-request-api
- baseURL: https://na.api.immutacloud.com/marketplace
  baseurl_source: declared
  description: APIs for managing assets
  name: Immuta Asset API
  phrasing_intents:
  - id: getAssetByMetadata
    intent: Find an asset by its metadata
    question: How do I find an asset by its fully qualified name and technology?
  - id: getAssetById
    intent: Get an asset by ID
    question: How do I fetch an asset when I have its ID?
  - id: updateAsset
    intent: Replace an asset's details
    question: How do I overwrite an asset's metadata and settings?
  - id: patchAsset
    intent: Partially update an asset
    question: How do I change just one field on an asset?
  - id: getAssetRequestForms
    intent: List an asset's request forms
    question: Which request forms are attached to an asset?
  - id: getAssetReviewFlows
    intent: List an asset's review flows
    question: Which review flows are set up for an asset?
  - id: requestAsset
    intent: Request access to an asset
    question: How do I request access to a data product?
  - id: revokeAssetRequest
    intent: Revoke access to an asset
    question: How do I revoke a user's access to an asset?
  phrasing_ops: 9
  slug: immuta-asset-api
- baseURL: https://na.api.immutacloud.com/marketplace
  baseurl_source: declared
  description: The Auth API from Immuta — 3 operation(s) for auth.
  name: Immuta Auth API
  phrasing_intents:
  - id: user
    intent: Get the current user
    question: Who am I logged in as?
  - id: getToken
    intent: Get an auth token
    question: How do I look up one auth token by id?
  - id: deleteToken
    intent: Revoke an auth token
    question: How do I revoke a leaked auth token?
  - id: listTokens
    intent: List my auth tokens
    question: Which auth tokens have I created?
  - id: createToken
    intent: Create an auth token
    question: How do I generate a new auth token for an app?
  phrasing_ops: 5
  slug: immuta-auth-api
- baseURL: https://na.api.immutacloud.com/marketplace
  baseurl_source: declared
  description: APIs for managing data products
  name: Immuta Data Product API
  phrasing_intents:
  - id: searchDataProducts
    intent: Search data products in the marketplace
    question: Which data products are available in the Immuta marketplace?
  - id: createDataProduct
    intent: Add a data product to the marketplace
    question: How do I publish a new data product so analysts can request access?
  - id: getDataProductById
    intent: Get a data product's metadata
    question: What metadata is stored for a data product?
  - id: updateDataProduct
    intent: Update a data product
    question: How do I change the description or domains of an existing data product?
  - id: deleteDataProduct
    intent: Delete a data product
    question: How do I remove a data product from the marketplace?
  - id: getDataProductByName
    intent: Get a data product by name
    question: How do I look up a data product I already know the name of?
  - id: updateDataSources
    intent: Replace a data product's data sources
    question: How do I change which data sources a data product includes?
  - id: searchDataSources
    intent: Search a data product's data sources
    question: Which data sources are in a given data product?
  phrasing_ops: 17
  slug: immuta-data-product-api
- baseURL: https://na.api.immutacloud.com/marketplace
  baseurl_source: declared
  description: APIs for managing data sources
  name: Immuta Data Source API
  phrasing_intents:
  - id: updateDataSources
    intent: Replace the data sources of a data product
    question: How do I change which data sources a data product includes?
  - id: searchDataSources
    intent: Search data sources in a data product
    question: Which data sources are available in a data product?
  - id: getAllDataSources
    intent: List all data sources in a data product
    question: What data sources does a data product currently have?
  phrasing_ops: 3
  slug: immuta-data-source-api
- baseURL: https://na.api.immutacloud.com/marketplace
  baseurl_source: declared
  description: APIs for managing data use agreements
  name: Immuta Data Use Agreement API
  phrasing_intents:
  - id: createDataUseAgreement
    intent: Create a data use agreement
    question: How do I add a new data use agreement to the marketplace?
  - id: searchDataUseAgreements
    intent: Search data use agreements
    question: How do I find data use agreements by name?
  - id: deleteDataUseAgreement
    intent: Delete a data use agreement
    question: How do I remove a data use agreement from the marketplace?
  - id: updateDataUseAgreement
    intent: Update a data use agreement
    question: How do I change the terms of an existing data use agreement?
  - id: getDataUseAgreementById
    intent: Get a data use agreement
    question: What does a specific data use agreement contain?
  - id: getAssociatedRequestForms
    intent: List request forms for a data use agreement
    question: Which request forms are attached to a data use agreement?
  phrasing_ops: 6
  slug: immuta-data-use-agreement-api
- baseURL: https://na.api.immutacloud.com/marketplace
  baseurl_source: declared
  conformant_ops: 3
  description: APIs for checking the health of the service
  name: Immuta Health API
  phrasing_intents:
  - id: liveness[0]
    intent: Check the data marketplace is up
    question: Is the Immuta data marketplace up and responding?
  - id: liveness[1]
    intent: Check the data marketplace is live
    question: Is the data marketplace service live?
  - id: readiness
    intent: Check the data marketplace is ready
    question: Is the data marketplace ready to serve requests?
  phrasing_ops: 3
  slug: immuta-health-api
- baseURL: https://na.api.immutacloud.com/marketplace
  baseurl_source: declared
  description: APIs used to retrieve metadata from Immuta to enrich the marketplace
  name: Immuta Metadata API
  phrasing_intents:
  - id: getAvailableDomains
    intent: List domains for data products
    question: Which Immuta domains can I create a data product in?
  - id: getDomainDataSources
    intent: List data sources in a domain
    question: Which data sources in a domain can be included in a data product?
  - id: getDomain
    intent: Get a domain
    question: What are the details of a specific domain?
  - id: getImmutaUsers
    intent: Search Immuta users
    question: How do I find a user in Immuta by email?
  - id: getImmutaGroups
    intent: Search Immuta groups
    question: Which groups exist in Immuta?
  - id: getImmutaAttributes
    intent: Search Immuta attributes
    question: What attributes are defined in Immuta?
  - id: getImmutaTags
    intent: Search Immuta tags
    question: Which tags are defined in Immuta?
  - id: searchAppliedTags
    intent: Search applied tags across data sources
    question: Which tags are applied to a data product across its sources?
  phrasing_ops: 8
  slug: immuta-metadata-api
- baseURL: https://na.api.immutacloud.com/marketplace
  baseurl_source: declared
  description: APIs for managing notifications
  name: Immuta Notification API
  phrasing_intents:
  - id: getUserPreferences
    intent: Get my notification preferences
    question: Which notifications am I currently subscribed to?
  - id: updateUserPreferences
    intent: Update my notification preferences
    question: How do I change which notifications I receive?
  - id: updateUserProviderConfigs
    intent: Update my notification provider configs
    question: Can I change the provider settings for my notifications?
  - id: getInboxMessages
    intent: List my notification inbox messages
    question: What notifications are waiting for me in my inbox?
  - id: getInboxMessage
    intent: Get one notification inbox message
    question: What does a specific inbox message say?
  - id: setInboxMessageReadStatus
    intent: Mark an inbox message read or unread
    question: How do I mark a notification as read?
  - id: batchUpdateInboxMessage
    intent: Mark several inbox messages read
    question: Can I mark many notifications as read at once?
  - id: getWebhooks
    intent: List my notification webhooks
    question: Which webhooks are configured for my notifications?
  phrasing_ops: 18
  slug: immuta-notification-api
- baseURL: https://na.api.immutacloud.com/marketplace
  baseurl_source: declared
  description: APIs for managing request forms
  name: Immuta Request Form API
  phrasing_intents:
  - id: getRequestForms
    intent: List request forms for a data product
    question: Which request forms are attached to a data product?
  - id: getAssetRequestForms
    intent: List request forms for an asset
    question: What request forms are assigned to an asset?
  - id: createRequestForm
    intent: Create a request form
    question: How do I create a request form for a data product?
  - id: searchRequestForms
    intent: Search request forms
    question: Can I find request forms by name?
  - id: getRequestFormById
    intent: Get a request form
    question: Can I fetch one request form by its ID?
  - id: deleteRequestFormById
    intent: Delete a request form
    question: How do I delete a request form?
  - id: updateRequestForm
    intent: Update a request form
    question: Can I change the fields on an existing request form?
  - id: getRequestFormByVersion
    intent: Get a request form by version
    question: Can I fetch a request form by its version number?
  phrasing_ops: 10
  slug: immuta-request-form-api
- baseURL: https://na.api.immutacloud.com/marketplace
  baseurl_source: declared
  description: APIs used to retrieve metadata settings
  name: Immuta Settings API
  phrasing_intents:
  - id: getFrontendSettings
    intent: Get the marketplace frontend settings
    question: What settings does the Immuta data marketplace frontend use?
  phrasing_ops: 1
  slug: immuta-settings-api
artifact_total: 26
asyncapis:
- description: ''
  name: Immuta Webhooks
  slug: immuta-webhooks
collections:
- collection_type: open
  name: Immuta Data Marketplace
  slug: open-immuta-marketplace-api
common:
- group: other
  href: https://artifacts.apis.io/immuta/capabilities/immuta-capability-edges.yml
  title: Immuta Business Capability Map
  type: CapabilityMap
  url: capabilities/immuta-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/immuta/overlays/immuta-marketplace-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/immuta-marketplace-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/immuta/agentic-access/immuta-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/immuta-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://www.immuta.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://documentation.immuta.com/saas/developer-guides/api-intro
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.immuta.com/saas
- group: docs
  title: ''
  type: APIReference
  url: https://documentation.immuta.com/saas/developer-guides/api-intro
- group: start
  title: ''
  type: GettingStarted
  url: https://documentation.immuta.com/saas/developer-guides/api-intro/integrations-api/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.immuta.com/en/customer-portal
- group: company
  title: ''
  type: Blog
  url: https://www.immuta.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/immuta
- group: operate
  title: ''
  type: ChangeLog
  url: https://changelog.immuta.com/en
- group: operate
  href: https://artifacts.apis.io/immuta/changelog/immuta-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/immuta-changelog.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.immuta.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://documentation.immuta.com/saas/releases/deprecations
- group: design
  href: https://artifacts.apis.io/immuta/lifecycle/immuta-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/immuta-lifecycle.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.immuta.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.immuta.com/legal/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://app.immutacloud.com/
- group: auth
  href: https://artifacts.apis.io/immuta/security/immuta-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/immuta-trust-center.yml
- group: auth
  title: ''
  type: Trust
  url: https://www.immuta.com/trust/
- group: auth
  title: ''
  type: Compliance
  url: https://www.immuta.com/trust/
- group: auth
  title: ''
  type: Security
  url: https://bugcrowd.com/61d7ba4d-be53-4704-9a73-761d6f108df9/external/report
- group: auth
  href: https://artifacts.apis.io/immuta/security/immuta-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/immuta-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/immuta/security/immuta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/immuta-domain-security.yml
- group: design
  href: https://artifacts.apis.io/immuta/conformance/immuta-conformance.yml
  title: ''
  type: Conformance
  url: conformance/immuta-conformance.yml
- group: auth
  href: https://artifacts.apis.io/immuta/authentication/immuta-authentication.yml
  title: ''
  type: Authentication
  url: authentication/immuta-authentication.yml
- group: design
  href: https://artifacts.apis.io/immuta/conventions/immuta-conventions.yml
  title: ''
  type: Conventions
  url: conventions/immuta-conventions.yml
- group: design
  href: https://artifacts.apis.io/immuta/conventions/immuta-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/immuta-conventions.yml
- group: build
  href: https://artifacts.apis.io/immuta/packages/immuta-packages.yml
  title: ''
  type: Packages
  url: packages/immuta-packages.yml
- group: build
  href: https://artifacts.apis.io/immuta/cli/immuta-cli.yml
  title: ''
  type: CLI
  url: cli/immuta-cli.yml
- group: agent
  href: https://artifacts.apis.io/immuta/mcp/immuta-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/immuta-mcp.yml
- group: build
  href: https://artifacts.apis.io/immuta/mcp/immuta-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/immuta-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/immuta/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/immuta/asyncapi/immuta-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/immuta-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/immuta/llms/immuta-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/immuta-llms.txt
- group: operate
  title: ''
  type: SLA
  url: https://www.immuta.com/wp-content/uploads/2025/01/Immuta-Support-Policy-SLA-February-2025.pdf
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/immuta/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/immuta
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/Immuta
- group: commercial
  href: https://artifacts.apis.io/immuta/terms/immuta-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/immuta-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/immuta/privacy/immuta-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/immuta-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/immuta/compliance/immuta-compliance.yml
  title: ''
  type: Attestations
  url: compliance/immuta-compliance.yml
- group: other
  href: https://artifacts.apis.io/immuta/eligibility/immuta-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/immuta-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/immuta/ai-preferences/immuta-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/immuta-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/immuta/data-license/immuta-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/immuta-data-license.yml
created: '2026-08-01'
description: 'Immuta is a data security and access-governance platform that lets organizations register their cloud data platforms — Snowflake, Databricks (Unity Catalog, Lakebase, Spark), Amazon Redshift and Redshift Spectrum, Amazon S3, AWS Lake Formation, Google BigQuery, Azure Synapse Analytics, Starburst (Trino) and Teradata — and then author, enforce and audit subscription, data and write policies against that data from a single control plane. The platform is split into the Govern, Provision (Request) and Comply apps, with attribute-based access control, sensitive data discovery and tagging, dynamic masking and row-level filtering, purpose-based restrictions, data products and an access-request workflow, plus agentic data access controls for governing how AI agents and LLMs query sensitive data. Immuta exposes this surface through several REST APIs: the Data Marketplace / Request app API (published as OpenAPI 3.0), the Govern V1 and V2 APIs, the integrations API and the connections
  API, alongside the Immuta CLI, a webhook event surface and a Terraform provider.'
image: https://www.immuta.com/wp-content/uploads/2024/10/favicon.png
layout: provider
mcp_servers:
- description: Remote MCP server at documentation.immuta.com over HTTP; 4 tools listed.
  name: Immuta MCP Server
  slug: immuta-documentation
modified: '2026-08-01'
name: Immuta
nav: Providers
network: true
overview: 'Immuta publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Access Request API, Asset API, Auth API, and 9 more. Tagged areas include Company, Data Governance, Data Access Control, Data Security, and Privacy.


  The Immuta catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Immuta''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, changelog, authentication, and 39 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Immuta API Rules
  rule_count: 73
  severity_counts:
    error: 58
    hint: 0
    info: 4
    warn: 11
  slug: immuta-rules
score:
  band: strong
  composite: 60.9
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
    base: 58.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.88
  coverage:
    artifact_dirs: 37
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 64.6
    developer_ergonomics: 66.9
    discoverability: 75.0
    operational_transparency: 42.9
  previous_composite: 60.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: first-party
    skills: derived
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
screenshot: https://apis.io/screenshots/immuta/immuta-2026-08-07T170630.png
security:
- kind: authentication
  name: Immuta Authentication
  slug: immuta-authentication
  summary_line: http/apiKey · 3 schemes
- kind: domain-security
  name: Immuta Domain Security
  slug: immuta-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Immuta Vulnerability Disclosure
  slug: immuta-vulnerability-disclosure
  summary_line: Bugcrowd
- kind: trust-center
  name: Immuta Trust Center
  slug: immuta-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
skill_count: 5
skills:
- name: Publish an Immuta data product
  slug: immuta-publish-a-data-product
  url: https://artifacts.apis.io/immuta/skills/immuta-publish-a-data-product.md
- name: Request an Immuta masking exception
  slug: immuta-request-a-masking-exception
  url: https://artifacts.apis.io/immuta/skills/immuta-request-a-masking-exception.md
- name: Request access to an Immuta data product
  slug: immuta-request-access-to-a-data-product
  url: https://artifacts.apis.io/immuta/skills/immuta-request-access-to-a-data-product.md
- name: Review and determine Immuta access requests
  slug: immuta-review-and-approve-access-requests
  url: https://artifacts.apis.io/immuta/skills/immuta-review-and-approve-access-requests.md
- name: Subscribe to Immuta events with webhooks
  slug: immuta-subscribe-to-immuta-events
  url: https://artifacts.apis.io/immuta/skills/immuta-subscribe-to-immuta-events.md
slug: immuta
tags:
- Company
- Data Governance
- Data Access Control
- Data Security
- Privacy
- Policy Management
- Data Marketplace
- Compliance
- Snowflake
- Databricks
- Analytics
- Agentic Data Access
website: https://www.immuta.com/
---
