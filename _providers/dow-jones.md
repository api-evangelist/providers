---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.5
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 87
  human_in_the_loop: 0
  name: Dow Jones Agentic Access
  operation_count: 218
  slug: dow-jones-agentic-access
  summary_line: 218 operations · 87 acting
api_count: 17
apis:
- description: Snapshots, Streams, Time Series, and Explain endpoints for bulk and streaming access to the Factiva news archive (33,000+ sources). Streams delivers events over Google Cloud Pub/Sub subscriptions. Aut
  name: Factiva Analytics APIs
  slug: factiva-analytics
- description: Retrieval endpoint for grounding generative-AI applications (RAG) in licensed Factiva content. No public OpenAPI is published; access requires a Factiva Retrieval agreement.
  name: Factiva Retrieval API
  slug: factiva-retrieval-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The Alert API allows clients to interact with alerts that have been raised through continuous monitoring.
  name: Dow Jones Alert API
  slug: dow-jones-alert-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The Alert Export API allows clients to export details of alerts, alert evidence and alert activities.
  name: Dow Jones Alert Export API
  slug: dow-jones-alert-export-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: Fetch a news article by id, or stream news articles linked to an entity as JSON-L.
  name: Dow Jones Articles API
  slug: dow-jones-articles-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The Assessment API allows clients to create and interact with assessments.
  name: Dow Jones Assessment API
  slug: dow-jones-assessment-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The Assessment Export API allows clients to export details of assessments, assessment evidence and assessment activities.
  name: Dow Jones Assessment Export API
  slug: dow-jones-assessment-export-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The Attachment API allows clients to upload attachment files to alerts
  name: Dow Jones Attachment API
  slug: dow-jones-attachment-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The Calendar Events API from Dow Jones — 4 operation(s) for calendar events.
  name: Dow Jones Calendar Events API
  slug: dow-jones-calendar-events-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The Calendar Taxonomy API from Dow Jones — 15 operation(s) for calendar taxonomy.
  name: Dow Jones Calendar Taxonomy API
  slug: dow-jones-calendar-taxonomy-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The Client Delete endpoint allows clients to hard delete client records in the system.
  name: Dow Jones Client Delete API
  slug: dow-jones-client-delete-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The Client Import API allows clients to bulk load client records representing entities to be screened as part of continuous monitoring.
  name: Dow Jones Client Import API
  slug: dow-jones-client-import-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: Operations to retrieve the Connection Details of a R&C Profile
  name: Dow Jones Connection Details API
  slug: dow-jones-connection-details-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The Content API from Dow Jones — 17 operation(s) for content.
  name: Dow Jones Content API
  slug: dow-jones-content-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The Content Search API from Dow Jones — 1 operation(s) for content search.
  name: Dow Jones Content Search API
  slug: dow-jones-content-search-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: Operations related to the custom sources
  name: Dow Jones Custom Sources API
  slug: dow-jones-custom-sources-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: Default section
  name: Dow Jones Default API
  slug: dow-jones-default-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The Disposition API allows clients to create, retrieve, update and delete historical dispositions representing prior adjudication decisions.
  name: Dow Jones Disposition API
  slug: dow-jones-disposition-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The Editions API from Dow Jones — 2 operation(s) for editions.
  name: Dow Jones Editions API
  slug: dow-jones-editions-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The Entity API allows clients to retrieve details of and reconcile entities (i.e. clients, risk profiles and internal list entities) stored in the system.
  name: Dow Jones Entity API
  slug: dow-jones-entity-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The Excel Export API allows clients to create Excel spreadsheets containing client screening results and evidence.
  name: Dow Jones Excel Export API
  slug: dow-jones-excel-export-api
- baseURL: https://api-thirdparty.riskcenter.dowjones.com
  baseurl_source: contract
  description: The Field API from Dow Jones — 2 operation(s) for field.
  name: Dow Jones Field API
  slug: dow-jones-field-api
- baseURL: https://api-thirdparty.riskcenter.dowjones.com
  baseurl_source: contract
  description: The File API from Dow Jones — 2 operation(s) for file.
  name: Dow Jones File API
  slug: dow-jones-file-api
