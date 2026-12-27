---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: Bloomberg AIM Agentic Access
  operation_count: 48
  slug: bloomberg-aim-agentic-access
  summary_line: 48 operations · 22 acting
api_count: 3
apis:
- description: Server API delivers real-time market data, historical data, premium reference data, and calculation tools from the Bloomberg Terminal into front-office applications.
  name: Bloomberg Server API (SAPI)
  slug: bloomberg-server-api
- baseURL: https://api.bloomberg.com/eap
  baseurl_source: declared
  description: Query available broker strategies and parameters
  name: Bloomberg AIM Broker Strategies API
  slug: bloomberg-aim-broker-strategies-api
- baseURL: https://api.bloomberg.com/eap
  baseurl_source: declared
  description: Browse available data catalogs and their contents
  name: Bloomberg AIM Catalogs API
  slug: bloomberg-aim-catalogs-api
- baseURL: https://api.bloomberg.com/eap
  baseurl_source: declared
  description: Access completed data distributions and downloads
  name: Bloomberg AIM Distributions API
  slug: bloomberg-aim-distributions-api
- baseURL: https://api.bloomberg.com/eap
  baseurl_source: declared
  description: Manage field lists for data requests
  name: Bloomberg AIM Field Lists API
  slug: bloomberg-aim-field-lists-api
- baseURL: https://api.bloomberg.com/eap
  baseurl_source: declared
  description: Search and discover available data fields
  name: Bloomberg AIM Field Search API
  slug: bloomberg-aim-field-search-api
- baseURL: https://api.bloomberg.com/eap
  baseurl_source: declared
  description: Track order and route fills
  name: Bloomberg AIM Fills API
  slug: bloomberg-aim-fills-api
- baseURL: https://api.bloomberg.com/eap
  baseurl_source: declared
  description: Request historical end-of-day or intraday data
  name: Bloomberg AIM Historical Data API
  slug: bloomberg-aim-historical-data-api
- baseURL: https://api.bloomberg.com/eap
  baseurl_source: declared
  description: Search for securities and instruments
  name: Bloomberg AIM Instruments API
  slug: bloomberg-aim-instruments-api
- baseURL: https://api.bloomberg.com/eap
  baseurl_source: declared
  description: Request intraday tick or bar data
  name: Bloomberg AIM Intraday Data API
  slug: bloomberg-aim-intraday-data-api
- baseURL: https://api.bloomberg.com/eap
  baseurl_source: declared
  description: Create, modify, and manage orders
  name: Bloomberg AIM Orders API
  slug: bloomberg-aim-orders-api
- baseURL: https://api.bloomberg.com/eap
  baseurl_source: declared
  description: Request reference (static) data for securities
  name: Bloomberg AIM Reference Data API
  slug: bloomberg-aim-reference-data-api
- baseURL: https://api.bloomberg.com/eap
  baseurl_source: declared
  description: Access request reply data
  name: Bloomberg AIM Replies API
  slug: bloomberg-aim-replies-api
- baseURL: https://api.bloomberg.com/eap
  baseurl_source: declared
  description: Create and manage data requests
  name: Bloomberg AIM Requests API
  slug: bloomberg-aim-requests-api
- baseURL: https://api.bloomberg.com/eap
  baseurl_source: declared
  description: Create, modify, and manage routes to brokers
  name: Bloomberg AIM Routes API
  slug: bloomberg-aim-routes-api
- baseURL: https://api.bloomberg.com/eap
  baseurl_source: declared
  description: Manage EMSX teams and assignments
  name: Bloomberg AIM Teams API
  slug: bloomberg-aim-teams-api
- baseURL: https://api.bloomberg.com/eap
  baseurl_source: declared
  description: Configure scheduling triggers for data delivery
  name: Bloomberg AIM Triggers API
  slug: bloomberg-aim-triggers-api
- baseURL: https://api.bloomberg.com/eap
  baseurl_source: declared
  description: Manage security universes for data requests
  name: Bloomberg AIM Universes API
  slug: bloomberg-aim-universes-api
artifact_total: 389
collections:
- collection_type: postman
  name: Bloomberg Data License API (HAPI) Broker Strategies API
  slug: postman-bloomberg-aim-broker-strategies-api
- collection_type: postman
  name: Bloomberg Data License API (HAPI) Broker Strategies Catalogs API
  slug: postman-bloomberg-aim-catalogs-api
- collection_type: postman
  name: Bloomberg Data License API (HAPI) Broker Strategies Distributions API
  slug: postman-bloomberg-aim-distributions-api
- collection_type: postman
  name: Bloomberg Data License API (HAPI) Broker Strategies Field Lists API
  slug: postman-bloomberg-aim-field-lists-api
- collection_type: postman
  name: Bloomberg Data License API (HAPI) Broker Strategies Field Search API
  slug: postman-bloomberg-aim-field-search-api
- collection_type: postman
  name: Bloomberg Data License API (HAPI) Broker Strategies Fills API
  slug: postman-bloomberg-aim-fills-api
- collection_type: postman
  name: Bloomberg Data License API (HAPI) Broker Strategies Historical Data API
  slug: postman-bloomberg-aim-historical-data-api
- collection_type: postman
  name: Bloomberg Data License API (HAPI) Broker Strategies Instruments API
  slug: postman-bloomberg-aim-instruments-api
- collection_type: postman
  name: Bloomberg Data License API (HAPI) Broker Strategies Intraday Data API
  slug: postman-bloomberg-aim-intraday-data-api
- collection_type: postman
  name: Bloomberg Data License API (HAPI) Broker Strategies Orders API
  slug: postman-bloomberg-aim-orders-api
- collection_type: postman
  name: Bloomberg Data License API (HAPI) Broker Strategies Reference Data API
  slug: postman-bloomberg-aim-reference-data-api
- collection_type: postman
  name: Bloomberg Data License API (HAPI) Broker Strategies Replies API
  slug: postman-bloomberg-aim-replies-api
- collection_type: postman
  name: Bloomberg Data License API (HAPI) Broker Strategies Requests API
  slug: postman-bloomberg-aim-requests-api
- collection_type: postman
  name: Bloomberg Data License API (HAPI) Broker Strategies Routes API
  slug: postman-bloomberg-aim-routes-api
- collection_type: postman
  name: Bloomberg Data License API (HAPI) Broker Strategies Teams API
  slug: postman-bloomberg-aim-teams-api
- collection_type: postman
  name: Bloomberg Data License API (HAPI) Broker Strategies Triggers API
  slug: postman-bloomberg-aim-triggers-api
