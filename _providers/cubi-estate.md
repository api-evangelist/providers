---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 145
  human_in_the_loop: 7
  name: Cubi Estate Agentic Access
  operation_count: 244
  slug: cubi-estate-agentic-access
  summary_line: 244 operations · 145 acting · 7 human-in-the-loop
api_count: 2
apis:
- description: Public, free, read-only remote MCP server at mcp.cubi.estate/mcp for searching the Cubi index from AI assistants (natural-language search, structured filters, listing details, asking-price comparisons
  name: Cubi MCP Connector
  slug: cubi-mcp-connector
- baseURL: https://mcp.cubi.estate
  baseurl_source: declared
  description: The Admin API from Cubi Estate — 40 operation(s) for admin.
  name: Cubi Estate Admin API
  slug: cubi-estate-admin-api
- baseURL: https://mcp.cubi.estate
  baseurl_source: declared
  description: The Agent API from Cubi Estate — 98 operation(s) for agent.
  name: Cubi Estate Agent API
  slug: cubi-estate-agent-api
- baseURL: https://mcp.cubi.estate
  baseurl_source: declared
  description: The Alert API from Cubi Estate — 2 operation(s) for alert.
  name: Cubi Estate Alert API
  slug: cubi-estate-alert-api
- baseURL: https://mcp.cubi.estate
  baseurl_source: declared
  description: The Attr API from Cubi Estate — 1 operation(s) for attr.
  name: Cubi Estate Attr API
  slug: cubi-estate-attr-api
- baseURL: https://mcp.cubi.estate
  baseurl_source: declared
  conformant_ops: 0
  description: The Blog API from Cubi Estate — 2 operation(s) for blog.
  name: Cubi Estate Blog API
  slug: cubi-estate-blog-api
- baseURL: https://mcp.cubi.estate
  baseurl_source: declared
  description: The Chat API from Cubi Estate — 1 operation(s) for chat.
  name: Cubi Estate Chat API
  slug: cubi-estate-chat-api
- baseURL: https://mcp.cubi.estate
  baseurl_source: declared
  description: The Cities API from Cubi Estate — 1 operation(s) for cities.
  name: Cubi Estate Cities API
  slug: cubi-estate-cities-api
- baseURL: https://mcp.cubi.estate
  baseurl_source: declared
  description: The Compare API from Cubi Estate — 1 operation(s) for compare.
  name: Cubi Estate Compare API
  slug: cubi-estate-compare-api
- baseURL: https://mcp.cubi.estate
  baseurl_source: declared
  description: The concept-pairs API from Cubi Estate — 2 operation(s) for concept-pairs.
  name: Cubi Estate Concept Pairs API
  slug: cubi-estate-concept-pairs-api
- baseURL: https://mcp.cubi.estate
  baseurl_source: declared
  description: The conference API from Cubi Estate — 18 operation(s) for conference.
  name: Cubi Estate Conference API
  slug: cubi-estate-conference-api
- baseURL: https://mcp.cubi.estate
  baseurl_source: declared
  description: The Contact API from Cubi Estate — 1 operation(s) for contact.
  name: Cubi Estate Contact API
  slug: cubi-estate-contact-api
- baseURL: https://mcp.cubi.estate
  baseurl_source: declared
  conformant_ops: 0
  description: The Countries API from Cubi Estate — 1 operation(s) for countries.
  name: Cubi Estate Countries API
  slug: cubi-estate-countries-api
- baseURL: https://mcp.cubi.estate
  baseurl_source: declared
  conformant_ops: 0
  description: The Coverage API from Cubi Estate — 1 operation(s) for coverage.
  name: Cubi Estate Coverage API
  slug: cubi-estate-coverage-api
- baseURL: https://mcp.cubi.estate
  baseurl_source: declared
  conformant_ops: 0
  description: The Deals API from Cubi Estate — 1 operation(s) for deals.
  name: Cubi Estate Deals API
  slug: cubi-estate-deals-api
- baseURL: https://mcp.cubi.estate
  baseurl_source: declared
  description: The Developments API from Cubi Estate — 1 operation(s) for developments.
  name: Cubi Estate Developments API
  slug: cubi-estate-developments-api
- baseURL: https://mcp.cubi.estate
  baseurl_source: declared
  description: The exemplar-adj API from Cubi Estate — 4 operation(s) for exemplar-adj.
  name: Cubi Estate Exemplar Adj API
  slug: cubi-estate-exemplar-adj-api
- baseURL: https://mcp.cubi.estate
  baseurl_source: declared
  conformant_ops: 0
  description: The Hospitality API from Cubi Estate — 1 operation(s) for hospitality.
  name: Cubi Estate Hospitality API
  slug: cubi-estate-hospitality-api
- baseURL: https://mcp.cubi.estate
  baseurl_source: declared
  description: The Ideas API from Cubi Estate — 3 operation(s) for ideas.
  name: Cubi Estate Ideas API
  slug: cubi-estate-ideas-api
- baseURL: https://mcp.cubi.estate
  baseurl_source: declared
  description: The jev-attrs API from Cubi Estate — 2 operation(s) for jev-attrs.
  name: Cubi Estate Jev Attrs API
  slug: cubi-estate-jev-attrs-api
- baseURL: https://mcp.cubi.estate
  baseurl_source: declared
  description: The known-attrs API from Cubi Estate — 2 operation(s) for known-attrs.
  name: Cubi Estate Known Attrs API
  slug: cubi-estate-known-attrs-api
- baseURL: https://mcp.cubi.estate
  baseurl_source: declared
  description: The Lead API from Cubi Estate — 7 operation(s) for lead.
  name: Cubi Estate Lead API
  slug: cubi-estate-lead-api
- baseURL: https://mcp.cubi.estate
  baseurl_source: declared
  description: The Listing API from Cubi Estate — 2 operation(s) for listing.
  name: Cubi Estate Listing API
  slug: cubi-estate-listing-api
- baseURL: https://mcp.cubi.estate
  baseurl_source: declared
  description: The Listings API from Cubi Estate — 1 operation(s) for listings.
  name: Cubi Estate Listings API
  slug: cubi-estate-listings-api
- baseURL: https://mcp.cubi.estate
  baseurl_source: declared
  conformant_ops: 0
  description: The Locations API from Cubi Estate — 1 operation(s) for locations.
  name: Cubi Estate Locations API
  slug: cubi-estate-locations-api
- baseURL: https://mcp.cubi.estate
  baseurl_source: declared
  description: The Map API from Cubi Estate — 3 operation(s) for map.
  name: Cubi Estate Map API
  slug: cubi-estate-map-api
- baseURL: https://mcp.cubi.estate
  baseurl_source: declared
  description: The Newsletter API from Cubi Estate — 2 operation(s) for newsletter.
  name: Cubi Estate Newsletter API
  slug: cubi-estate-newsletter-api
- baseURL: https://mcp.cubi.estate
  baseurl_source: declared
  description: The Newsletter Assets API from Cubi Estate — 1 operation(s) for newsletter assets.
  name: Cubi Estate Newsletter Assets API
  slug: cubi-estate-newsletter-assets-api
- baseURL: https://mcp.cubi.estate
  baseurl_source: declared
  description: The Oauth API from Cubi Estate — 4 operation(s) for oauth.
  name: Cubi Estate OAuth API
  slug: cubi-estate-oauth-api
- baseURL: https://mcp.cubi.estate
  baseurl_source: declared
  conformant_ops: 0
  description: The Ping API from Cubi Estate — 1 operation(s) for ping.
  name: Cubi Estate Ping API
  slug: cubi-estate-ping-api
- baseURL: https://mcp.cubi.estate
  baseurl_source: declared
  description: The Pitch API from Cubi Estate — 5 operation(s) for pitch.
  name: Cubi Estate Pitch API
  slug: cubi-estate-pitch-api
- baseURL: https://mcp.cubi.estate
  baseurl_source: declared
  description: The Properties API from Cubi Estate — 2 operation(s) for properties.
  name: Cubi Estate Properties API
  slug: cubi-estate-properties-api
- baseURL: https://mcp.cubi.estate
  baseurl_source: declared
  description: The Provenance API from Cubi Estate — 1 operation(s) for provenance.
  name: Cubi Estate Provenance API
  slug: cubi-estate-provenance-api
- baseURL: https://mcp.cubi.estate
  baseurl_source: declared
  description: The R API from Cubi Estate — 1 operation(s) for r.
  name: Cubi Estate R API
  slug: cubi-estate-r-api
- baseURL: https://mcp.cubi.estate
  baseurl_source: declared
  description: The Regions API from Cubi Estate — 1 operation(s) for regions.
  name: Cubi Estate Regions API
  slug: cubi-estate-regions-api
- baseURL: https://mcp.cubi.estate
  baseurl_source: declared
  description: The Report API from Cubi Estate — 1 operation(s) for report.
  name: Cubi Estate Report API
  slug: cubi-estate-report-api
- baseURL: https://mcp.cubi.estate
  baseurl_source: declared
  description: The Resend API from Cubi Estate — 1 operation(s) for resend.
  name: Cubi Estate Resend API
  slug: cubi-estate-resend-api
- baseURL: https://mcp.cubi.estate
  baseurl_source: declared
  description: The Search API from Cubi Estate — 1 operation(s) for search.
  name: Cubi Estate Search API
  slug: cubi-estate-search-api
- baseURL: https://mcp.cubi.estate
  baseurl_source: declared
  description: The Stats API from Cubi Estate — 1 operation(s) for stats.
  name: Cubi Estate Stats API
  slug: cubi-estate-stats-api
- baseURL: https://mcp.cubi.estate
  baseurl_source: declared
  description: The Subscriptions API from Cubi Estate — 1 operation(s) for subscriptions.
  name: Cubi Estate Subscriptions API
  slug: cubi-estate-subscriptions-api
- baseURL: https://mcp.cubi.estate
  baseurl_source: declared
  conformant_ops: 0
  description: The .well Known API from Cubi Estate — 5 operation(s) for .well known.
  name: Cubi Estate .well Known API
  slug: cubi-estate-well-known-api
- baseURL: https://mcp.cubi.estate
  baseurl_source: declared
  description: The Whats App API from Cubi Estate — 1 operation(s) for whats app.
  name: Cubi Estate Whats App API
  slug: cubi-estate-whats-app-api
artifact_total: 82
asyncapis:
- description: ''
  name: Cubi Estate Webhooks
  slug: cubi-estate-webhooks
common:
- group: other
  href: https://artifacts.apis.io/cubi-estate/capabilities/cubi-estate-capability-edges.yml
  title: Cubi Estate Business Capability Map
  type: CapabilityMap
  url: capabilities/cubi-estate-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cubi-estate/agentic-access/cubi-estate-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cubi-estate-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/cubi-estate/plans/cubi-estate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cubi-estate-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cubi-estate/rules/cubi-estate-rules.yml
  title: ''
  type: Spectral
  url: rules/cubi-estate-rules.yml
- group: design
  href: https://artifacts.apis.io/cubi-estate/json-ld/cubi-estate-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cubi-estate-context.jsonld
- group: design
  href: https://artifacts.apis.io/cubi-estate/vocabulary/cubi-estate-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cubi-estate-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cubi-estate/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cubi-estate/asyncapi/cubi-estate-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cubi-estate-webhooks.yml
- group: design
  href: https://artifacts.apis.io/cubi-estate/data-model/cubi-estate-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cubi-estate-data-model.yml
- group: design
  href: https://artifacts.apis.io/cubi-estate/conventions/cubi-estate-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cubi-estate-conventions.yml
- group: design
  href: https://artifacts.apis.io/cubi-estate/conventions/cubi-estate-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cubi-estate-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cubi-estate/security/cubi-estate-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/cubi-estate-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cubi-estate/authentication/cubi-estate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cubi-estate-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cubi-estate/scopes/cubi-estate-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cubi-estate-scopes.yml
- group: design
  href: https://artifacts.apis.io/cubi-estate/lifecycle/cubi-estate-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cubi-estate-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cubi-estate/errors/cubi-estate-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cubi-estate-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cubi-estate/conformance/cubi-estate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cubi-estate-conformance.yml
- group: other
  href: https://artifacts.apis.io/cubi-estate/overlays/cubi-estate-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cubi-estate-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/cubi-estate/mcp/cubi-estate-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cubi-estate-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cubi-estate/mcp/cubi-estate-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cubi-estate-mcp.yml
- group: auth
  href: https://artifacts.apis.io/cubi-estate/well-known/cubi-estate-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cubi-estate-security.txt
- group: auth
  href: https://artifacts.apis.io/cubi-estate/well-known/cubi-estate-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cubi-estate-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/cubi-estate/well-known/cubi-estate-cubi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cubi-estate-cubi-security.txt
- group: agent
  href: https://artifacts.apis.io/cubi-estate/well-known/cubi-estate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cubi-estate-well-known.yml
- group: other
  href: https://artifacts.apis.io/cubi-estate/hosts/cubi-estate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cubi-estate-hosts.yml
- group: build
  href: https://artifacts.apis.io/cubi-estate/integrations/cubi-estate-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cubi-estate-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cubi-estate/vendors/cubi-estate-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cubi-estate-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.cubi.estate/
- group: auth
  href: https://artifacts.apis.io/cubi-estate/security/cubi-estate-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cubi-estate-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cubi-estate/security/cubi-estate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cubi-estate-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.cubi.estate/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cubi.estate/pricing
- group: start
  title: ''
  type: Login
  url: https://www.cubi.estate/login
- group: operate
  title: ''
  type: Support
  url: https://www.cubi.estate/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cubi.estate/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cubi.estate/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.cubi.estate/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cubi.estate/pricing
- group: start
  title: ''
  type: Login
  url: https://www.cubi.estate/login
- group: operate
  title: ''
  type: Support
  url: https://www.cubi.estate/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cubi.estate/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cubi.estate/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/cubi-estate/terms/cubi-estate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cubi-estate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cubi-estate/privacy/cubi-estate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cubi-estate-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cubi-estate/eligibility/cubi-estate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cubi-estate-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cubi-estate/ai-preferences/cubi-estate-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cubi-estate-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cubi-estate/data-license/cubi-estate-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cubi-estate-data-license.yml
created: '2026-11-04'
description: 'Cubi (CUBI ESTATE) is an AI property index and conversational search service for European real estate: per its own site, 2,580,000+ verified listings from 210+ agencies across 17 countries, re-checked daily, with plain-language search, map exploration, saved searches and price-drop alerts. Beyond the web chat at cubi.estate, it offers a connector for ChatGPT, Claude and Perplexity, a public read-only MCP server (registry name estate.cubi/cubi-properties, https://mcp.cubi.estate/mcp) and API access, plus listing and broker workflows for agencies. Its Impressum names the operator as Dmytro Taranenko, a sole trader (Empresário em Nome Individual) in Portugal.'
image: https://www.cubi.estate/icon.png?icon.3r522ns2ldpk4.png
json_schemas:
- name: AdminAgentConsentRequest
  property_count: 5
  slug: cubi-estate-admin-agent-consent-request
- name: AdminAllowlistApproveRequest
  property_count: 7
  slug: cubi-estate-admin-allowlist-approve-request
- name: AdminAnnounceEditRequest
  property_count: 7
  slug: cubi-estate-admin-announce-edit-request
- name: AdminAnnounceRequest
  property_count: 12
  slug: cubi-estate-admin-announce-request
- name: AdminPublishUpdateRequest
  property_count: 6
  slug: cubi-estate-admin-publish-update-request
- name: AgentAlertSubscribeRequest
  property_count: 11
  slug: cubi-estate-agent-alert-subscribe-request
- name: AgentCrossCitySearchRequest
  property_count: 15
  slug: cubi-estate-agent-cross-city-search-request
- name: AgentFilterRequest
  property_count: 29
  slug: cubi-estate-agent-filter-request
- name: AgentSearchRequest
  property_count: 9
  slug: cubi-estate-agent-search-request
- name: AgentSimilarRequest
  property_count: 13
  slug: cubi-estate-agent-similar-request
- name: AttrMintRequest
  property_count: 4
  slug: cubi-estate-attr-mint-request
- name: Body_list_properties_properties_post
  property_count: 2
  slug: cubi-estate-body-list-properties-properties-post
- name: Body_revoke_endpoint_oauth_revoke_post
  property_count: 3
  slug: cubi-estate-body-revoke-endpoint-oauth-revoke-post
- name: Body_token_endpoint_oauth_token_post
  property_count: 7
  slug: cubi-estate-body-token-endpoint-oauth-token-post
- name: GoldPatch
  property_count: 5
  slug: cubi-estate-gold-patch
- name: Label
  property_count: 6
  slug: cubi-estate-label
- name: PairVerdict
  property_count: 4
  slug: cubi-estate-pair-verdict
- name: PitchSubscribe
  property_count: 4
  slug: cubi-estate-pitch-subscribe
- name: PropertiesListResponse
  property_count: 2
  slug: cubi-estate-properties-list-response
- name: Verdict
  property_count: 10
  slug: cubi-estate-property-scraper-eval-exemplar-adj-review-web-verdict
- name: Verdict
  property_count: 4
  slug: cubi-estate-property-scraper-eval-mentions-review-web-verdict
- name: ProvenanceVerifyRequest
  property_count: 2
  slug: cubi-estate-provenance-verify-request
- name: ReleaseManifestRequest
  property_count: 9
  slug: cubi-estate-release-manifest-request
- name: SettingsPatch
  property_count: 37
  slug: cubi-estate-settings-patch
- name: UserMessage
  property_count: 2
  slug: cubi-estate-user-message
- name: WebContactRequest
  property_count: 15
  slug: cubi-estate-web-contact-request
jsonld:
- class_count: 119
  name: Cubi Estate Context
  property_count: 285
  slug: cubi-estate-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.cubi.estate; 12 tools listed.
  name: Cubi Estate MCP Server (cubi-properties)
  slug: cubi-estate-mcp-server-cubi-properties
modified: '2026-11-04'
name: Cubi Estate
nav: Providers
network: true
overview: 'Cubi Estate publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 42 APIs, including Admin API, Agent API, Alert API, and 39 more. Tagged areas include Company, Real Estate, Property Search, Artificial Intelligence, and MCP.


  The Cubi Estate catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Cubi Estate''s developer surface includes authentication, engineering blog, pricing, support, and 43 more developer resources.'
plans:
- name: Cubi Estate Plans Pricing
  plan_count: 2
  slug: cubi-estate-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Cubi Estate Rate Limits
  slug: cubi-estate-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Cubi Estate API Rules
  rule_count: 42
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 9
  slug: cubi-estate-rules
scopes:
- name: Cubi Estate Scopes
  scope_count: 2
  slug: cubi-estate-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 53.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.34
      facet: regulatory
      mean: 15.1
      score: 37.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 50.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.86
  coverage:
    artifact_dirs: 35
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 65.1
    developer_ergonomics: 29.7
    discoverability: 78.3
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 41
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Cubi Estate Authentication
  slug: cubi-estate-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Cubi Estate Domain Security
  slug: cubi-estate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cubi Estate Vulnerability Disclosure
  slug: cubi-estate-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: cubi-estate-compare-markets
  slug: cubi-estate-compare-markets
  url: https://artifacts.apis.io/cubi-estate/skills/cubi-estate-compare-markets.md
- name: cubi-estate-evaluate-a-listing-price
  slug: cubi-estate-evaluate-a-listing-price
  url: https://artifacts.apis.io/cubi-estate/skills/cubi-estate-evaluate-a-listing-price.md
- name: cubi-estate-search-and-inspect-a-listing
  slug: cubi-estate-search-and-inspect-a-listing
  url: https://artifacts.apis.io/cubi-estate/skills/cubi-estate-search-and-inspect-a-listing.md
slug: cubi-estate
tags:
- Company
- Real Estate
- Property Search
- Artificial Intelligence
- MCP
- Listings
- Europe
website: https://www.cubi.estate/
---