- baseURL: https://api-thirdparty.riskcenter.dowjones.com
  baseurl_source: contract
  description: The Group API from Dow Jones — 1 operation(s) for group.
  name: Dow Jones Group API
  slug: dow-jones-group-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: Operations to retrieve R&C Images
  name: Dow Jones Images API
  slug: dow-jones-images-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The IPO Calendar Events API from Dow Jones — 2 operation(s) for ipo calendar events.
  name: Dow Jones IPO Calendar Events API
  slug: dow-jones-ipo-calendar-events-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The IPO Calendar Taxonomy API from Dow Jones — 4 operation(s) for ipo calendar taxonomy.
  name: Dow Jones IPO Calendar Taxonomy API
  slug: dow-jones-ipo-calendar-taxonomy-api
- baseURL: https://api-thirdparty.riskcenter.dowjones.com
  baseurl_source: contract
  description: The List API from Dow Jones — 2 operation(s) for list.
  name: Dow Jones List API
  slug: dow-jones-list-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The List API allows clients to bulk load internal list entities into the Screening system.
  name: Dow Jones List Import API
  slug: dow-jones-list-import-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The Newsletters API from Dow Jones — 2 operation(s) for newsletters.
  name: Dow Jones Newsletters API
  slug: dow-jones-newsletters-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The PDF Export API allows clients to create PDF documents of Alerts, Assessments and Searches.
  name: Dow Jones PDF Export API
  slug: dow-jones-pdf-export-api
- baseURL: https://api-thirdparty.riskcenter.dowjones.com
  baseurl_source: contract
  description: The Process API from Dow Jones — 1 operation(s) for process.
  name: Dow Jones Process API
  slug: dow-jones-process-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: Operations to retrieve R&C Profiles
  name: Dow Jones Profiles API
  slug: dow-jones-profiles-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The Revisions API from Dow Jones — 1 operation(s) for revisions.
  name: Dow Jones Revisions API
  slug: dow-jones-revisions-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: APIs for screening and monitoring third parties against Dow Jones Risk & Compliance data.
  name: Dow Jones Risk and Compliance Screening and Monitoring API
  slug: dow-jones-risk-and-compliance-screening-and-monitoring-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The Risk and Compliance search API from Dow Jones — 1 operation(s) for risk and compliance search.
  name: Dow Jones Risk and Compliance search API
  slug: dow-jones-risk-and-compliance-search-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The Risk and Compliance - Taxonomy API from Dow Jones — 1 operation(s) for risk and compliance - taxonomy.
  name: Dow Jones Risk and Compliance - Taxonomy API
  slug: dow-jones-risk-and-compliance-taxonomy-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: API
  name: Dow Jones Risk Reports API
  slug: dow-jones-risk-reports-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The Search API allows clients to run ad-hoc, low-latency searches. Results from searches are not persisted in the system.
  name: Dow Jones Search API
  slug: dow-jones-search-api
- baseURL: https://api-thirdparty.riskcenter.dowjones.com
  baseurl_source: contract
  description: The ThirdPartyProperties API from Dow Jones — 3 operation(s) for thirdpartyproperties.
  name: Dow Jones Third Party Properties API
  slug: dow-jones-thirdpartyproperties-api
- baseURL: https://api-thirdparty.riskcenter.dowjones.com
  baseurl_source: contract
  description: The ThirdPartyScreening API from Dow Jones — 2 operation(s) for thirdpartyscreening.
  name: Dow Jones Third Party Screening API
  slug: dow-jones-thirdpartyscreening-api
- baseURL: https://api-thirdparty.riskcenter.dowjones.com
  baseurl_source: contract
  description: The ThirdPartyScreeningTypes API from Dow Jones — 2 operation(s) for thirdpartyscreeningtypes.
  name: Dow Jones Third Party Screening Types API
  slug: dow-jones-thirdpartyscreeningtypes-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: Operations related to the transactions
  name: Dow Jones Transaction API
  slug: dow-jones-transaction-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The User API allows clients to import and manage user accounts in the system.
  name: Dow Jones User API
  slug: dow-jones-user-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The Versions API from Dow Jones — 1 operation(s) for versions.
  name: Dow Jones Versions API
  slug: dow-jones-versions-api