- collection_type: postman
  name: Bloomberg Data License API (HAPI) Broker Strategies Universes API
  slug: postman-bloomberg-aim-universes-api
- collection_type: open
  name: Bloomberg Data License API (HAPI) Broker Strategies API
  slug: open-bloomberg-aim-broker-strategies-api
- collection_type: open
  name: Bloomberg Data License API (HAPI) Broker Strategies Catalogs API
  slug: open-bloomberg-aim-catalogs-api
- collection_type: open
  name: Bloomberg Data License API (HAPI) Broker Strategies Distributions API
  slug: open-bloomberg-aim-distributions-api
- collection_type: open
  name: Bloomberg Data License API (HAPI) Broker Strategies Field Lists API
  slug: open-bloomberg-aim-field-lists-api
- collection_type: open
  name: Bloomberg Data License API (HAPI) Broker Strategies Field Search API
  slug: open-bloomberg-aim-field-search-api
- collection_type: open
  name: Bloomberg Data License API (HAPI) Broker Strategies Fills API
  slug: open-bloomberg-aim-fills-api
- collection_type: open
  name: Bloomberg Data License API (HAPI) Broker Strategies Historical Data API
  slug: open-bloomberg-aim-historical-data-api
- collection_type: open
  name: Bloomberg Data License API (HAPI) Broker Strategies Instruments API
  slug: open-bloomberg-aim-instruments-api
- collection_type: open
  name: Bloomberg Data License API (HAPI) Broker Strategies Intraday Data API
  slug: open-bloomberg-aim-intraday-data-api
- collection_type: open
  name: Bloomberg Data License API (HAPI) Broker Strategies Orders API
  slug: open-bloomberg-aim-orders-api
- collection_type: open
  name: Bloomberg Data License API (HAPI) Broker Strategies Reference Data API
  slug: open-bloomberg-aim-reference-data-api
- collection_type: open
  name: Bloomberg Data License API (HAPI) Broker Strategies Replies API
  slug: open-bloomberg-aim-replies-api
- collection_type: open
  name: Bloomberg Data License API (HAPI) Broker Strategies Requests API
  slug: open-bloomberg-aim-requests-api
- collection_type: open
  name: Bloomberg Data License API (HAPI) Broker Strategies Routes API
  slug: open-bloomberg-aim-routes-api
- collection_type: open
  name: Bloomberg Data License API (HAPI) Broker Strategies Teams API
  slug: open-bloomberg-aim-teams-api
- collection_type: open
  name: Bloomberg Data License API (HAPI) Broker Strategies Triggers API
  slug: open-bloomberg-aim-triggers-api
- collection_type: open
  name: Bloomberg Data License API (HAPI) Broker Strategies Universes API
  slug: open-bloomberg-aim-universes-api
- collection_type: open
  name: Bloomberg Data License API (HAPI)
  slug: open-bloomberg-data-license-api
- collection_type: open
  name: Bloomberg EMSX API
  slug: open-bloomberg-emsx-api
- collection_type: open
  name: Bloomberg HTTP API
  slug: open-bloomberg-http-api
common:
- group: build
  href: https://artifacts.apis.io/bloomberg-aim/packages/bloomberg-aim-packages.yml
  title: ''
  type: Packages
  url: packages/bloomberg-aim-packages.yml
- group: design
  href: https://artifacts.apis.io/bloomberg-aim/rules/bloomberg-aim-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/bloomberg-aim-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/bloomberg-aim/rules/bloomberg-aim-rules.yml
  title: ''
  type: Spectral
  url: rules/bloomberg-aim-rules.yml
- group: design
  href: https://artifacts.apis.io/bloomberg-aim/rules/bloomberg-aim-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/bloomberg-aim-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/bloomberg-aim/json-ld/bloomberg-http-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bloomberg-http-context.jsonld
- group: design
  href: https://artifacts.apis.io/bloomberg-aim/json-ld/bloomberg-emsx-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bloomberg-emsx-context.jsonld
- group: design
  href: https://artifacts.apis.io/bloomberg-aim/json-ld/bloomberg-data-license-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bloomberg-data-license-context.jsonld
- group: design
  href: https://artifacts.apis.io/bloomberg-aim/json-ld/bloomberg-aim-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bloomberg-aim-context.jsonld
- group: design
  href: https://artifacts.apis.io/bloomberg-aim/vocabulary/bloomberg-aim-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bloomberg-aim-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bloomberg-aim/data-model/bloomberg-aim-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bloomberg-aim-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://www.bloomberg.com/responsible-disclosure
- group: design
  href: https://artifacts.apis.io/bloomberg-aim/errors/bloomberg-aim-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bloomberg-aim-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bloomberg-aim/conformance/bloomberg-aim-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bloomberg-aim-conformance.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-aim/well-known/bloomberg-aim-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-aim-security.txt
- group: auth
  href: https://artifacts.apis.io/bloomberg-aim/well-known/bloomberg-aim-bloomberg-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-aim-bloomberg-security.txt
- group: agent
  href: https://artifacts.apis.io/bloomberg-aim/well-known/bloomberg-aim-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bloomberg-aim-well-known.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-aim/hosts/bloomberg-aim-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bloomberg-aim-hosts.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-aim/vendors/bloomberg-aim-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bloomberg-aim-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-aim/plans/bloomberg-aim-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bloomberg-aim-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bloomberg-aim/rate-limits/bloomberg-aim-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bloomberg-aim-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-aim/finops/bloomberg-aim-finops.yml
  title: ''
  type: FinOps
  url: finops/bloomberg-aim-finops.yml
- group: company
  title: ''
  type: Website
  url: https://bloomberg.com
- group: other
  href: https://artifacts.apis.io/bloomberg-aim/capabilities/bloomberg-aim-capability-edges.yml
  title: Bloomberg AIM Business Capability Map
  type: CapabilityMap
  url: capabilities/bloomberg-aim-capability-edges.yml
- group: other
  title: Bloomberg
  type: ParentCompany
  url: https://apis.io/providers/bloomberg/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/bloomberg/blpapi-http/issues
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/bloomberg/.github/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/bloomberg/blpapi-http/blob/develop/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/bloomberg/blpapi-http/blob/develop/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/bloomberg-aim/overview
- group: agent
  href: https://artifacts.apis.io/bloomberg-aim/agentic-access/bloomberg-aim-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bloomberg-aim-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-aim/security/bloomberg-aim-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bloomberg-aim-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-aim/security/bloomberg-aim-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomberg-aim-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-aim/authentication/bloomberg-aim-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bloomberg-aim-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-aim/scopes/bloomberg-aim-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bloomberg-aim-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://developer.bloomberg.com/
