---
access_model:
  confidence: medium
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
  - security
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: SOAX Agentic Access
  operation_count: 10
  slug: soax-agentic-access
  summary_line: 10 operations · 2 acting
api_count: 2
apis:
- baseURL: https://partner.api.soax.com
  baseurl_source: spec
  description: 'The SOAX Web Data API extracts fully rendered HTML, screenshots, XHR responses, and structured data from any public website. It handles JavaScript rendering, CAPTCHA solving, fingerprinting, headless '
  name: SOAX Web Data API
  phrasing_intents:
  - id: fetchWebContent
    intent: Fetch rendered web content
    question: How do I get the fully rendered HTML of a JavaScript-heavy page?
  phrasing_ops: 1
  slug: soax-web-data-api
- baseURL: https://partner.api.soax.com
  baseurl_source: spec
  description: E-commerce pricing and inventory data
  name: SOAX Ecommerce Data API
  phrasing_intents:
  - id: fetchEcommerceData
    intent: Extract product data from an e-commerce page
    question: How do I get real-time pricing and stock levels for a product on Amazon or eBay?
  phrasing_ops: 1
  slug: soax-ecommerce-data-api
- baseURL: https://partner.api.soax.com
  baseurl_source: spec
  description: Retrieve available cities, regions, carriers, and ISPs for proxy targeting
  name: SOAX Geo Targeting API
  phrasing_intents:
  - id: listCities
    intent: List cities for geo-targeting
    question: Which cities can I target with a proxy in a given country?
  - id: listRegions
    intent: List regions for geo-targeting
    question: What regions or states can I target with a proxy?
  - id: listMobileCarriers
    intent: List mobile carriers for mobile targeting
    question: Which mobile carriers can I target with mobile proxies?
  - id: listWifiIsps
    intent: List WiFi ISPs for residential targeting
    question: Which WiFi ISPs can I target with residential proxies?
  phrasing_ops: 4
  slug: soax-geo-targeting-api
- baseURL: https://partner.api.soax.com
  baseurl_source: spec
  description: Manage whitelisted IP addresses for proxy authentication
  name: SOAX IP Whitelist API
  phrasing_intents:
  - id: listWhitelistedIps
    intent: List the IPs whitelisted on a proxy package
    question: Which IP addresses are whitelisted on my proxy package slot?
  - id: updateWhitelistedIp
    intent: Add or update an IP on a proxy package whitelist
    question: How do I add an IP address to a proxy package's whitelist?
  - id: detachWhitelistedIp
    intent: Remove an IP from a proxy package whitelist
    question: How do I take an IP address off a proxy package's allowlist?
  phrasing_ops: 3
  slug: soax-ip-whitelist-api
- baseURL: https://partner.api.soax.com
  baseurl_source: spec
  description: Search engine result page extraction
  name: SOAX SERP Data API
  phrasing_intents:
  - id: fetchSerpData
    intent: Extract search engine results
    question: Can I get Google or Bing search results for a specific city?
  phrasing_ops: 1
  slug: soax-serp-data-api
- description: The Account API from SOAX, for account.
  name: SOAX Account API
  phrasing_intents:
  - id: get_account_v1_account_get
    intent: Get my account details
    question: What plan am I on and when was my account created?
  - id: get_account_credits_v1_account_credits_get
    intent: View my credit blocks
    question: How many credit blocks do I have left?
  - id: get_account_subscription_v1_account_subscription_get
    intent: Get my active subscription
    question: What subscription plan am I currently on?
  - id: list_account_invoices_v1_account_invoices_get
    intent: List my invoices
    question: Which invoices have I been billed for?
  - id: download_account_invoice_v1_account_invoices__invoice_id__download_get
    intent: Download an invoice as PDF
    question: Can I download my invoice as a PDF?
  phrasing_ops: 5
  slug: soax-account-api
