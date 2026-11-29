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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: true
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
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 66.1
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 37
  human_in_the_loop: 0
  name: Listings API Agentic Access
  operation_count: 82
  slug: listings-api-agentic-access
  summary_line: 82 operations · 37 acting
api_count: 1
apis:
- baseURL: https://listingsapi.com/api/v4
  baseurl_source: declared
  description: Per-publisher insights (Google / Facebook / Bing) and indexing rate.
  name: Listings API Analytics API
  slug: listings-api-analytics-api
- baseURL: https://listingsapi.com/api/v4
  baseurl_source: declared
  description: Bulk Google / Facebook / Yelp / TripAdvisor account connection flows.
  name: Listings API Connected Accounts API
  slug: listings-api-connected-accounts-api
- baseURL: https://listingsapi.com/api/v4
  baseurl_source: declared
  description: Premium and additional directory listings, duplicates, and AI evaluation.
  name: Listings API Listings API
  slug: listings-api-listings-api
- baseURL: https://listingsapi.com/api/v4
  baseurl_source: declared
  description: Create, update, archive, and inspect business locations.
  name: Listings API Locations API
  slug: listings-api-locations-api
- baseURL: https://listingsapi.com/api/v4
  baseurl_source: declared
  description: Create and manage Google Business Profile posts — announcements, events, and offers — across locations.
  name: Listings API Posts API
  slug: listings-api-posts-api
- baseURL: https://listingsapi.com/api/v4
  baseurl_source: declared
  description: Reviews and review-response endpoints, including analytics.
  name: Listings API Reviews API
  slug: listings-api-reviews-api
- baseURL: https://listingsapi.com/api/v4
  baseurl_source: declared
  description: Supporting reference data — countries, sub-categories, and publisher site categories — plus the publisher sites included in your plan.
  name: Listings API Supporting APIs API
  slug: listings-api-supporting-apis-api
- baseURL: https://listingsapi.com
  baseurl_source: declared
  conformant_ops: 1
  description: 'A free 24-hour sandbox day pass, offered for limited periods. These calls need no API key: request the pass, then start it with the emailed 6-digit code, or poll until the owner presses Start in the e'
  name: Listings API Day pass API
  slug: listings-api-day-pass-api
- baseURL: https://listingsapi.com
  baseurl_source: declared
  conformant_ops: 0
  description: Brand-level social publishing across Facebook, Instagram, X, LinkedIn and Pinterest — connect channels, schedule posts, and read engagement.
  name: Listings API Social API
  slug: listings-api-social-api
artifact_total: 60
asyncapis:
- description: ''
  name: Listings Api Webhooks
  slug: listings-api-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/listings-api/agentic-access/listings-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/listings-api-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/listings-api/finops/listings-api-finops.yml
  title: ''
  type: FinOps
  url: finops/listings-api-finops.yml
- group: design
  href: https://artifacts.apis.io/listings-api/rules/listings-api-rules.yml
  title: ''
  type: Spectral
  url: rules/listings-api-rules.yml
- group: design
  href: https://artifacts.apis.io/listings-api/json-ld/listings-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/listings-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/listings-api/vocabulary/listings-api-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/listings-api-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/listings-api/hosts/listings-api-hosts.yml
  title: ''
  type: Hosts
  url: hosts/listings-api-hosts.yml
- group: build
  href: https://artifacts.apis.io/listings-api/integrations/listings-api-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/listings-api-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/listings-api/vendors/listings-api-vendors.yml
  title: ''
  type: Vendors
  url: vendors/listings-api-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://listingsapi.com/webhooks
- group: start
  title: ''
  type: Sandbox
  url: https://listingsapi.com/sandbox
- group: docs
  title: ''
  type: Documentation
  url: https://listingsapi.com/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://listingsapi.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://listingsapi.com/docs
- group: commercial
  href: https://artifacts.apis.io/listings-api/plans/listings-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/listings-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/listings-api/rate-limits/listings-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/listings-api-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/listings-api/capabilities/listings-api-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/listings-api-capability-edges.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://listingsapi.com/mcp