- description: 'The original Factiva integration surface, in production since 2000 and still published: an XML/SOAP 1.1 web-service suite exposing Search, Retrieval, Taxonomy, Membership, Registration, Newsstand, Tra'
  name: Factiva Developer Kit (SOAP)
  slug: factiva-developer-kit
- baseURL: https://api.dowjones.com/alpha
  baseurl_source: declared
  description: The Business Unit API from Dow Jones — 1 operation(s) for business unit.
  name: Dow Jones Business Unit API
  slug: dow-jones-business-unit-api
- baseURL: https://api.dowjones.com/alpha
  baseurl_source: declared
  description: The Content Collections API from Dow Jones — 2 operation(s) for content collections.
  name: Dow Jones Content Collections API
  slug: dow-jones-content-collections-api
- baseURL: https://api.dowjones.com/alpha
  baseurl_source: declared
  description: The Third Party API from Dow Jones — 2 operation(s) for third party.
  name: Dow Jones Third Party API
  slug: dow-jones-third-party-api
artifact_total: 80
asyncapis:
- description: ''
  name: Dow Jones Riskcenter Third Party Webhooks
  slug: dow-jones-riskcenter-third-party-webhooks
collections:
- collection_type: open
  name: Advanced Screening and Monitoring API
  slug: open-dow-jones-advanced-screening-and-monitoring-api
- collection_type: open
  name: Calendar Live API
  slug: open-dow-jones-calendar-live-api
- collection_type: open
  name: API for Search realtime Content resource
  slug: open-dow-jones-company-news-radar-api
- collection_type: open
  name: Content API
  slug: open-dow-jones-content-api-swagger
- collection_type: open
  name: Risk & Compliance Risk Reports
  slug: open-dow-jones-due-diligence-reports-api
- collection_type: open
  name: DJ Factiva Newsletters API
  slug: open-dow-jones-newsletters-api
- collection_type: open
  name: Content API Endpoint to Retrieve Article
  slug: open-dow-jones-newswires-content-api
- collection_type: open
  name: Dow Jones Newswires Real-time API
  slug: open-dow-jones-newswires-real-time-api
- collection_type: open
  name: Dow Jones Risk and Compliance Profile Version History API
  slug: open-dow-jones-profile-version-history-api
- collection_type: open
  name: Dow Jones R&C Profile API
  slug: open-dow-jones-risk-profiles-api
- collection_type: open
  name: Risk and Compliance APIs
  slug: open-dow-jones-risk-search-api
- collection_type: open
  name: Risk and Compliance Taxonomy API
  slug: open-dow-jones-risk-taxonomy-api
- collection_type: open
  name: RiskCenter Third Party Platform API 0.1
  slug: open-dow-jones-riskcenter-third-party-api-0-1
- collection_type: open
  name: RiskCenter Third Party Platform API 0.2
  slug: open-dow-jones-riskcenter-third-party-api-0-2
- collection_type: open
  name: Screening and Monitoring API
  slug: open-dow-jones-screening-and-monitoring-api
- collection_type: open
  name: Screening and Monitoring Private Lists API
  slug: open-dow-jones-screening-and-monitoring-private-lists-api
- collection_type: open
  name: Top Stories API
  slug: open-dow-jones-top-stories-api