- description: The Analytics API from SOAX, for analytics.
  name: SOAX Analytics API
  phrasing_intents:
  - id: get_summary_v1_proxy_analytics_summary_post
    intent: Summarize proxy usage for a date range
    question: How much proxy traffic did I use last month?
  - id: get_traffic_breakdown_v1_proxy_analytics_traffic_post
    intent: Break down proxy traffic by dimension
    question: Which countries or networks used the most proxy traffic?
  - id: get_credits_burned_v1_proxy_analytics_credits_burned_post
    intent: Show proxy credits burned by tier
    question: How many credits did each proxy tier burn this month?
  - id: get_usage_log_v1_proxy_analytics_log_post
    intent: List per-request proxy usage
    question: What proxy requests went through my account yesterday?
  - id: start_usage_log_export_v1_proxy_analytics_log_export_post
    intent: Export the proxy usage log to CSV
    question: How do I export all my proxy usage to a CSV file?
  - id: get_usage_log_export_status_v1_proxy_analytics_log_export__job_id__get
    intent: Check a proxy usage export job
    question: Is my proxy usage CSV export ready to download?
  - id: download_usage_log_export_v1_proxy_analytics_log_export__job_id__download_get
    intent: Download a proxy usage CSV export
    question: How do I download the CSV of a finished proxy usage export?
  phrasing_ops: 7
  slug: soax-analytics-api
- description: The API Keys API from SOAX, for api keys.
  name: SOAX API Keys API
  phrasing_intents:
  - id: get_api_key_me_v1_api_keys_me_get
    intent: Get my own API key details
    question: Which scopes and rate limits does my current API key have?
  - id: list_api_keys_v1_api_keys__get
    intent: List all my API keys
    question: What API keys have I created for my account?
  - id: create_api_key_v1_api_keys__post
    intent: Create a new API key
    question: How do I create a new API key with limited scopes?
  - id: revoke_api_key_v1_api_keys__key_id__delete
    intent: Revoke an API key
    question: How do I disable an API key I no longer use?
  phrasing_ops: 4
  slug: soax-api-keys-api
- description: The Firewall API from SOAX, for firewall.
  name: SOAX Firewall API
  phrasing_intents:
  - id: check_url_blocked_v1_proxy_firewall_blocklist_get
    intent: Check whether a host is blocked by the firewall
    question: Is a particular website blocked by the SOAX firewall?
  phrasing_ops: 1
  slug: soax-firewall-api
- description: The Locations API from SOAX, for locations.
  name: SOAX Locations API
  phrasing_intents:
  - id: get_package_countries_v1_proxy_packages__package_id__locations_countries_get
    intent: List countries available in a proxy package
    question: Which countries can I proxy from with a given package?
  - id: get_package_country_regions_v1_proxy_packages__package_id__locations_countries__cc__regions_get
    intent: List regions in a country for a package
    question: What regions are available in a country for my proxy package?
  - id: get_package_cities_v1_proxy_packages__package_id__locations_countries__cc__cities_get
    intent: List cities in a region of a country for a package
    question: Which cities in a region of a country can I proxy from with a package?
  - id: get_package_country_isps_v1_proxy_packages__package_id__locations_countries__cc__isps_get
    intent: List ISPs in a region of a country for a package
    question: Which ISPs can I target in a region of a country with a package?
  - id: get_country_asns_v1_proxy_packages__package_id__locations_countries__cc__asns_get
    intent: List ASNs in a region of a country for a package
    question: Which autonomous systems can I target in a region of a country with a package?
  - id: get_country_city_zip_codes_v1_proxy_packages__package_id__locations_countries__cc__zip_codes_get
    intent: List zip codes in a city of a country for a package
    question: Which zip codes in a city of a country can I proxy from with a package?
  - id: get_proxy_tiers_v1_proxy_locations_tiers_get
    intent: List proxy tiers
    question: What proxy tiers are available for my packages?
  - id: get_proxy_countries_v1_proxy_locations_countries_get
    intent: List proxy countries
    question: Which countries can I proxy from, and what tier do they carry?
  phrasing_ops: 8
  slug: soax-locations-api