- group: agent
  href: https://artifacts.apis.io/listings-api/mcp/listings-api-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/listings-api-mcp.yml
- group: other
  href: https://artifacts.apis.io/listings-api/overlays/listings-api-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/listings-api-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://listingsapi.com
- group: auth
  href: https://artifacts.apis.io/listings-api/security/listings-api-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/listings-api-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/listings-api/security/listings-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/listings-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/listings-api/authentication/listings-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/listings-api-authentication.yml
- group: agent
  href: https://artifacts.apis.io/listings-api/well-known/listings-api-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/listings-api-well-known.yml
- group: auth
  href: https://artifacts.apis.io/listings-api/well-known/listings-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/listings-api-security.txt
- group: build
  href: https://artifacts.apis.io/listings-api/packages/listings-api-packages.yml
  title: ''
  type: Packages
  url: packages/listings-api-packages.yml
- group: build
  href: https://artifacts.apis.io/listings-api/packages/listings-api-packages.yml
  title: ''
  type: SDKs
  url: packages/listings-api-packages.yml
- group: design
  href: https://artifacts.apis.io/listings-api/conformance/listings-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/listings-api-conformance.yml
- group: agent
  href: https://artifacts.apis.io/listings-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/listings-api/security/listings-api-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/listings-api-vulnerability-disclosure.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.listingsapi.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.listingsapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.listingsapi.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.listingsapi.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/listings-api
- group: start
  title: ''
  type: SignUp
  url: https://listingsapi.com/signup
- group: commercial
  href: https://artifacts.apis.io/listings-api/terms/listings-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/listings-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/listings-api/privacy/listings-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/listings-api-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/listings-api/eligibility/listings-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/listings-api-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/listings-api/data-license/listings-api-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/listings-api-data-license.yml
created: '2026-07-12'
description: REST API and agent-native platform for managing business listings, citations, reviews, Google Business Profile posts, and local analytics across major publisher directories (Google, Facebook, Bing, Yelp, TripAdvisor). A facade over Synup's federated GraphQL backend, with first-party Python and Node SDKs, a hosted MCP server, and llms.txt.
finops:
- has_sources: true
  method: derived
  name: Listings API Finops
  primary_unit: location plan
  service_category: ''
  slug: listings-api-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/listings-api.png
json_schemas:
- name: ArchiveInteractionPayload
  property_count: 2
  slug: listings-api-archive-interaction-payload
- name: ArchiveLocationsPayload
  property_count: 4
  slug: listings-api-archive-locations-payload
- name: BingMetricV4
  property_count: 1
  slug: listings-api-bing-metric-v4
- name: ConnectListingInput
  property_count: 2
  slug: listings-api-connect-listing-input
- name: ConnectedAccountDetails
  property_count: 4
  slug: listings-api-connected-account-details
- name: ConnectedAccountListingsPaginated
  property_count: 3
  slug: listings-api-connected-account-listings-paginated
- name: ConnectedAccountsPaginated
  property_count: 3
  slug: listings-api-connected-accounts-paginated
- name: ConnectionSuggestionsForAccount
  property_count: 2
  slug: listings-api-connection-suggestions-for-account
- name: CountryType
  property_count: 4
  slug: listings-api-country-type
- name: CreateLocationInput
  property_count: 15
  slug: listings-api-create-location-input
- name: CreateSocialPostMutationInput
  property_count: 13
  slug: listings-api-create-social-post-mutation-input
- name: CustomSiteType
  property_count: 4
  slug: listings-api-custom-site-type
- name: DeleteSocialPostMutation
  property_count: 2
  slug: listings-api-delete-social-post-mutation
- name: DuplicateListingRollupType
  property_count: 3
  slug: listings-api-duplicate-listing-rollup-type
- name: EditResponsePayload
  property_count: 3
  slug: listings-api-edit-response-payload