common:
- group: other
  href: https://artifacts.apis.io/dow-jones/capabilities/dow-jones-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/dow-jones-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/dow-jones/overlays/dow-jones-screening-and-monitoring-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dow-jones-screening-and-monitoring-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dow-jones/overlays/dow-jones-screening-and-monitoring-private-lists-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dow-jones-screening-and-monitoring-private-lists-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dow-jones/overlays/dow-jones-advanced-screening-and-monitoring-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dow-jones-advanced-screening-and-monitoring-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dow-jones/overlays/dow-jones-risk-search-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dow-jones-risk-search-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dow-jones/overlays/dow-jones-risk-profiles-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dow-jones-risk-profiles-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dow-jones/overlays/dow-jones-risk-taxonomy-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dow-jones-risk-taxonomy-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dow-jones/overlays/dow-jones-profile-version-history-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dow-jones-profile-version-history-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dow-jones/overlays/dow-jones-due-diligence-reports-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dow-jones-due-diligence-reports-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dow-jones/overlays/dow-jones-riskcenter-third-party-api-0-2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dow-jones-riskcenter-third-party-api-0-2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dow-jones/overlays/dow-jones-newswires-real-time-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dow-jones-newswires-real-time-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dow-jones/overlays/dow-jones-top-stories-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dow-jones-top-stories-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dow-jones/overlays/dow-jones-calendar-live-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dow-jones-calendar-live-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dow-jones/overlays/dow-jones-newswires-content-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dow-jones-newswires-content-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dow-jones/overlays/dow-jones-content-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dow-jones-content-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dow-jones/overlays/dow-jones-newsletters-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dow-jones-newsletters-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dow-jones/overlays/dow-jones-company-news-radar-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dow-jones-company-news-radar-api-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.dowjones.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.dowjones.com/documents
- group: docs
  title: ''
  type: APIReference
  url: https://developer.dowjones.com/documents/site-docs-getting_started-api_essentials
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.dowjones.com/documents/site-docs-getting_started
- group: operate
  title: ''
  type: Support
  url: https://developer.dowjones.com/support
- group: start
  title: ''
  type: SignUp
  url: https://developer.dowjones.com/request-trial/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dowjones.com/legal-notices/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dowjones.com/privacy-notice/
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/dj-cse/workspace/devportal-factiva-products
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/dj-cse/workspace/devportal-r-c-products
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/dj-cse/workspace/devportal-newswires-products
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dowjones
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dow-jones
- group: other
  title: ''
  type: XProfile
  url: https://x.com/dowjones
- group: company
  title: ''
  type: Website
  url: https://www.dowjones.com/
- group: company
  title: ''
  type: Blog
  url: https://www.dowjones.com/press-room/feed/
- group: auth
  href: https://artifacts.apis.io/dow-jones/authentication/dow-jones-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dow-jones-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dow-jones/scopes/dow-jones-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/dow-jones-scopes.yml
- group: agent
  href: https://artifacts.apis.io/dow-jones/agentic-access/dow-jones-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dow-jones-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dow-jones/security/dow-jones-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dow-jones-domain-security.yml
- group: build
  href: https://artifacts.apis.io/dow-jones/packages/dow-jones-packages.yml
  title: ''
  type: Packages
  url: packages/dow-jones-packages.yml
- group: build
  href: https://artifacts.apis.io/dow-jones/packages/dow-jones-packages.yml
  title: ''
  type: SDKs
  url: packages/dow-jones-packages.yml
- group: agent
  href: https://artifacts.apis.io/dow-jones/well-known/dow-jones-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dow-jones-well-known.yml
- group: agent
  href: https://artifacts.apis.io/dow-jones/mcp/dow-jones-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/dow-jones-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dow-jones/llms/dow-jones-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dow-jones-llms.txt
- group: design
  href: https://artifacts.apis.io/dow-jones/conformance/dow-jones-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dow-jones-conformance.yml
- group: design
  href: https://artifacts.apis.io/dow-jones/errors/dow-jones-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dow-jones-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dow-jones/lifecycle/dow-jones-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dow-jones-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.dowjones.com/documents/site-docs-getting_started-deprecation_and_sunset_policies
- group: operate
  href: https://artifacts.apis.io/dow-jones/changelog/dow-jones-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dow-jones-changelog.yml
- group: design
  href: https://artifacts.apis.io/dow-jones/conventions/dow-jones-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dow-jones-conventions.yml
- group: design
  href: https://artifacts.apis.io/dow-jones/data-model/dow-jones-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dow-jones-data-model.yml
