---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 4
  name: PriceLabs Agentic Access
  operation_count: 64
  slug: pricelabs-agentic-access
  summary_line: 64 operations · 29 acting · 4 human-in-the-loop
api_count: 3
apis:
- description: 'REST API for Revenue Management Consultant Partners who manage multiple PriceLabs accounts; it shares the Customer API endpoint specifications under the /rm/v1 base path, authenticated with an RM API '
  name: PriceLabs RM Partner API
  slug: pricelabs-rm-partner-api
- baseURL: https://api.pricelabs.co
  baseurl_source: declared
  description: The actions API from PriceLabs, for actions.
  name: PriceLabs Actions API
  slug: pricelabs-actions-api
- baseURL: https://api.pricelabs.co
  baseurl_source: declared
  description: The bookingsReport API from PriceLabs, for bookingsreport.
  name: PriceLabs Bookings Report API
  slug: pricelabs-bookingsreport-api
- baseURL: https://api.pricelabs.co
  baseurl_source: declared
  description: The customizations API from PriceLabs, for customizations.
  name: PriceLabs Customizations API
  slug: pricelabs-customizations-api
- baseURL: https://api.pricelabs.co
  baseurl_source: declared
  description: The dateSpecificOverridesDso API from PriceLabs, for datespecificoverridesdso.
  name: PriceLabs Date Specific Overrides Dso API
  slug: pricelabs-datespecificoverridesdso-api
- baseURL: https://api.pricelabs.co
  baseurl_source: declared
  description: The groups API from PriceLabs, for groups.
  name: PriceLabs Groups API
  slug: pricelabs-groups-api
- baseURL: https://api.pricelabs.co
  baseurl_source: declared
  description: The listingOptimizer API from PriceLabs, for listingoptimizer.
  name: PriceLabs Listing Optimizer API
  slug: pricelabs-listingoptimizer-api
- baseURL: https://api.pricelabs.co
  baseurl_source: declared
  description: The listings API from PriceLabs, for listings.
  name: PriceLabs Listings API
  slug: pricelabs-listings-api
- baseURL: https://api.pricelabs.co
  baseurl_source: declared
  description: The logs API from PriceLabs, for logs.
  name: PriceLabs Logs API
  slug: pricelabs-logs-api
- baseURL: https://api.pricelabs.co
  baseurl_source: declared
  description: The mappings API from PriceLabs, for mappings.
  name: PriceLabs Mappings API
  slug: pricelabs-mappings-api
- baseURL: https://api.pricelabs.co
  baseurl_source: declared
  description: The neighborhoodData API from PriceLabs, for neighborhooddata.
  name: PriceLabs Neighborhood Data API
  slug: pricelabs-neighborhooddata-api
- baseURL: https://api.pricelabs.co
  baseurl_source: declared
  description: The nudges API from PriceLabs, for nudges.
  name: PriceLabs Nudges API
  slug: pricelabs-nudges-api
- baseURL: https://api.pricelabs.co
  baseurl_source: declared
  description: The pmsSpecific API from PriceLabs, for pmsspecific.
  name: PriceLabs Pms Specific API
  slug: pricelabs-pmsspecific-api
- baseURL: https://api.pricelabs.co
  baseurl_source: declared
  description: The prices API from PriceLabs, for prices.
  name: PriceLabs Prices API
  slug: pricelabs-prices-api
- baseURL: https://api.pricelabs.co
  baseurl_source: declared
  description: The reportBuilder API from PriceLabs, for reportbuilder.
  name: PriceLabs Report Builder API
  slug: pricelabs-reportbuilder-api
- baseURL: https://api.pricelabs.co
  baseurl_source: declared
  description: The reservations API from PriceLabs, for reservations.
  name: PriceLabs Reservations API
  slug: pricelabs-reservations-api
- baseURL: https://api.pricelabs.co
  baseurl_source: declared
  description: The revenueEstimatorVersion1 API from PriceLabs, for revenueestimatorversion1.
  name: PriceLabs Revenue Estimator Version1 API
  slug: pricelabs-revenueestimatorversion1-api
- baseURL: https://api.pricelabs.co
  baseurl_source: declared
  description: The revenueEstimatorVersion2 API from PriceLabs, for revenueestimatorversion2.
  name: PriceLabs Revenue Estimator Version2 API
  slug: pricelabs-revenueestimatorversion2-api