- description: The Packages API from SOAX, for packages.
  name: SOAX Packages API
  phrasing_intents:
  - id: list_organization_packages_v1_proxy_packages_get
    intent: List proxy packages
    question: Which proxy packages does my organization have?
  - id: create_proxy_package_v1_proxy_packages_post
    intent: Create a proxy package
    question: How do I create a proxy package for my organization?
  - id: get_package_detail_v1_proxy_packages__package_id__get
    intent: Get a proxy package's details
    question: What countries and ports does a specific proxy package allow?
  - id: update_proxy_package_v1_proxy_packages__package_id__patch
    intent: Update a proxy package
    question: Can I pause a proxy package without deleting it?
  - id: delete_proxy_package_v1_proxy_packages__package_id__delete
    intent: Delete a proxy package
    question: How do I delete a proxy package I no longer use?
  - id: get_package_connection_string_v1_proxy_packages__package_id__connection_string_get
    intent: Get a proxy package's connection strings
    question: What connection strings can I use for a proxy package?
  - id: rotate_proxy_package_password_v1_proxy_packages__package_id__rotate_password_post
    intent: Rotate a proxy package's password
    question: How do I rotate the password on a proxy package?
  - id: bulk_pause_proxy_packages_v1_proxy_packages_pause_post
    intent: Pause several proxy packages
    question: Can I pause multiple proxy packages at once?
  phrasing_ops: 17
  slug: soax-packages-api
- description: The Stateful Sessions API from SOAX, for stateful sessions.
  name: SOAX Stateful Sessions API
  phrasing_intents:
  - id: create_stateful_session_v1_proxy_packages__package_id__stateful_sessions_post
    intent: Create a stateful session on a proxy package
    question: How do I create a long-lived session on a proxy package?
  - id: list_stateful_sessions_v1_proxy_packages__package_id__stateful_sessions_get
    intent: List stateful sessions on a proxy package
    question: Which stateful sessions are running on my proxy package?
  - id: get_stateful_session_v1_proxy_packages__package_id__stateful_sessions__session_id__get
    intent: Get a stateful session
    question: What are the details of one stateful session?
  - id: update_stateful_session_v1_proxy_packages__package_id__stateful_sessions__session_id__put
    intent: Update a stateful session (PUT)
    question: Can I rename a stateful session with a PUT request?
  - id: update_stateful_session_v1_proxy_packages__package_id__stateful_sessions__session_id__patch
    intent: Update a stateful session (PATCH)
    question: Can I patch a stateful session's name or status?
  - id: delete_stateful_session_v1_proxy_packages__package_id__stateful_sessions__session_id__delete
    intent: Delete a stateful session
    question: How do I delete a single stateful session?
  - id: rotate_stateful_session_v1_proxy_packages__package_id__stateful_sessions__session_id__rotate_post
    intent: Rotate a session to a new exit IP
    question: Can I rotate a session to a new exit IP with a POST?
  - id: rotate_stateful_session_via_link_v1_proxy_packages__package_id__stateful_sessions__session_id__rotate_get
    intent: Rotate a session through its rotation link
    question: How do I rotate a session using the rotation link?
  phrasing_ops: 12
  slug: soax-stateful-sessions-api
artifact_total: 51
collections:
- collection_type: open
  name: SOAX Proxy Management Ecommerce Data API
  slug: open-soax-ecommerce-data-api
- collection_type: open
  name: SOAX Proxy Management Ecommerce Data Geo Targeting API
  slug: open-soax-geo-targeting-api
- collection_type: open
  name: SOAX Proxy Management Ecommerce Data IP Whitelist API
  slug: open-soax-ip-whitelist-api
- collection_type: open
  name: SOAX Proxy Management API
  slug: open-soax-proxy-management-api
- collection_type: open
  name: SOAX Proxy Management Ecommerce Data SERP Data API
  slug: open-soax-serp-data-api