- group: design
  href: https://artifacts.apis.io/dow-jones/asyncapi/dow-jones-riskcenter-third-party-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/dow-jones-riskcenter-third-party-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/dow-jones/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/dow-jones/rate-limits/dow-jones-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dow-jones-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dow-jones/plans/dow-jones-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dow-jones-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/dow-jones/security/dow-jones-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dow-jones-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dow-jones/security/dow-jones-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/dow-jones-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dow-jones/security/dow-jones-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/dow-jones-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/dow-jones/security/dow-jones-trust-center.yml
  title: ''
  type: Compliance
  url: security/dow-jones-trust-center.yml
- group: other
  href: https://artifacts.apis.io/dow-jones/privacy/dow-jones-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dow-jones-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dow-jones/compliance/dow-jones-compliance.yml
  title: ''
  type: Attestations
  url: compliance/dow-jones-compliance.yml
created: '2026-05-05'
description: Dow Jones is a financial news and information company, publisher of The Wall Street Journal, Barron's, MarketWatch, and Dow Jones Newswires, and operator of the Factiva news archive and the Risk & Compliance data business. Its Developer Platform (developer.dowjones.com) publishes REST APIs for entity screening and monitoring, third-party risk, due-diligence reports, risk profile search, and news content (Newswires real-time search, top stories, calendars, newsletters), secured by the Dow Jones Identity Service (OAuth 2.0 / OIDC) or Factiva user keys.
finops:
- has_sources: true
  method: derived
  name: Dow Jones Finops
  primary_unit: ''
  service_category: ''
  slug: dow-jones-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dow-jones.png
layout: provider
modified: '2026-08-13'
name: Dow Jones
nav: Providers
network: true
overview: 'Dow Jones publishes 17 API contracts, indexed on the [APIs.io](https://apis.io/) network as 49 APIs, including Alert API, Alert Export API, Articles API, and 46 more. Tagged areas include Finance, Market Data, News, Publishing, and Risk and Compliance.


  The Dow Jones catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Dow Jones'' developer surface includes documentation, API reference, getting-started guide, support, signup flow, engineering blog, authentication, and 52 more developer resources.'
plans:
- name: Dow Jones Plans Pricing
  plan_count: 0
  slug: dow-jones-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 3
  name: Dow Jones Rate Limits
  slug: dow-jones-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Dow Jones API Rules
  rule_count: 50
  severity_counts:
    error: 31
    hint: 0
    info: 5
    warn: 14
  slug: dow-jones-rules
scopes:
- name: Dow Jones Scopes
  scope_count: 7
  slug: dow-jones-scopes
  summary_line: 7 scopes · authorizationCode/implicit/password/jwt-bearer/refresh_token
score:
  band: strong
  composite: 64.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.57
      facet: regulatory
      mean: 20.6
      score: 44.4
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 58.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.38
  coverage:
    artifact_dirs: 39
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 31.8
    contract_quality: 58.3
    developer_ergonomics: 75.6
    discoverability: 78.6
    operational_transparency: 71.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 64.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 67.4
      derived: 0
      marker_coverage: 0.0
      total: 46
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 44.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/dow-jones/dow-jones-2026-06-20T180210.png
security:
- kind: authentication
  name: Dow Jones Authentication
  slug: dow-jones-authentication
  summary_line: oauth2/http bearer/apiKey · 5 schemes
- kind: domain-security
  name: Dow Jones Domain Security
  slug: dow-jones-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Dow Jones Vulnerability Disclosure
  slug: dow-jones-vulnerability-disclosure
  summary_line: Bugcrowd · contact published
- kind: trust-center
  name: Dow Jones Trust Center
  slug: dow-jones-trust-center
  summary_line: ISO/IEC 27001, ISAE 3000 (Revised) — Sanctions Assurance
skill_count: 3
skills:
- name: Onboard and monitor a third party in RiskCenter
  slug: dow-jones-onboard-third-party
- name: Screen entities against Dow Jones Risk & Compliance data
  slug: dow-jones-screen-entities
- name: Search Risk & Compliance profiles and retrieve details
  slug: dow-jones-search-risk-profiles
slug: dow-jones
tags:
- Finance
- Market Data
- News
- Publishing
- Risk and Compliance
- Screening
- Due Diligence
- Media Monitoring
website: https://www.dowjones.com/
---