- baseURL: https://api.pricelabs.co/v2/integration/api
  baseurl_source: declared
  description: The v1 > calendar API from PriceLabs, for v1 > calendar.
  name: PriceLabs v1 > calendar API
  slug: pricelabs-v1-calendar-api
- baseURL: https://api.pricelabs.co/v2/integration/api
  baseurl_source: declared
  description: The v1 > hostedEndpoints API from PriceLabs, for v1 > hostedendpoints.
  name: PriceLabs v1 > hostedEndpoints API
  slug: pricelabs-v1-hostedendpoints-api
- baseURL: https://api.pricelabs.co/v2/integration/api
  baseurl_source: declared
  description: The v1 > integrationDetails API from PriceLabs, for v1 > integrationdetails.
  name: PriceLabs v1 > integrationDetails API
  slug: pricelabs-v1-integrationdetails-api
- baseURL: https://api.pricelabs.co/v2/integration/api
  baseurl_source: declared
  description: The v1 > listings API from PriceLabs, for v1 > listings.
  name: PriceLabs v1 > listings API
  slug: pricelabs-v1-listings-api
- baseURL: https://api.pricelabs.co/v2/integration/api
  baseurl_source: declared
  description: The v1 > prices API from PriceLabs, for v1 > prices.
  name: PriceLabs v1 > prices API
  slug: pricelabs-v1-prices-api
- baseURL: https://api.pricelabs.co/v2/integration/api
  baseurl_source: declared
  description: The v1 > ratePlans API from PriceLabs, for v1 > rateplans.
  name: PriceLabs v1 > ratePlans API
  slug: pricelabs-v1-rateplans-api
- baseURL: https://api.pricelabs.co/v2/integration/api
  baseurl_source: declared
  description: The v1 > reservations API from PriceLabs, for v1 > reservations.
  name: PriceLabs v1 > reservations API
  slug: pricelabs-v1-reservations-api
- baseURL: https://api.pricelabs.co/v2/integration/api
  baseurl_source: declared
  description: The v1 > status API from PriceLabs, for v1 > status.
  name: PriceLabs v1 > status API
  slug: pricelabs-v1-status-api
- baseURL: https://api.pricelabs.co/v2/integration/api
  baseurl_source: declared
  description: The v2 > calendar API from PriceLabs, for v2 > calendar.
  name: PriceLabs v2 > calendar API
  slug: pricelabs-v2-calendar-api
- baseURL: https://api.pricelabs.co/v2/integration/api
  baseurl_source: declared
  description: The v2 > integrationDetails API from PriceLabs, for v2 > integrationdetails.
  name: PriceLabs v2 > integrationDetails API
  slug: pricelabs-v2-integrationdetails-api
- baseURL: https://api.pricelabs.co/v2/integration/api
  baseurl_source: declared
  description: The v2 > listings API from PriceLabs, for v2 > listings.
  name: PriceLabs v2 > listings API
  slug: pricelabs-v2-listings-api
- baseURL: https://api.pricelabs.co/v2/integration/api
  baseurl_source: declared
  description: The v2 > ratePlans API from PriceLabs, for v2 > rateplans.
  name: PriceLabs v2 > ratePlans API
  slug: pricelabs-v2-rateplans-api
- baseURL: https://api.pricelabs.co/v2/integration/api
  baseurl_source: declared
  description: The v2 > status API from PriceLabs, for v2 > status.
  name: PriceLabs v2 > status API
  slug: pricelabs-v2-status-api
artifact_total: 64
common:
- group: agent
  href: https://artifacts.apis.io/pricelabs/agentic-access/pricelabs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pricelabs-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/pricelabs/rate-limits/pricelabs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pricelabs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pricelabs/plans/pricelabs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pricelabs-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pricelabs/rules/pricelabs-rules.yml
  title: ''
  type: Spectral
  url: rules/pricelabs-rules.yml
- group: design
  href: https://artifacts.apis.io/pricelabs/json-ld/pricelabs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pricelabs-context.jsonld
- group: design
  href: https://artifacts.apis.io/pricelabs/vocabulary/pricelabs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pricelabs-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pricelabs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pricelabs/data-model/pricelabs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pricelabs-data-model.yml
- group: design
  href: https://artifacts.apis.io/pricelabs/components/pricelabs-components.yml
  title: ''
  type: Components
  url: components/pricelabs-components.yml
- group: operate
  href: https://artifacts.apis.io/pricelabs/changelog/pricelabs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pricelabs-changelog.yml