- group: docs
  title: ''
  type: Documentation
  url: https://bloomberg.github.io/blpapi-docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://data.bloomberglp.com/professional/sites/10/2017/03/BLPAPI-Core-Developer-Guide.pdf
- group: start
  title: ''
  type: Console
  url: https://console.bloomberg.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bloomberg.com/notices/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bloomberg.com/notices/
- group: company
  title: ''
  type: Blog
  url: https://www.bloomberg.com/company/stories/category/tech-at-bloomberg/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bloomberg
- group: build
  title: ''
  type: SDKs
  url: https://github.com/bloomberg/blpapi-node
- group: commercial
  href: https://artifacts.apis.io/bloomberg-aim/terms/bloomberg-aim-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bloomberg-aim-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-aim/eligibility/bloomberg-aim-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bloomberg-aim-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bloomberg-aim/ai-preferences/bloomberg-aim-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bloomberg-aim-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-aim/data-license/bloomberg-aim-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bloomberg-aim-data-license.yml
created: '2024-01-15'
description: Bloomberg's Asset and Investment Manager (AIM) is a comprehensive buy-side solution offering global, multi-asset capabilities for portfolio management, trading, compliance, and operations. Bloomberg provides a suite of developer APIs including BLPAPI, Server API, and the Hypermedia API for programmatic access to market data, analytics, and enterprise services.
examples:
- key_count: 1
  name: Bloomberg Data License Catalog Collection Example
  slug: bloomberg-data-license-catalog-collection-example
- key_count: 4
  name: Bloomberg Data License Catalog Example
  slug: bloomberg-data-license-catalog-example
- key_count: 9
  name: Bloomberg Data License Data Request Example
  slug: bloomberg-data-license-data-request-example
- key_count: 1
  name: Bloomberg Data License Dataset Collection Example
  slug: bloomberg-data-license-dataset-collection-example
- key_count: 5
  name: Bloomberg Data License Dataset Example
  slug: bloomberg-data-license-dataset-example
- key_count: 1
  name: Bloomberg Data License Distribution Collection Example
  slug: bloomberg-data-license-distribution-collection-example
- key_count: 5
  name: Bloomberg Data License Distribution Example
  slug: bloomberg-data-license-distribution-example
- key_count: 1
  name: Bloomberg Data License Error Example
  slug: bloomberg-data-license-error-example
- key_count: 1
  name: Bloomberg Data License Field Collection Example
  slug: bloomberg-data-license-field-collection-example
- key_count: 5
  name: Bloomberg Data License Field Example
  slug: bloomberg-data-license-field-example
- key_count: 1
  name: Bloomberg Data License Field List Collection Example
  slug: bloomberg-data-license-field-list-collection-example
- key_count: 4
  name: Bloomberg Data License Field List Create Example
  slug: bloomberg-data-license-field-list-create-example
- key_count: 4
  name: Bloomberg Data License Field List Example
  slug: bloomberg-data-license-field-list-example
- key_count: 1
  name: Bloomberg Data License Reply Collection Example
  slug: bloomberg-data-license-reply-collection-example
- key_count: 2
  name: Bloomberg Data License Reply Data Example
  slug: bloomberg-data-license-reply-data-example
- key_count: 5
  name: Bloomberg Data License Reply Example
  slug: bloomberg-data-license-reply-example
- key_count: 1
  name: Bloomberg Data License Request Collection Example
  slug: bloomberg-data-license-request-collection-example
- key_count: 8
  name: Bloomberg Data License Request Create Example
  slug: bloomberg-data-license-request-create-example
- key_count: 3
  name: Bloomberg Data License Security Identifier Example
  slug: bloomberg-data-license-security-identifier-example
- key_count: 1
  name: Bloomberg Data License Trigger Collection Example
  slug: bloomberg-data-license-trigger-collection-example
- key_count: 6
  name: Bloomberg Data License Trigger Create Example
  slug: bloomberg-data-license-trigger-create-example
- key_count: 7
  name: Bloomberg Data License Trigger Example
  slug: bloomberg-data-license-trigger-example
- key_count: 1
  name: Bloomberg Data License Universe Collection Example
  slug: bloomberg-data-license-universe-collection-example
- key_count: 5
  name: Bloomberg Data License Universe Create Example
  slug: bloomberg-data-license-universe-create-example
- key_count: 5
  name: Bloomberg Data License Universe Example
  slug: bloomberg-data-license-universe-example
- key_count: 2
  name: Bloomberg Emsx Assign Trader Request Example
  slug: bloomberg-emsx-assign-trader-request-example
- key_count: 0
  name: Bloomberg Emsx Create Order And Route Request Example
  slug: bloomberg-emsx-create-order-and-route-request-example
- key_count: 3
  name: Bloomberg Emsx Create Order And Route Response Example
  slug: bloomberg-emsx-create-order-and-route-response-example
- key_count: 22
  name: Bloomberg Emsx Create Order Request Example
  slug: bloomberg-emsx-create-order-request-example
- key_count: 2
  name: Bloomberg Emsx Create Order Response Example
  slug: bloomberg-emsx-create-order-response-example
- key_count: 1
  name: Bloomberg Emsx Delete Order Request Example
  slug: bloomberg-emsx-delete-order-request-example
- key_count: 2
  name: Bloomberg Emsx Delete Route Request Example
  slug: bloomberg-emsx-delete-route-request-example
- key_count: 3
  name: Bloomberg Emsx Error Example
  slug: bloomberg-emsx-error-example
- key_count: 11
  name: Bloomberg Emsx Fill Example
  slug: bloomberg-emsx-fill-example
- key_count: 2
  name: Bloomberg Emsx Get Broker Strategies Request Example
  slug: bloomberg-emsx-get-broker-strategies-request-example
- key_count: 1
  name: Bloomberg Emsx Get Broker Strategies Response Example
  slug: bloomberg-emsx-get-broker-strategies-response-example
- key_count: 3
  name: Bloomberg Emsx Get Broker Strategy Info Request Example
  slug: bloomberg-emsx-get-broker-strategy-info-request-example
- key_count: 1
  name: Bloomberg Emsx Get Broker Strategy Info Response Example
  slug: bloomberg-emsx-get-broker-strategy-info-response-example
- key_count: 2
  name: Bloomberg Emsx Get Fills Request Example
  slug: bloomberg-emsx-get-fills-request-example
- key_count: 1
  name: Bloomberg Emsx Get Fills Response Example
  slug: bloomberg-emsx-get-fills-response-example