- collection_type: open
  name: SOAX Proxy Management Ecommerce Data Web Data API
  slug: open-soax-web-data-api
common:
- group: design
  href: https://artifacts.apis.io/soax/rules/soax-rules.yml
  title: ''
  type: Spectral
  url: rules/soax-rules.yml
- group: design
  href: https://artifacts.apis.io/soax/rules/soax-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/soax-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/soax/json-ld/soax-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/soax-context.jsonld
- group: agent
  href: https://artifacts.apis.io/soax/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/soax/data-model/soax-data-model.yml
  title: ''
  type: DataModel
  url: data-model/soax-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://soax.com/trust
- group: design
  href: https://artifacts.apis.io/soax/errors/soax-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/soax-problem-types.yml
- group: design
  href: https://artifacts.apis.io/soax/conformance/soax-conformance.yml
  title: ''
  type: Conformance
  url: conformance/soax-conformance.yml
- group: agent
  href: https://artifacts.apis.io/soax/llms/soax-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/soax-llms.txt
- group: other
  href: https://artifacts.apis.io/soax/a2a/soax-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/soax-a2a.yml
- group: auth
  href: https://artifacts.apis.io/soax/well-known/soax-helpcenter-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/soax-helpcenter-security.txt
- group: agent
  href: https://artifacts.apis.io/soax/well-known/soax-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/soax-well-known.yml
- group: other
  href: https://artifacts.apis.io/soax/hosts/soax-hosts.yml
  title: ''
  type: Hosts
  url: hosts/soax-hosts.yml
- group: other
  href: https://artifacts.apis.io/soax/vendors/soax-vendors.yml
  title: ''
  type: Vendors
  url: vendors/soax-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://soax.com/legal/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://soax.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://soax.com/legal/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.soax.com
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.soax.com/getting-started/what-is-soax
- group: docs
  title: ''
  type: APIReference
  url: https://developers.soax.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/soax/plans/soax-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/soax-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/soax/rate-limits/soax-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/soax-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/soax/finops/soax-finops.yml
  title: ''
  type: FinOps
  url: finops/soax-finops.yml
- group: agent
  href: https://artifacts.apis.io/soax/agentic-access/soax-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/soax-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/soax/security/soax-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/soax-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/soax/security/soax-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soax-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/soax/authentication/soax-authentication.yml
  title: ''
  type: Authentication
  url: authentication/soax-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/soax-network
- group: company
  title: ''
  type: Website
  url: https://soax.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.soax.com/
- group: operate
  title: ''
  type: Help Center
  url: https://helpcenter.soax.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://soax.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://soax.com/blog/
- group: design
  href: https://artifacts.apis.io/soax/rules/soax-rules.yml
  title: ''
  type: SpectralRules
  url: rules/soax-rules.yml
- group: design
  href: https://artifacts.apis.io/soax/vocabulary/soax-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/soax-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/soax/json-ld/soax-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/soax-context.jsonld
- group: build
  href: https://artifacts.apis.io/soax/examples/soax-fetch-content-example.json
  title: ''
  type: Examples
  url: examples/soax-fetch-content-example.json
- group: build
  title: ''
  type: Integrations
  url: https://soax.com/integrations
- group: other
  href: https://artifacts.apis.io/soax/compliance/soax-compliance.yml
  title: ''
  type: Attestations
  url: compliance/soax-compliance.yml
created: '2025-02-21'
description: SOAX provides enterprise-grade proxy infrastructure and web data extraction APIs for developers and data teams. With 155M+ residential IPs, 33M+ mobile IPs, and 300K+ datacenter IPs across 195+ countries, SOAX enables web scraping, CAPTCHA bypass, geo-targeted data collection, and anti-bot circumvention at scale. The Web Data API handles JavaScript rendering, session management, and headless browser automation automatically.
examples:
- key_count: 4
  name: SOAX Fetch Content Example
  slug: soax-fetch-content-example