- group: design
  href: https://artifacts.apis.io/pricelabs/conventions/pricelabs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pricelabs-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pricelabs/authentication/pricelabs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pricelabs-authentication.yml
- group: design
  href: https://artifacts.apis.io/pricelabs/lifecycle/pricelabs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pricelabs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pricelabs/errors/pricelabs-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/pricelabs-error-codes.yml
- group: design
  href: https://artifacts.apis.io/pricelabs/errors/pricelabs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pricelabs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pricelabs/conformance/pricelabs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pricelabs-conformance.yml
- group: other
  href: https://artifacts.apis.io/pricelabs/overlays/pricelabs-customer-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pricelabs-customer-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/pricelabs/llms/pricelabs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pricelabs-llms.txt
- group: build
  href: https://artifacts.apis.io/pricelabs/mcp/pricelabs-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/pricelabs-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pricelabs/mcp/pricelabs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pricelabs-mcp.yml
- group: auth
  href: https://artifacts.apis.io/pricelabs/well-known/pricelabs-developers-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pricelabs-developers-security.txt
- group: agent
  href: https://artifacts.apis.io/pricelabs/well-known/pricelabs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pricelabs-well-known.yml
- group: other
  href: https://artifacts.apis.io/pricelabs/hosts/pricelabs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pricelabs-hosts.yml
- group: build
  href: https://artifacts.apis.io/pricelabs/integrations/pricelabs-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pricelabs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pricelabs/vendors/pricelabs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pricelabs-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://hello.pricelabs.co/
- group: auth
  href: https://artifacts.apis.io/pricelabs/security/pricelabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pricelabs-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.pricelabs.co/overview
- group: docs
  title: ''
  type: Documentation
  url: https://developers.pricelabs.co/home/overview
- group: docs
  title: ''
  type: APIReference
  url: https://developers.pricelabs.co/customer-api/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.pricelabs.co/customer-api/api-reference/enable-the-api
- group: operate
  title: ''
  type: Support
  url: https://help.pricelabs.co/portal/en/kb
- group: operate
  title: ''
  type: Contact
  url: https://hello.pricelabs.co/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://hello.pricelabs.co/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://hello.pricelabs.co/press/
- group: commercial
  title: ''
  type: Pricing
  url: https://hello.pricelabs.co/plans/
- group: start
  title: ''
  type: SignUp
  url: https://hello.pricelabs.co/signup/
- group: start
  title: ''
  type: Login
  url: https://pricelabs.co/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hello.pricelabs.co/tandc/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hello.pricelabs.co/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pricelabs
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/price_labs
created: '2026-12-19'
description: PriceLabs offers dynamic pricing and revenue management software for short-term and vacation rentals, Airbnb and Vrbo hosts, property managers and hotels. Its developer portal documents a Customer API for working with listing pricing data, an Integration API and RM Partner API for property-management and channel partners, a Revenue Estimator API and embeddable widget, and an MCP server for AI clients.
image: https://cdn.sanity.io/images/ekkyx89x/production/a5080d1b28ede9301daa1e07ec9d904701e111c5-1295x1050.png
json_schemas:
- name: LogsRequest
  property_count: 10
  slug: pricelabs-logs-request
- name: RevenueEstimatorV1Response
  property_count: 1
  slug: pricelabs-revenue-estimator-v1-response
- name: RevenueEstimatorV2Response
  property_count: 1
  slug: pricelabs-revenue-estimator-v2-response
- name: V1BookingsReportPostRequestBodyContentApplicationJsonSchemaFilters
  property_count: 10
  slug: pricelabs-v1-bookings-report-post-request-body-content-application-json-schema-filters
- name: Calendar
  property_count: 5
  slug: pricelabs-v1-calendar
- name: V1CreateReservationsPostRequestBodyContentApplicationJsonSchemaReservationsItems
  property_count: 19
  slug: pricelabs-v1-create-reservations-post-request-body-content-application-json-schema-reservations-items
- name: GetPricesPostRequestBodyContentApplicationJsonSchemaSync
  property_count: 3
  slug: pricelabs-v1-get-prices-post-request-body-content-application-json-schema-sync
- name: V1GroupOverridesPostRequestBodyContentApplicationJsonSchemaOverridesItems
  property_count: 15
  slug: pricelabs-v1-group-overrides-post-request-body-content-application-json-schema-overrides-items
- name: IntegrationData
  property_count: 6
  slug: pricelabs-v1-integration-data
- name: ListingDetails
  property_count: 9
  slug: pricelabs-v1-listing-details