- key_count: 1
  name: Bloomberg Emsx Get Orders Request Example
  slug: bloomberg-emsx-get-orders-request-example
- key_count: 1
  name: Bloomberg Emsx Get Orders Response Example
  slug: bloomberg-emsx-get-orders-response-example
- key_count: 1
  name: Bloomberg Emsx Get Routes Request Example
  slug: bloomberg-emsx-get-routes-request-example
- key_count: 1
  name: Bloomberg Emsx Get Routes Response Example
  slug: bloomberg-emsx-get-routes-response-example
- key_count: 1
  name: Bloomberg Emsx Get Teams Response Example
  slug: bloomberg-emsx-get-teams-response-example
- key_count: 8
  name: Bloomberg Emsx Group Route Request Example
  slug: bloomberg-emsx-group-route-request-example
- key_count: 3
  name: Bloomberg Emsx Group Route Response Example
  slug: bloomberg-emsx-group-route-response-example
- key_count: 6
  name: Bloomberg Emsx Manual Fill Request Example
  slug: bloomberg-emsx-manual-fill-request-example
- key_count: 7
  name: Bloomberg Emsx Modify Order Request Example
  slug: bloomberg-emsx-modify-order-request-example
- key_count: 9
  name: Bloomberg Emsx Modify Route Request Example
  slug: bloomberg-emsx-modify-route-request-example
- key_count: 2
  name: Bloomberg Emsx Operation Response Example
  slug: bloomberg-emsx-operation-response-example
- key_count: 19
  name: Bloomberg Emsx Order Example
  slug: bloomberg-emsx-order-example
- key_count: 15
  name: Bloomberg Emsx Route Example
  slug: bloomberg-emsx-route-example
- key_count: 11
  name: Bloomberg Emsx Route Order Request Example
  slug: bloomberg-emsx-route-order-request-example
- key_count: 3
  name: Bloomberg Emsx Route Order Response Example
  slug: bloomberg-emsx-route-order-response-example
- key_count: 3
  name: Bloomberg Http Blpapi Request Example
  slug: bloomberg-http-blpapi-request-example
- key_count: 3
  name: Bloomberg Http Blpapi Response Example
  slug: bloomberg-http-blpapi-response-example
- key_count: 6
  name: Bloomberg Http Curve List Request Example
  slug: bloomberg-http-curve-list-request-example
- key_count: 1
  name: Bloomberg Http Curve List Response Example
  slug: bloomberg-http-curve-list-response-example
- key_count: 2
  name: Bloomberg Http Error Example
  slug: bloomberg-http-error-example
- key_count: 2
  name: Bloomberg Http Field Exception Example
  slug: bloomberg-http-field-exception-example
- key_count: 2
  name: Bloomberg Http Field Info Request Example
  slug: bloomberg-http-field-info-request-example
- key_count: 1
  name: Bloomberg Http Field Info Response Example
  slug: bloomberg-http-field-info-response-example
- key_count: 2
  name: Bloomberg Http Field Search Request Example
  slug: bloomberg-http-field-search-request-example
- key_count: 1
  name: Bloomberg Http Field Search Response Example
  slug: bloomberg-http-field-search-response-example
- key_count: 3
  name: Bloomberg Http Government Lookup Request Example
  slug: bloomberg-http-government-lookup-request-example
- key_count: 1
  name: Bloomberg Http Government Lookup Response Example
  slug: bloomberg-http-government-lookup-response-example
- key_count: 13
  name: Bloomberg Http Historical Data Request Example
  slug: bloomberg-http-historical-data-request-example
- key_count: 1
  name: Bloomberg Http Historical Data Response Example
  slug: bloomberg-http-historical-data-response-example
- key_count: 4
  name: Bloomberg Http Instrument List Request Example
  slug: bloomberg-http-instrument-list-request-example
- key_count: 1
  name: Bloomberg Http Instrument List Response Example
  slug: bloomberg-http-instrument-list-response-example
- key_count: 6
  name: Bloomberg Http Intraday Bar Request Example
  slug: bloomberg-http-intraday-bar-request-example
- key_count: 1
  name: Bloomberg Http Intraday Bar Response Example
  slug: bloomberg-http-intraday-bar-response-example
- key_count: 8
  name: Bloomberg Http Intraday Tick Request Example
  slug: bloomberg-http-intraday-tick-request-example
- key_count: 1
  name: Bloomberg Http Intraday Tick Response Example
  slug: bloomberg-http-intraday-tick-response-example
- key_count: 2
  name: Bloomberg Http Override Example
  slug: bloomberg-http-override-example
- key_count: 5
  name: Bloomberg Http Reference Data Request Example
  slug: bloomberg-http-reference-data-request-example
- key_count: 1
  name: Bloomberg Http Reference Data Response Example
  slug: bloomberg-http-reference-data-response-example
features:
- Access to 50M+ Securities and 56K+ Data Fields
- Real-Time and Historical Market Data
- Hypermedia-Driven REST API (HAPI)
- Execution Management for Equities, Futures, and Options
- WebSocket Streaming for Live Market Data
- Instrument and Field Search
- Scheduled Data Delivery via Triggers
finops:
- has_sources: true
  method: generated
  name: Bloomberg AIM Finops
  primary_unit: ''
  service_category: Buy-side OMS / IBOR
  slug: bloomberg-aim-finops
  template: false
image: /assets/icons/bloomberg-aim.png
integrations:
- Bloomberg Terminal
- Excel via Bloomberg Add-In
- Python (blpapi-python)
- Java (blpapi-java)
- Node.js (blpapi-node)
- .NET (blpapi-dotnet)
- Order Management Systems
json_schemas:
- name: AssignTraderRequest
  property_count: 2
  slug: bloomberg-aim-assign-trader-request
- name: BlpapiRequest
  property_count: 3
  slug: bloomberg-aim-blpapi-request
- name: BlpapiResponse
  property_count: 3
  slug: bloomberg-aim-blpapi-response
- name: CatalogCollection
  property_count: 1
  slug: bloomberg-aim-catalog-collection
- name: Catalog
  property_count: 4
  slug: bloomberg-aim-catalog
- name: CreateOrderAndRouteRequest
  property_count: 26
  slug: bloomberg-aim-create-order-and-route-request
- name: CreateOrderAndRouteResponse
  property_count: 3
  slug: bloomberg-aim-create-order-and-route-response
- name: CreateOrderRequest
  property_count: 22
  slug: bloomberg-aim-create-order-request
- name: CreateOrderResponse
  property_count: 2
  slug: bloomberg-aim-create-order-response
- name: CurveListRequest
  property_count: 6
  slug: bloomberg-aim-curve-list-request