finops:
- has_sources: true
  method: derived
  name: SOAX Finops
  primary_unit: subscription
  service_category: ''
  slug: soax-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/soax.png
json_schemas:
- name: UsageLogRequest
  property_count: 13
  slug: soax-app-interfaces-api-schemas-v1-analytics-usage-log-request
- name: CarriersResponse
  property_count: 1
  slug: soax-carriers-response
- name: CitiesResponse
  property_count: 1
  slug: soax-cities-response
- name: DetachIpRequest
  property_count: 0
  slug: soax-detach-ip-request
- name: EcommerceRequest
  property_count: 3
  slug: soax-ecommerce-request
- name: EcommerceResponse
  property_count: 7
  slug: soax-ecommerce-response
- name: SOAX Fetch Content Request
  property_count: 4
  slug: soax-fetch-request
- name: IpListResponse
  property_count: 1
  slug: soax-ip-list-response
- name: IpOperationResponse
  property_count: 3
  slug: soax-ip-operation-response
- name: IspsResponse
  property_count: 1
  slug: soax-isps-response
- name: PackageCreateRequest
  property_count: 22
  slug: soax-package-create-request
- name: PackageDetailResponse
  property_count: 33
  slug: soax-package-detail-response
- name: PackageUpdateRequest
  property_count: 22
  slug: soax-package-update-request
- name: PackageWriteResponse
  property_count: 32
  slug: soax-package-write-response
- name: RegionsResponse
  property_count: 1
  slug: soax-regions-response
- name: SerpRequest
  property_count: 6
  slug: soax-serp-request
- name: SerpResponse
  property_count: 5
  slug: soax-serp-response
- name: StatefulSessionResponse
  property_count: 20
  slug: soax-stateful-session-response
- name: UpdateIpRequest
  property_count: 0
  slug: soax-update-ip-request
json_structures:
- name: SOAX Fetch Request Structure
  property_count: 0
  slug: soax-fetch-request-structure
jsonld:
- class_count: 39
  name: Soax Context
  property_count: 0
  slug: soax-context
layout: provider
modified: '2026-05-19'
name: SOAX
nav: Providers
network: true
overview: 'SOAX publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Web Data API, Ecommerce Data API, Geo Targeting API, and 9 more. Tagged areas include Proxy, Web Scraping, Residential Proxies, Mobile Proxies, and Datacenter Proxies.


  The SOAX catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  SOAX''s developer surface includes support, getting-started guide, API reference, authentication, documentation, pricing, engineering blog, and 32 more developer resources.'
plans:
- name: SOAX Plans Pricing
  plan_count: 6
  slug: soax-plans-pricing
- name: SOAX Price Estimates
  plan_count: 0
  slug: soax-price-estimates
random_paper: 3
rate_limits:
- limit_count: 5
  name: SOAX Rate Limits
  slug: soax-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SOAX — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: soax-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: SOAX API Rules
  rule_count: 9
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 5
  slug: soax-rules
score:
  band: strong
  composite: 56.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.07
      facet: regulatory
      mean: 15.1
      score: 28.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.86
  coverage:
    artifact_dirs: 39
    catalog_earned: 76.0
    catalog_earned_first_party: 12.0
    catalog_gap: 39.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 31.8
    contract_quality: 71.7
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 16.7
  previous_composite: 56.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 41.7
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/soax/soax-2026-06-20T194119.png
security:
- kind: authentication
  name: SOAX Authentication
  slug: soax-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: SOAX Domain Security
  slug: soax-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: SOAX Trust Center
  slug: soax-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 1
skills:
- name: soax-ip-whitelist-management
  slug: soax-ip-whitelist-management
  url: https://artifacts.apis.io/soax/skills/soax-ip-whitelist-management.md
slug: soax
tags:
- Proxy
- Web Scraping
- Residential Proxies
- Mobile Proxies
- Datacenter Proxies
- Data Extraction
- Anti-Bot Bypass
website: https://soax.com/
---