- name: FacebookMetricV4
  property_count: 5
  slug: listings-api-facebook-metric-v4
- name: GoogleMetricV4
  property_count: 11
  slug: listings-api-google-metric-v4
- name: InteractionConnection
  property_count: 4
  slug: listings-api-interaction-connection
- name: InteractionSiteConfig
  property_count: 8
  slug: listings-api-interaction-site-config
- name: InteractionsSetting
  property_count: 4
  slug: listings-api-interactions-setting
- name: ListingUnion
  property_count: 0
  slug: listings-api-listing-union
- name: LocationSummaryConnectionType
  property_count: 4
  slug: listings-api-location-summary-connection-type
- name: LocationSummaryType
  property_count: 19
  slug: listings-api-location-summary-type
- name: MarkAsDuplicateInput
  property_count: 2
  slug: listings-api-mark-as-duplicate-input
- name: MediaFileOfLocationType
  property_count: 8
  slug: listings-api-media-file-of-location-type
- name: MutationResult
  property_count: 3
  slug: listings-api-mutation-result
- name: MutationResultType
  property_count: 2
  slug: listings-api-mutation-result-type
- name: PlanSite
  property_count: 2
  slug: listings-api-plan-site
- name: RespondToInteractionPayload
  property_count: 2
  slug: listings-api-respond-to-interaction-payload
- name: SocialPostMutation
  property_count: 4
  slug: listings-api-social-post-mutation
- name: SocialPostPaginated
  property_count: 3
  slug: listings-api-social-post-paginated
- name: SocialPostView
  property_count: 5
  slug: listings-api-social-post-view
- name: SubCategoryType
  property_count: 3
  slug: listings-api-sub-category-type
- name: UpdateLocationInput
  property_count: 14
  slug: listings-api-update-location-input
- name: VoiceAssistantType
  property_count: 3
  slug: listings-api-voice-assistant-type
jsonld:
- class_count: 120
  name: Listings Api Context
  property_count: 204
  slug: listings-api-context
layout: provider
mcp_servers:
- description: ''
  name: Listings API MCP Server
  slug: mcp
modified: '2026-09-03'
name: Listings API
nav: Providers
network: true
overview: 'Listings API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Analytics API, Connected Accounts API, Listings API, and 6 more. Tagged areas include Business Listings, Local SEO, Location, Reviews, and Google Business Profile.


  The Listings API catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Listings API''s developer surface includes sandbox, documentation, getting-started guide, API reference, authentication, pricing, support, and 33 more developer resources.'
plans:
- name: Listings API Plans Pricing
  plan_count: 8
  slug: listings-api-plans-pricing
- name: Listings API Price Estimates
  plan_count: 0
  slug: listings-api-price-estimates
random_paper: 14
rate_limits:
- limit_count: 3
  name: Listings API Rate Limits
  slug: listings-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: Listings API API Rules
  rule_count: 74
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 11
  slug: listings-api-rules
scopes:
- name: Listings API Scopes
  scope_count: 2
  slug: listings-api-scopes
  summary_line: 2 scopes
score:
  band: exemplar
  composite: 69.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.36
  coverage:
    artifact_dirs: 41
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 22.0
    contract_quality: 77.9
    developer_ergonomics: 66.7
    discoverability: 81.7
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 69.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/listings-api/listings-api-2026-07-25T225325.png
security:
- kind: authentication
  name: Listings API Authentication
  slug: listings-api-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Listings API Domain Security
  slug: listings-api-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Listings API Vulnerability Disclosure
  slug: listings-api-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: listingsapi
  slug: listings-api-listingsapi-skill
- name: listings-api-publish-local-posts
  slug: listings-api-publish-local-posts
- name: listings-api-respond-to-reviews
  slug: listings-api-respond-to-reviews
slug: listings-api
tags:
- Business Listings
- Local SEO
- Location
- Reviews
- Google Business Profile
- Analytics
- Citation Management
- Local Marketing
- Social publishing
- MCP
- Agent-Native
website: https://listingsapi.com
---