- name: CurveListResponse
  property_count: 1
  slug: bloomberg-aim-curve-list-response
- name: DataRequest
  property_count: 9
  slug: bloomberg-aim-data-request
- name: DatasetCollection
  property_count: 1
  slug: bloomberg-aim-dataset-collection
- name: DistributionCollection
  property_count: 1
  slug: bloomberg-aim-distribution-collection
- name: Distribution
  property_count: 5
  slug: bloomberg-aim-distribution
- name: FieldCollection
  property_count: 1
  slug: bloomberg-aim-field-collection
- name: FieldInfoRequest
  property_count: 2
  slug: bloomberg-aim-field-info-request
- name: FieldInfoResponse
  property_count: 1
  slug: bloomberg-aim-field-info-response
- name: FieldListCollection
  property_count: 1
  slug: bloomberg-aim-field-list-collection
- name: FieldListCreate
  property_count: 4
  slug: bloomberg-aim-field-list-create
- name: FieldList
  property_count: 4
  slug: bloomberg-aim-field-list
- name: FieldSearchRequest
  property_count: 2
  slug: bloomberg-aim-field-search-request
- name: FieldSearchResponse
  property_count: 1
  slug: bloomberg-aim-field-search-response
- name: GetBrokerStrategiesRequest
  property_count: 2
  slug: bloomberg-aim-get-broker-strategies-request
- name: GetBrokerStrategiesResponse
  property_count: 1
  slug: bloomberg-aim-get-broker-strategies-response
- name: GetBrokerStrategyInfoRequest
  property_count: 3
  slug: bloomberg-aim-get-broker-strategy-info-request
- name: GetBrokerStrategyInfoResponse
  property_count: 1
  slug: bloomberg-aim-get-broker-strategy-info-response
- name: GetFillsRequest
  property_count: 2
  slug: bloomberg-aim-get-fills-request
- name: GetFillsResponse
  property_count: 1
  slug: bloomberg-aim-get-fills-response
- name: GetTeamsResponse
  property_count: 1
  slug: bloomberg-aim-get-teams-response
- name: GovernmentLookupRequest
  property_count: 3
  slug: bloomberg-aim-government-lookup-request
- name: GovernmentLookupResponse
  property_count: 1
  slug: bloomberg-aim-government-lookup-response
- name: GroupRouteRequest
  property_count: 8
  slug: bloomberg-aim-group-route-request
- name: GroupRouteResponse
  property_count: 3
  slug: bloomberg-aim-group-route-response
- name: HistoricalDataRequest
  property_count: 13
  slug: bloomberg-aim-historical-data-request
- name: HistoricalDataResponse
  property_count: 1
  slug: bloomberg-aim-historical-data-response
- name: InstrumentListRequest
  property_count: 4
  slug: bloomberg-aim-instrument-list-request
- name: InstrumentListResponse
  property_count: 1
  slug: bloomberg-aim-instrument-list-response
- name: IntradayBarRequest
  property_count: 6
  slug: bloomberg-aim-intraday-bar-request
- name: IntradayBarResponse
  property_count: 1
  slug: bloomberg-aim-intraday-bar-response
- name: IntradayTickRequest
  property_count: 8
  slug: bloomberg-aim-intraday-tick-request
- name: IntradayTickResponse
  property_count: 1
  slug: bloomberg-aim-intraday-tick-response
- name: ManualFillRequest
  property_count: 6
  slug: bloomberg-aim-manual-fill-request
- name: ModifyOrderRequest
  property_count: 7
  slug: bloomberg-aim-modify-order-request
- name: ModifyRouteRequest
  property_count: 9
  slug: bloomberg-aim-modify-route-request
- name: OperationResponse
  property_count: 2
  slug: bloomberg-aim-operation-response
- name: ReferenceDataRequest
  property_count: 5
  slug: bloomberg-aim-reference-data-request
- name: ReferenceDataResponse
  property_count: 1
  slug: bloomberg-aim-reference-data-response
- name: ReplyCollection
  property_count: 1
  slug: bloomberg-aim-reply-collection
- name: ReplyData
  property_count: 2
  slug: bloomberg-aim-reply-data
- name: RequestCollection
  property_count: 1
  slug: bloomberg-aim-request-collection
- name: RequestCreate
  property_count: 8
  slug: bloomberg-aim-request-create
- name: RouteOrderRequest
  property_count: 11
  slug: bloomberg-aim-route-order-request
- name: TriggerCollection
  property_count: 1
  slug: bloomberg-aim-trigger-collection
- name: TriggerCreate
  property_count: 6
  slug: bloomberg-aim-trigger-create
- name: Trigger
  property_count: 7
  slug: bloomberg-aim-trigger
- name: UniverseCollection
  property_count: 1
  slug: bloomberg-aim-universe-collection
- name: UniverseCreate
  property_count: 5
  slug: bloomberg-aim-universe-create
- name: Universe
  property_count: 5
  slug: bloomberg-aim-universe
- name: CatalogCollection
  property_count: 1
  slug: bloomberg-data-license-catalog-collection
- name: Catalog
  property_count: 4
  slug: bloomberg-data-license-catalog
- name: DataRequest
  property_count: 9
  slug: bloomberg-data-license-data-request
- name: DatasetCollection
  property_count: 1
  slug: bloomberg-data-license-dataset-collection
- name: Dataset
  property_count: 5
  slug: bloomberg-data-license-dataset
- name: DistributionCollection
  property_count: 1
  slug: bloomberg-data-license-distribution-collection
- name: Distribution
  property_count: 5
  slug: bloomberg-data-license-distribution
- name: Error
  property_count: 1
  slug: bloomberg-data-license-error
- name: FieldCollection
  property_count: 1
  slug: bloomberg-data-license-field-collection
- name: FieldListCollection
  property_count: 1
  slug: bloomberg-data-license-field-list-collection
- name: FieldListCreate
  property_count: 4
  slug: bloomberg-data-license-field-list-create
- name: FieldList
  property_count: 4
  slug: bloomberg-data-license-field-list
- name: Field
  property_count: 5
  slug: bloomberg-data-license-field
- name: ReplyCollection
  property_count: 1
  slug: bloomberg-data-license-reply-collection
- name: ReplyData
  property_count: 2
  slug: bloomberg-data-license-reply-data
- name: Reply
  property_count: 5
  slug: bloomberg-data-license-reply
- name: RequestCollection
  property_count: 1
  slug: bloomberg-data-license-request-collection
- name: RequestCreate
  property_count: 8
  slug: bloomberg-data-license-request-create
