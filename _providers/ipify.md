---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ipify Agentic Access
  operation_count: 5
  slug: ipify-agentic-access
  summary_line: 5 operations
api_count: 3
apis:
- baseURL: https://geo.ipify.org/api/v2
  baseurl_source: contract
  description: Account balance and credit utilities.
  name: ipify Account API
  phrasing_intents:
  - id: getAccountBalance
    intent: Check my geolocation credit balance
    question: How many geolocation credits are left on my API key?
  phrasing_ops: 1
  slug: ipify-account-api
- baseURL: https://geo.ipify.org/api/v2
  baseurl_source: contract
  description: Resolve an IP, domain, or email to a country, region, city, and ISP.
  name: ipify Geolocation API
  phrasing_intents:
  - id: getCountryLocation
    intent: Look up an IP's country and ISP
    question: Which country is a given IP address located in?
  - id: getCountryCityLocation
    intent: Look up an IP's city and ISP
    question: What city and timezone is an IP address in?
  - id: getCountryCityVpnLocation
    intent: Look up an IP's city, ISP and VPN block
    question: Is a given IP address a VPN or proxy?
  phrasing_ops: 3
  slug: ipify-geolocation-api
- baseURL: https://api.ipify.org
  baseurl_source: declared
  description: Operations that return the caller's public IP address.
  name: ipify IP Address API
  phrasing_intents:
  - id: getPublicIp
    intent: Get my public IP address
    question: What public IPv4 address is my request coming from?
  phrasing_ops: 1
  slug: ipify-ip-address-api
artifact_total: 44
collections:
- collection_type: open
  name: ipify IP Geolocation Account API
  slug: open-ipify-account-api
- collection_type: open
  name: ipify IP Account Geolocation API
  slug: open-ipify-geolocation-api
- collection_type: open
  name: ipify IP Geolocation Account IP Address API
  slug: open-ipify-ip-address-api
- collection_type: open
  name: ipify Public IP Address API
  slug: open-ipify-ip-api
common:
- group: design
  href: https://artifacts.apis.io/ipify/rules/ipify-rules.yml
  title: ''
  type: Spectral
  url: rules/ipify-rules.yml
- group: design
  href: https://artifacts.apis.io/ipify/rules/ipify-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/ipify-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/ipify/data-model/ipify-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ipify-data-model.yml
- group: design
  href: https://artifacts.apis.io/ipify/errors/ipify-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ipify-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ipify/conformance/ipify-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ipify-conformance.yml
- group: other
  href: https://artifacts.apis.io/ipify/overlays/ipify-account-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ipify-account-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ipify/hosts/ipify-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ipify-hosts.yml
- group: other
  href: https://artifacts.apis.io/ipify/vendors/ipify-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ipify-vendors.yml
- group: build
  href: https://artifacts.apis.io/ipify/packages/ipify-packages.yml
  title: ''
  type: Packages
  url: packages/ipify-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://geo.ipify.org/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://geo.ipify.org/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://geo.ipify.org/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gregce
- group: company
  title: ''
  type: Blog
  url: https://geo.ipify.org/blog
- group: other
  href: https://artifacts.apis.io/ipify/capabilities/ipify-capability-edges.yml
  title: ipify Business Capability Map
  type: CapabilityMap
  url: capabilities/ipify-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/rdegges/ipify-api/issues
- group: commercial
  title: MIT
  type: License
  url: https://github.com/rdegges/ipify-api/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/ipify/agentic-access/ipify-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ipify-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ipify/security/ipify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ipify-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ipify/authentication/ipify-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ipify-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.ipify.org/
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: build
  title: ipify-api (server)
  type: GitHubRepository
  url: https://github.com/rdegges/ipify-api
- group: build
  title: python-ipify
  type: GitHubRepository
  url: https://github.com/rdegges/python-ipify
- group: build
  title: go-ipify
  type: GitHubRepository
  url: https://github.com/rdegges/go-ipify
- group: design
  href: https://artifacts.apis.io/ipify/json-ld/ipify-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ipify-context.jsonld
- group: design
  href: https://artifacts.apis.io/ipify/rules/ipify-rules.yml
  title: ''
  type: SpectralRules
  url: rules/ipify-rules.yml
- group: design
  href: https://artifacts.apis.io/ipify/vocabulary/ipify-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ipify-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/ipify/plans/ipify-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ipify-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ipify/rate-limits/ipify-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ipify-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ipify/finops/ipify-finops.yml
  title: ''
  type: FinOps
  url: finops/ipify-finops.yml
created: '2026-05-28'
description: ipify operates two complementary IP APIs. The free Public IP Address API (api.ipify.org, api6.ipify.org, api64.ipify.org) returns the caller's public IPv4, IPv6, or dual-stack address as plain text, JSON, or JSONP — with no authentication, no rate limit, and no logging. The paid IP Geolocation API (geo.ipify.org), operated by WhoisXML API, resolves an IP, domain, or email to a country/region/city, ISP, and Autonomous System (ASN) profile using credit-metered subscription plans.
examples:
- key_count: 1
  name: Geolocation Api Account Balance Example
  slug: geolocation-api-account-balance-example