- name: V1ListingPricesPostResponsesContentApplicationJsonSchemaItems
  property_count: 9
  slug: pricelabs-v1-listing-prices-post-responses-content-application-json-schema-items
- name: V1ListingsListingIdOverridesPostRequestBodyContentApplicationJsonSchemaOverridesItems
  property_count: 15
  slug: pricelabs-v1-listings-listing-id-overrides-post-request-body-content-application-json-schema-overrides-items
- name: Prices_get_Response_200
  property_count: 7
  slug: pricelabs-v1-prices-get-response-200
- name: Listings_get_Response_200
  property_count: 4
  slug: pricelabs-v2-listings-get-response-200
jsonld:
- class_count: 120
  name: Pricelabs Context
  property_count: 154
  slug: pricelabs-context
layout: provider
mcp_servers:
- description: 'Official PriceLabs hosted MCP server ("AI Connector", beta, launched July 2026) giving AI assistants such as Claude, ChatGPT, n8n and custom OAuth clients access to listings, pricing, customizations, '
  name: PriceLabs MCP (AI Connector)
  slug: pricelabs-mcp-ai-connector
modified: '2026-12-24'
name: PriceLabs
nav: Providers
network: true
overview: 'PriceLabs publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including Actions API, Bookings Report API, Customizations API, and 28 more. Tagged areas include Company, Dynamic Pricing, Revenue Management, Vacation Rentals, and Short-Term Rental.


  The PriceLabs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PriceLabs'' developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 35 more developer resources.'
plans:
- name: PriceLabs Plans Pricing
  plan_count: 9
  slug: pricelabs-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 4
  name: PriceLabs Rate Limits
  slug: pricelabs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: PriceLabs API Rules
  rule_count: 51
  severity_counts:
    error: 39
    hint: 0
    info: 3
    warn: 9
  slug: pricelabs-rules
score:
  band: strong
  composite: 63.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 60.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.75
  coverage:
    artifact_dirs: 28
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 71.5
    developer_ergonomics: 57.6
    discoverability: 91.7
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 50.0
      total: 30
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: PriceLabs Authentication
  slug: pricelabs-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: PriceLabs Domain Security
  slug: pricelabs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 11
skills:
- name: pricelabs-adjust-listing-prices
  slug: pricelabs-adjust-listing-prices
  url: https://artifacts.apis.io/pricelabs/skills/pricelabs-adjust-listing-prices.md
- name: pricelabs-estimate-revenue
  slug: pricelabs-estimate-revenue
  url: https://artifacts.apis.io/pricelabs/skills/pricelabs-estimate-revenue.md
- name: pricelabs-generate-report
  slug: pricelabs-generate-report
  url: https://artifacts.apis.io/pricelabs/skills/pricelabs-generate-report.md
- name: pricelabs-listings-sync
  slug: pricelabs-listings-sync
  url: https://artifacts.apis.io/pricelabs/skills/pricelabs-listings-sync.md
- name: pricelabs-manage-date-overrides
  slug: pricelabs-manage-date-overrides
  url: https://artifacts.apis.io/pricelabs/skills/pricelabs-manage-date-overrides.md
- name: pricelabs-manage-listing-customizations
  slug: pricelabs-manage-listing-customizations
  url: https://artifacts.apis.io/pricelabs/skills/pricelabs-manage-listing-customizations.md
- name: pricelabs-pms-integration-sync
  slug: pricelabs-pms-integration-sync
  url: https://artifacts.apis.io/pricelabs/skills/pricelabs-pms-integration-sync.md
- name: pricelabs-refresh-sync-prices
  slug: pricelabs-refresh-sync-prices
  url: https://artifacts.apis.io/pricelabs/skills/pricelabs-refresh-sync-prices.md
- name: pricelabs-report-builder
  slug: pricelabs-report-builder
  url: https://artifacts.apis.io/pricelabs/skills/pricelabs-report-builder.md
- name: pricelabs-reservations-sync
  slug: pricelabs-reservations-sync
  url: https://artifacts.apis.io/pricelabs/skills/pricelabs-reservations-sync.md
- name: pricelabs-tune-customizations
  slug: pricelabs-tune-customizations
  url: https://artifacts.apis.io/pricelabs/skills/pricelabs-tune-customizations.md
slug: pricelabs
tags:
- Company
- Dynamic Pricing
- Revenue Management
- Vacation Rentals
- Short-Term Rental
- Hospitality
- Property Management
website: https://hello.pricelabs.co/
---