- name: SecurityIdentifier
  property_count: 3
  slug: bloomberg-data-license-security-identifier
- name: TriggerCollection
  property_count: 1
  slug: bloomberg-data-license-trigger-collection
- name: TriggerCreate
  property_count: 6
  slug: bloomberg-data-license-trigger-create
- name: Trigger
  property_count: 7
  slug: bloomberg-data-license-trigger
- name: UniverseCollection
  property_count: 1
  slug: bloomberg-data-license-universe-collection
- name: UniverseCreate
  property_count: 5
  slug: bloomberg-data-license-universe-create
- name: Universe
  property_count: 5
  slug: bloomberg-data-license-universe
- name: AssignTraderRequest
  property_count: 2
  slug: bloomberg-emsx-assign-trader-request
- name: CreateOrderAndRouteRequest
  property_count: 0
  slug: bloomberg-emsx-create-order-and-route-request
- name: CreateOrderAndRouteResponse
  property_count: 3
  slug: bloomberg-emsx-create-order-and-route-response
- name: CreateOrderRequest
  property_count: 22
  slug: bloomberg-emsx-create-order-request
- name: CreateOrderResponse
  property_count: 2
  slug: bloomberg-emsx-create-order-response
- name: DeleteOrderRequest
  property_count: 1
  slug: bloomberg-emsx-delete-order-request
- name: DeleteRouteRequest
  property_count: 2
  slug: bloomberg-emsx-delete-route-request
- name: Error
  property_count: 3
  slug: bloomberg-emsx-error
- name: Fill
  property_count: 11
  slug: bloomberg-emsx-fill
- name: GetBrokerStrategiesRequest
  property_count: 2
  slug: bloomberg-emsx-get-broker-strategies-request
- name: GetBrokerStrategiesResponse
  property_count: 1
  slug: bloomberg-emsx-get-broker-strategies-response
- name: GetBrokerStrategyInfoRequest
  property_count: 3
  slug: bloomberg-emsx-get-broker-strategy-info-request
- name: GetBrokerStrategyInfoResponse
  property_count: 1
  slug: bloomberg-emsx-get-broker-strategy-info-response
- name: GetFillsRequest
  property_count: 2
  slug: bloomberg-emsx-get-fills-request
- name: GetFillsResponse
  property_count: 1
  slug: bloomberg-emsx-get-fills-response
- name: GetOrdersRequest
  property_count: 1
  slug: bloomberg-emsx-get-orders-request
- name: GetOrdersResponse
  property_count: 1
  slug: bloomberg-emsx-get-orders-response
- name: GetRoutesRequest
  property_count: 1
  slug: bloomberg-emsx-get-routes-request
- name: GetRoutesResponse
  property_count: 1
  slug: bloomberg-emsx-get-routes-response
- name: GetTeamsResponse
  property_count: 1
  slug: bloomberg-emsx-get-teams-response
- name: GroupRouteRequest
  property_count: 8
  slug: bloomberg-emsx-group-route-request
- name: GroupRouteResponse
  property_count: 3
  slug: bloomberg-emsx-group-route-response
- name: ManualFillRequest
  property_count: 6
  slug: bloomberg-emsx-manual-fill-request
- name: ModifyOrderRequest
  property_count: 7
  slug: bloomberg-emsx-modify-order-request
- name: ModifyRouteRequest
  property_count: 9
  slug: bloomberg-emsx-modify-route-request
- name: OperationResponse
  property_count: 2
  slug: bloomberg-emsx-operation-response
- name: Order
  property_count: 19
  slug: bloomberg-emsx-order
- name: RouteOrderRequest
  property_count: 11
  slug: bloomberg-emsx-route-order-request
- name: RouteOrderResponse
  property_count: 3
  slug: bloomberg-emsx-route-order-response
- name: Route
  property_count: 15
  slug: bloomberg-emsx-route
- name: BlpapiRequest
  property_count: 3
  slug: bloomberg-http-blpapi-request
- name: BlpapiResponse
  property_count: 3
  slug: bloomberg-http-blpapi-response
- name: CurveListRequest
  property_count: 6
  slug: bloomberg-http-curve-list-request
- name: CurveListResponse
  property_count: 1
  slug: bloomberg-http-curve-list-response
- name: Error
  property_count: 2
  slug: bloomberg-http-error
- name: FieldException
  property_count: 2
  slug: bloomberg-http-field-exception
- name: FieldInfoRequest
  property_count: 2
  slug: bloomberg-http-field-info-request
- name: FieldInfoResponse
  property_count: 1
  slug: bloomberg-http-field-info-response
- name: FieldSearchRequest
  property_count: 2
  slug: bloomberg-http-field-search-request
- name: FieldSearchResponse
  property_count: 1
  slug: bloomberg-http-field-search-response
- name: GovernmentLookupRequest
  property_count: 3
  slug: bloomberg-http-government-lookup-request
- name: GovernmentLookupResponse
  property_count: 1
  slug: bloomberg-http-government-lookup-response
- name: HistoricalDataRequest
  property_count: 13
  slug: bloomberg-http-historical-data-request
- name: HistoricalDataResponse
  property_count: 1
  slug: bloomberg-http-historical-data-response
- name: InstrumentListRequest
  property_count: 4
  slug: bloomberg-http-instrument-list-request
- name: InstrumentListResponse
  property_count: 1
  slug: bloomberg-http-instrument-list-response
- name: IntradayBarRequest
  property_count: 6
  slug: bloomberg-http-intraday-bar-request
- name: IntradayBarResponse
  property_count: 1
  slug: bloomberg-http-intraday-bar-response
- name: IntradayTickRequest
  property_count: 8
  slug: bloomberg-http-intraday-tick-request
- name: IntradayTickResponse
  property_count: 1
  slug: bloomberg-http-intraday-tick-response
- name: Override
  property_count: 2
  slug: bloomberg-http-override
- name: ReferenceDataRequest
  property_count: 5
  slug: bloomberg-http-reference-data-request
- name: ReferenceDataResponse
  property_count: 1
  slug: bloomberg-http-reference-data-response
- name: Order
  property_count: 32
  slug: order
- name: Portfolio
  property_count: 26
  slug: portfolio
- name: Position
  property_count: 32
  slug: position
- name: Security
  property_count: 29
  slug: security
- name: Trade
  property_count: 28
  slug: trade
json_structures:
- name: Bloomberg Data License Catalog Collection Structure
  property_count: 1
  slug: bloomberg-data-license-catalog-collection-structure
- name: Bloomberg Data License Catalog Structure
  property_count: 4
  slug: bloomberg-data-license-catalog-structure