- key_count: 5
  name: Geolocation Api Geolocation Response Example
  slug: geolocation-api-geolocation-response-example
- key_count: 1
  name: Ip Api Ip Response Example
  slug: ip-api-ip-response-example
features:
- description: Return the caller's public IPv4, IPv6, or dual-stack address with zero authentication.
  name: Public IP Lookup
- description: Plain text, JSON, or JSONP — pick what the client speaks natively.
  name: Multi-Format Response
- description: Resolve IP, domain, or email to country/region/city, ISP, and ASN.
  name: Credit-Metered Geolocation
- description: Optionally return up to five reverse-DNS associated domains for an IP.
  name: Reverse DNS Lookup
- description: Query remaining credits on the API key in real time.
  name: Account Balance Endpoint
- description: Hard 100 requests/second per API key on the Geolocation API.
  name: 100 req/s Rate Ceiling
- description: The free public IP server is MIT/Unlicense-licensed Go (github.com/rdegges/ipify-api).
  name: Open Source Server
finops:
- has_sources: true
  method: generated
  name: ipify Finops
  primary_unit: ''
  service_category: IP Intelligence + Geolocation
  slug: ipify-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ipify.png
integrations:
- description: Geolocation product line is part of WhoisXML API's broader IP/DNS intelligence catalog.
  name: WhoisXML API
- description: Public IP API server (rdegges/ipify-api) is deployed on Heroku.
  name: Heroku
- description: Bash, C, Clojurescript, Crystal, Dart, Elixir, Go, Java, Kotlin, .NET, Node.js, Objective-C, PHP, Python, R, Rust, Swift, Xojo, and more.
  name: 20+ Community Client Libraries
json_schemas:
- name: AccountBalanceResponse
  property_count: 1
  slug: geolocation-api-account-balance
- name: GeolocationResponse
  property_count: 5
  slug: geolocation-api-geolocation-response
- name: IpResponse
  property_count: 1
  slug: ip-api-ip-response
json_structures:
- name: Geolocation Api Account Balance Structure
  property_count: 1
  slug: geolocation-api-account-balance-structure
- name: Geolocation Api Geolocation Response Structure
  property_count: 5
  slug: geolocation-api-geolocation-response-structure
- name: Ip Api Ip Response Structure
  property_count: 1
  slug: ip-api-ip-response-structure
jsonld:
- class_count: 6
  name: Ipify Context
  property_count: 18
  slug: ipify-context
layout: provider
modified: '2026-05-29'
name: ipify
nav: Providers
network: true
overview: 'ipify is listed with 3 APIs on the [APIs.io](https://apis.io/) network: Account API, Geolocation API, and IP Address API. Tagged areas include Development, IP Address, Geolocation, IP Intelligence, and Public APIs.


  The ipify catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  ipify''s developer surface includes engineering blog, authentication, and 29 more developer resources.'
plans:
- name: ipify Plans Pricing
  plan_count: 6
  slug: ipify-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 4
  name: ipify Rate Limits
  slug: ipify-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: ipify — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: ipify-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 37
  extends: []
  name: ipify API Rules
  rule_count: 37
  severity_counts:
    error: 15
    hint: 0
    info: 5
    warn: 17
  slug: ipify-rules
score:
  band: thin
  composite: 33.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    - against: base
      contribution: -3.65
      facet: open_source
      score: 0.0
      weight: 0.1
    base: 36.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.61
  coverage:
    artifact_dirs: 32
    catalog_earned: 71.4
    catalog_earned_first_party: 0.0
    catalog_gap: 43.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 32.0
    developer_ergonomics: 37.2
    discoverability: 71.4
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  open_source:
    applies: true
    score: 0.0
  previous_composite: 33.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 5
      marker_coverage: 100.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ipify/ipify-2026-06-20T183551.png
security:
- kind: authentication
  name: ipify Authentication
  slug: ipify-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: ipify Domain Security
  slug: ipify-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ipify
solutions:
- description: Drop-in HTTP call to api.ipify.org with no signup. Best for client-side IP discovery.
  name: Free Public IP Lookup
- description: Credit-metered Geolocation API for backend enrichment of inbound traffic.
  name: Server-Side IP Geolocation
- description: Geolocation API with `reverseIp=1` for associating an IP with up to five domains.
  name: Reverse IP Enrichment
tags:
- Development
- IP Address
- Geolocation
- IP Intelligence
- Public APIs
use_cases:
- description: Bootstrapping cloud instances that need to know their own egress IP.
  name: Cloud Server Provisioning
- description: Configuring SSH/VPN tunnels that need the client's current public IP.
  name: Firewall Tunneling Setup
- description: Personalize banners, currency, or language based on visitor country/city.
  name: Geotargeted Content
- description: Flag suspicious traffic by ASN, ISP, or geographic mismatch.
  name: Fraud Detection
- description: Block or restrict access from disallowed regions or countries.
  name: Compliance Geofencing
- description: Cross-reference IP origin with AS classification (Hosting vs ISP) for traffic scoring.
  name: Bot and Scraping Defense
website: https://www.ipify.org/
---