- name: Bloomberg Data License Data Request Structure
  property_count: 9
  slug: bloomberg-data-license-data-request-structure
- name: Bloomberg Data License Dataset Collection Structure
  property_count: 1
  slug: bloomberg-data-license-dataset-collection-structure
- name: Bloomberg Data License Dataset Structure
  property_count: 5
  slug: bloomberg-data-license-dataset-structure
- name: Bloomberg Data License Distribution Collection Structure
  property_count: 1
  slug: bloomberg-data-license-distribution-collection-structure
- name: Bloomberg Data License Distribution Structure
  property_count: 5
  slug: bloomberg-data-license-distribution-structure
- name: Bloomberg Data License Error Structure
  property_count: 1
  slug: bloomberg-data-license-error-structure
- name: Bloomberg Data License Field Collection Structure
  property_count: 1
  slug: bloomberg-data-license-field-collection-structure
- name: Bloomberg Data License Field List Collection Structure
  property_count: 1
  slug: bloomberg-data-license-field-list-collection-structure
- name: Bloomberg Data License Field List Create Structure
  property_count: 4
  slug: bloomberg-data-license-field-list-create-structure
- name: Bloomberg Data License Field List Structure
  property_count: 4
  slug: bloomberg-data-license-field-list-structure
- name: Bloomberg Data License Field Structure
  property_count: 5
  slug: bloomberg-data-license-field-structure
- name: Bloomberg Data License Reply Collection Structure
  property_count: 1
  slug: bloomberg-data-license-reply-collection-structure
- name: Bloomberg Data License Reply Data Structure
  property_count: 2
  slug: bloomberg-data-license-reply-data-structure
- name: Bloomberg Data License Reply Structure
  property_count: 5
  slug: bloomberg-data-license-reply-structure
- name: Bloomberg Data License Request Collection Structure
  property_count: 1
  slug: bloomberg-data-license-request-collection-structure
- name: Bloomberg Data License Request Create Structure
  property_count: 8
  slug: bloomberg-data-license-request-create-structure
- name: Bloomberg Data License Security Identifier Structure
  property_count: 3
  slug: bloomberg-data-license-security-identifier-structure
- name: Bloomberg Data License Trigger Collection Structure
  property_count: 1
  slug: bloomberg-data-license-trigger-collection-structure
- name: Bloomberg Data License Trigger Create Structure
  property_count: 6
  slug: bloomberg-data-license-trigger-create-structure
- name: Bloomberg Data License Trigger Structure
  property_count: 7
  slug: bloomberg-data-license-trigger-structure
- name: Bloomberg Data License Universe Collection Structure
  property_count: 1
  slug: bloomberg-data-license-universe-collection-structure
- name: Bloomberg Data License Universe Create Structure
  property_count: 5
  slug: bloomberg-data-license-universe-create-structure
- name: Bloomberg Data License Universe Structure
  property_count: 5
  slug: bloomberg-data-license-universe-structure
- name: Bloomberg Emsx Assign Trader Request Structure
  property_count: 2
  slug: bloomberg-emsx-assign-trader-request-structure
- name: Bloomberg Emsx Create Order And Route Request Structure
  property_count: 0
  slug: bloomberg-emsx-create-order-and-route-request-structure
- name: Bloomberg Emsx Create Order And Route Response Structure
  property_count: 3
  slug: bloomberg-emsx-create-order-and-route-response-structure
- name: Bloomberg Emsx Create Order Request Structure
  property_count: 22
  slug: bloomberg-emsx-create-order-request-structure
- name: Bloomberg Emsx Create Order Response Structure
  property_count: 2
  slug: bloomberg-emsx-create-order-response-structure
- name: Bloomberg Emsx Delete Order Request Structure
  property_count: 1
  slug: bloomberg-emsx-delete-order-request-structure
- name: Bloomberg Emsx Delete Route Request Structure
  property_count: 2
  slug: bloomberg-emsx-delete-route-request-structure
- name: Bloomberg Emsx Error Structure
  property_count: 3
  slug: bloomberg-emsx-error-structure
- name: Bloomberg Emsx Fill Structure
  property_count: 11
  slug: bloomberg-emsx-fill-structure
- name: Bloomberg Emsx Get Broker Strategies Request Structure
  property_count: 2
  slug: bloomberg-emsx-get-broker-strategies-request-structure
- name: Bloomberg Emsx Get Broker Strategies Response Structure
  property_count: 1
  slug: bloomberg-emsx-get-broker-strategies-response-structure
- name: Bloomberg Emsx Get Broker Strategy Info Request Structure
  property_count: 3
  slug: bloomberg-emsx-get-broker-strategy-info-request-structure
- name: Bloomberg Emsx Get Broker Strategy Info Response Structure
  property_count: 1
  slug: bloomberg-emsx-get-broker-strategy-info-response-structure
- name: Bloomberg Emsx Get Fills Request Structure
  property_count: 2
  slug: bloomberg-emsx-get-fills-request-structure
- name: Bloomberg Emsx Get Fills Response Structure
  property_count: 1
  slug: bloomberg-emsx-get-fills-response-structure
- name: Bloomberg Emsx Get Orders Request Structure
  property_count: 1
  slug: bloomberg-emsx-get-orders-request-structure
- name: Bloomberg Emsx Get Orders Response Structure
  property_count: 1
  slug: bloomberg-emsx-get-orders-response-structure
- name: Bloomberg Emsx Get Routes Request Structure
  property_count: 1
  slug: bloomberg-emsx-get-routes-request-structure
- name: Bloomberg Emsx Get Routes Response Structure
  property_count: 1
  slug: bloomberg-emsx-get-routes-response-structure
- name: Bloomberg Emsx Get Teams Response Structure
  property_count: 1
  slug: bloomberg-emsx-get-teams-response-structure
- name: Bloomberg Emsx Group Route Request Structure
  property_count: 8
  slug: bloomberg-emsx-group-route-request-structure
- name: Bloomberg Emsx Group Route Response Structure
  property_count: 3
  slug: bloomberg-emsx-group-route-response-structure
- name: Bloomberg Emsx Manual Fill Request Structure
  property_count: 6
  slug: bloomberg-emsx-manual-fill-request-structure
- name: Bloomberg Emsx Modify Order Request Structure
  property_count: 7
  slug: bloomberg-emsx-modify-order-request-structure
- name: Bloomberg Emsx Modify Route Request Structure
  property_count: 9
  slug: bloomberg-emsx-modify-route-request-structure
- name: Bloomberg Emsx Operation Response Structure
  property_count: 2
  slug: bloomberg-emsx-operation-response-structure
- name: Bloomberg Emsx Order Structure
  property_count: 19
  slug: bloomberg-emsx-order-structure
- name: Bloomberg Emsx Route Order Request Structure
  property_count: 11
  slug: bloomberg-emsx-route-order-request-structure
- name: Bloomberg Emsx Route Order Response Structure
  property_count: 3
  slug: bloomberg-emsx-route-order-response-structure
- name: Bloomberg Emsx Route Structure
  property_count: 15
  slug: bloomberg-emsx-route-structure
- name: Bloomberg Http Blpapi Request Structure
  property_count: 3
  slug: bloomberg-http-blpapi-request-structure
- name: Bloomberg Http Blpapi Response Structure
  property_count: 3
  slug: bloomberg-http-blpapi-response-structure
- name: Bloomberg Http Curve List Request Structure
  property_count: 6
  slug: bloomberg-http-curve-list-request-structure
- name: Bloomberg Http Curve List Response Structure
  property_count: 1
  slug: bloomberg-http-curve-list-response-structure
- name: Bloomberg Http Error Structure
  property_count: 2
  slug: bloomberg-http-error-structure
- name: Bloomberg Http Field Exception Structure
  property_count: 2
  slug: bloomberg-http-field-exception-structure
- name: Bloomberg Http Field Info Request Structure
  property_count: 2
  slug: bloomberg-http-field-info-request-structure
- name: Bloomberg Http Field Info Response Structure
  property_count: 1
  slug: bloomberg-http-field-info-response-structure
- name: Bloomberg Http Field Search Request Structure
  property_count: 2
  slug: bloomberg-http-field-search-request-structure
- name: Bloomberg Http Field Search Response Structure
  property_count: 1
  slug: bloomberg-http-field-search-response-structure
- name: Bloomberg Http Government Lookup Request Structure
  property_count: 3
  slug: bloomberg-http-government-lookup-request-structure
- name: Bloomberg Http Government Lookup Response Structure
  property_count: 1
  slug: bloomberg-http-government-lookup-response-structure
- name: Bloomberg Http Historical Data Request Structure
  property_count: 13
  slug: bloomberg-http-historical-data-request-structure
- name: Bloomberg Http Historical Data Response Structure
  property_count: 1
  slug: bloomberg-http-historical-data-response-structure
- name: Bloomberg Http Instrument List Request Structure
  property_count: 4
  slug: bloomberg-http-instrument-list-request-structure
- name: Bloomberg Http Instrument List Response Structure
  property_count: 1
  slug: bloomberg-http-instrument-list-response-structure
- name: Bloomberg Http Intraday Bar Request Structure
  property_count: 6
  slug: bloomberg-http-intraday-bar-request-structure
- name: Bloomberg Http Intraday Bar Response Structure
  property_count: 1
  slug: bloomberg-http-intraday-bar-response-structure
- name: Bloomberg Http Intraday Tick Request Structure
  property_count: 8
  slug: bloomberg-http-intraday-tick-request-structure
- name: Bloomberg Http Intraday Tick Response Structure
  property_count: 1
  slug: bloomberg-http-intraday-tick-response-structure
- name: Bloomberg Http Override Structure
  property_count: 2
  slug: bloomberg-http-override-structure
- name: Bloomberg Http Reference Data Request Structure
  property_count: 5
  slug: bloomberg-http-reference-data-request-structure
- name: Bloomberg Http Reference Data Response Structure
  property_count: 1
  slug: bloomberg-http-reference-data-response-structure
jsonld:
- class_count: 75
  name: Bloomberg Aim Context
  property_count: 128
  slug: bloomberg-aim-context
- class_count: 0
  name: Bloomberg Data License Context
  property_count: 0
  slug: bloomberg-data-license-context
- class_count: 0
  name: Bloomberg Emsx Context
  property_count: 0
  slug: bloomberg-emsx-context
- class_count: 0
  name: Bloomberg Http Context
  property_count: 0
  slug: bloomberg-http-context
- class_count: 0
  name: context Context
  property_count: 6
  slug: context
layout: provider
modified: '2026-09-16'
name: Bloomberg AIM
nav: Providers
network: true
overview: 'Bloomberg AIM publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Broker Strategies API, Catalogs API, Distributions API, and 15 more. Tagged areas include Financial Data, Market Data, Order Management, Portfolio Management, and Trading.


  The Bloomberg AIM catalog on APIs.io includes 5 JSON-LD contexts and 3 Spectral governance rulesets.


  Bloomberg AIM''s developer surface includes authentication, developer portal, documentation, getting-started guide, developer console, engineering blog, and 41 more developer resources.'
plans:
- name: Bloomberg AIM Plans Pricing
  plan_count: 1
  slug: bloomberg-aim-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 2
  name: Bloomberg AIM Rate Limits
  slug: bloomberg-aim-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Bloomberg AIM — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: bloomberg-aim-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Bloomberg AIM API Rules
  rule_count: 68
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 4
  slug: bloomberg-aim-rules
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Bloomberg AIM API Rules
  rule_count: 15
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 6
  slug: bloomberg-aim-spectral-rules
scopes:
- name: Bloomberg AIM Scopes
  scope_count: 3
  slug: bloomberg-aim-scopes
  summary_line: 3 scopes · clientCredentials
score:
  band: developing
  composite: 51.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.57
      facet: regulatory
      mean: 20.6
      score: 44.4
      weight: 0.15
    - against: base
      contribution: -0.93
      facet: open_source
      score: 40.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.28
  coverage:
    artifact_dirs: 40
    catalog_earned: 68.0
    catalog_earned_first_party: 0.0
    catalog_gap: 47.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 31.8
    contract_quality: 75.6
    developer_ergonomics: 52.3
    discoverability: 73.2
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 40.0
  previous_composite: 51.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 44.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bloomberg-aim/bloomberg-aim-2026-06-20T173406.png
security:
- kind: authentication
  name: Bloomberg AIM Authentication
  slug: bloomberg-aim-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Bloomberg AIM Domain Security
  slug: bloomberg-aim-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bloomberg AIM Vulnerability Disclosure
  slug: bloomberg-aim-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bloomberg-aim
tags:
- Financial Data
- Market Data
- Order Management
- Portfolio Management
- Trading
use_cases:
- Automated Portfolio Data Retrieval
- Algorithmic Trading Order Management
- Regulatory Compliance Data Extraction
- Real-Time Market Data Integration
- Historical Data Analysis and Backtesting
- Multi-Asset Trade Execution Automation
website: https://bloomberg.com
---
