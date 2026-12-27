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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: IPinfo Agentic Access
  operation_count: 53
  slug: ipinfo-agentic-access
  summary_line: 53 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.ipinfo.io
  baseurl_source: declared
  description: Abuse Contact API.
  name: IPinfo Abuse API
  phrasing_intents:
  - id: getAbuse
    intent: Look up the abuse contact for an IP
    question: Who is the abuse contact for a given IP address?
  phrasing_ops: 1
  slug: ipinfo-abuse-api
- baseURL: https://api.ipinfo.io
  baseurl_source: declared
  description: ASN API.
  name: IPinfo Asn API
  phrasing_intents:
  - id: getAsn
    intent: Get information about an autonomous system
    question: Which prefixes and peers belong to an AS number?
  phrasing_ops: 1
  slug: ipinfo-asn-api
- baseURL: https://api.ipinfo.io
  baseurl_source: declared
  description: IP to Phone Carrier Detection API.
  name: IPinfo Carrier API
  phrasing_intents:
  - id: getCarrier
    intent: Detect whether an IP is a mobile carrier IP
    question: Is this IP address being used by a mobile carrier?
  phrasing_ops: 1
  slug: ipinfo-carrier-api
- baseURL: https://api.ipinfo.io
  baseurl_source: declared
  description: IP to Company API.
  name: IPinfo Company API
  phrasing_intents:
  - id: getCompany
    intent: Get the company behind an IP address
    question: Which company operates a given IP address?
  phrasing_ops: 1
  slug: ipinfo-company-api
- baseURL: https://api.ipinfo.io
  baseurl_source: declared
  description: Hosted Domains API.
  name: IPinfo Domains API
  phrasing_intents:
  - id: getDomains
    intent: List domains hosted on an IP
    question: Which websites are hosted on a given IP address?
  phrasing_ops: 1
  slug: ipinfo-domains-api
- baseURL: https://api.ipinfo.io
  baseurl_source: declared
  conformant_ops: 0
  description: General API.
  name: IPinfo General API
  phrasing_intents:
  - id: getCurrentInformation
    intent: Look up information about my own IP
    question: What location and timezone is my own IP address in?
  - id: getInformationByIp
    intent: Look up information about an IP address
    question: Which country, city and timezone is a given IP address in?
  - id: getMe
    intent: Check my API token limits and access
    question: How many requests does my API token have left?
  - id: batch
    intent: Bulk enrich a list of IP addresses
    question: Can I enrich a whole list of IP addresses in one request?
  - id: summarize
    intent: Summarize up to 500,000 IP addresses
    question: Can I get a summary of up to 500,000 IP addresses with top cities and ASNs?
  - id: map
    intent: Map up to 500,000 IP addresses on a map
    question: Can I visualize up to 500,000 IP addresses on an interactive map?
  phrasing_ops: 6
  slug: ipinfo-general-api
- baseURL: https://api.ipinfo.io
  baseurl_source: declared
  description: IPinfo Core API - Core IP information service.
  name: IPinfo Core API
  phrasing_intents:
  - id: getCurrentCoreInformation
    intent: Look up core IP info for my IP
    question: What geolocation and ASN details does IPinfo have about the IP my browser is using?
  - id: getCoreInformationByIp
    intent: Look up core IP info for an IP
    question: How do I get geolocation and ASN details for a specific IP address?
  - id: getCurrentCoreField
    intent: Get one field from my IP's core info
    question: Can I fetch just the country field from the core IP info for my IP?
  - id: getCoreFieldByIp
    intent: Get one field from an IP's core info
    question: Can I fetch just the city field from core IP info for a given IP?
  phrasing_ops: 4
  slug: ipinfo-ipinfo-core-api
- baseURL: https://api.ipinfo.io
  baseurl_source: declared
  description: IPinfo Lite API - IPinfo's free API service for country and ASN information.
  name: IPinfo Lite API
  phrasing_intents:
  - id: getCurrentLiteInformation
    intent: Get lightweight info about my IP
    question: What country and continent is my own IP address in?
  - id: getLiteInformationByIp
    intent: Get lightweight info about an IP
    question: What country and continent is a given IP address in?
  - id: getCurrentLiteField
    intent: Get one field from my IP's lightweight info
    question: What ASN is my own IP address in?
  - id: getLiteFieldByIp
    intent: Get one field from an IP's lightweight info
    question: What ASN does a given IP address belong to?
  phrasing_ops: 4
  slug: ipinfo-ipinfo-lite-api
- baseURL: https://api.ipinfo.io
  baseurl_source: declared
  description: IPinfo Max API - Most comprehensive IP intelligence with residential proxy detection.
  name: IPinfo Max API
  phrasing_intents:
  - id: getMaxInformationByIp
    intent: Get full IP intelligence for an IP
    question: Can I get geolocation, ASN and privacy flags for an IP in one call?
  phrasing_ops: 1
  slug: ipinfo-ipinfo-max-api
- baseURL: https://api.ipinfo.io
  baseurl_source: declared
  description: IPinfo Plus API - Enhanced IP information service with mobile and anonymity detection.
  name: IPinfo Plus API
  phrasing_intents:
  - id: getCurrentPlusInformation
    intent: Get full Plus IP info for my IP
    question: What does my own IP address look like to IPinfo Plus?
  - id: getPlusInformationByIp
    intent: Get full Plus IP info for an IP
    question: What geolocation and ASN details does a given IP address have?
  - id: getCurrentPlusField
    intent: Get one Plus field for my IP
    question: Is my current IP address from a mobile network?
  - id: getPlusFieldByIp
    intent: Get one Plus field for an IP
    question: Which carrier is a given IP address on?
  phrasing_ops: 4
  slug: ipinfo-ipinfo-plus-api
- baseURL: https://api.ipinfo.io
  baseurl_source: declared
  description: IPinfo Places API - Building-level IP intelligence for physical locations.
  name: IPinfo Places API
  phrasing_intents:
  - id: getPlaceByIp
    intent: Get the building-level place for an IP
    question: Which venue is an IP address located at, like a hotel or airport?
  phrasing_ops: 1
  slug: ipinfo-places-api
- baseURL: https://api.ipinfo.io
  baseurl_source: declared
  description: Privacy Detection Standard API.
  name: IPinfo privacy detection API
  phrasing_intents:
  - id: getPrivacyInformationByIp
    intent: Detect whether an IP uses a VPN, proxy or Tor
    question: Is this IP address using a VPN or proxy?
  phrasing_ops: 1
  slug: ipinfo-privacy-detection-api
- baseURL: https://api.ipinfo.io
  baseurl_source: declared
  description: Privacy Detection Extended API with detailed methodologies.
  name: IPinfo privacy detection extended API
  phrasing_intents:
  - id: getPrivacyExtendedByIp
    intent: Get extended privacy flags for an IP
    question: Is this IP address a VPN, proxy or Tor node?
  phrasing_ops: 1
  slug: ipinfo-privacy-detection-extended-api
- baseURL: https://api.ipinfo.io
  baseurl_source: declared
  description: IP Ranges API.
  name: IPinfo Ranges API
  phrasing_intents:
  - id: getRanges
    intent: Get IP ranges for a domain
    question: Which IP ranges does a company operate?
  phrasing_ops: 1
  slug: ipinfo-ranges-api
- baseURL: https://api.ipinfo.io
  baseurl_source: declared
  description: Residential Proxy Detection API.
  name: IPinfo residential proxy detection API
  phrasing_intents:
  - id: getResidentialProxyByIp
    intent: Detect residential proxy activity for an IP
    question: Is this IP address a residential proxy?
  phrasing_ops: 1
  slug: ipinfo-residential-proxy-detection-api
- baseURL: https://api.ipinfo.io
  baseurl_source: declared
  description: Single info API.
  name: IPinfo Single API
  phrasing_intents:
  - id: getCurrentIp
    intent: Get my own public IP address
    question: What public IP address is my current connection using?
  - id: getIpByIp
    intent: Look up a public IP address
    question: How do I get the geolocation of a public IP address?
  - id: getCurrentHostname
    intent: Get the hostname of my current IP
    question: What hostname is my current IP address resolved to?
  - id: getHostnameByIp
    intent: Look up the hostname of a public IP
    question: How do I find the hostname associated with a public IP address?
  - id: getCurrentCity
    intent: Get the city of my current IP
    question: Which city is my current IP address located in?
  - id: getCityByIp
    intent: Look up the city of a public IP
    question: How do I get the city name for a given public IP address?
  - id: getCurrentRegion
    intent: Get the region of my current IP
    question: Which region or state is my current IP address located in?
  - id: getRegionByIp
    intent: Get the region for an IP
    question: Which region was the IP address located in?
  phrasing_ops: 18
  slug: ipinfo-single-api
- baseURL: https://api.ipinfo.io
  baseurl_source: declared
  description: IP WHOIS API
  name: IPinfo Whois API
  phrasing_intents:
  - id: getWhoisNetByWhoisnetid
    intent: Look up WHOIS for a network by net ID
    question: How do I get the WHOIS record for a network using its net ID?
  - id: getWhoisNetByWhoisip
    intent: Look up WHOIS for a network by IP
    question: Which organization owns a given IP address?
  - id: getWhoisNetByDomain
    intent: Look up WHOIS records for an organization domain
    question: Who owns the network behind a given organization domain?
  - id: getWhoisNetAS{asn}
    intent: Look up WHOIS for a network by ASN
    question: How do I get the WHOIS record for an autonomous system number?
  - id: getWhoisOrgByWhoisorgid
    intent: Look up WHOIS for an organization by org ID
    question: How do I get the WHOIS record for an organization using its org ID?
  - id: getWhoisPocByWhoispoc
    intent: Look up WHOIS for a point of contact
    question: How do I find the contact details for a point of contact?
  phrasing_ops: 6
  slug: ipinfo-whois-api
arazzos:
- description: Resolve an IP to its abuse contact and the domains hosted on it.
  name: IPinfo Abuse Contact and Hosted Domains
  slug: ipinfo-abuse-reporting-workflow
- description: Verify token access, then pull ASN detail and the domain ranges behind it.
  name: IPinfo ASN Prefix Reconnaissance
  slug: ipinfo-asn-prefix-recon-workflow
- description: Bulk-enrich a list of IPs, then pull the full record for one focus IP.
  name: IPinfo Batch Enrich then Detail
  slug: ipinfo-batch-then-detail-workflow
- description: Resolve an IP address to its full record and then to the company operating it.
  name: IPinfo IP to Operating Company
  slug: ipinfo-ip-to-company-workflow
- description: Discover the caller's own public IP and then pull full IP intelligence for it.
  name: IPinfo Enrich My Current IP
  slug: ipinfo-my-ip-enrichment-workflow
- description: Generate a summary report for a list of IPs, then a map visualization for them.
  name: IPinfo Summarize and Map IP Addresses
  slug: ipinfo-summarize-and-map-workflow
- description: Screen an IP for privacy/anonymizer signals and confirm residential proxy use.
  name: IPinfo IP Threat Screening
  slug: ipinfo-threat-screening-workflow
artifact_total: 181
collections:
- collection_type: postman
  name: IPinfo.io OpenAPI Specification abuse API
  slug: postman-ipinfo-abuse-api
- collection_type: postman
  name: IPinfo.io OpenAPI Specification abuse asn API
  slug: postman-ipinfo-asn-api
- collection_type: postman
  name: IPinfo.io OpenAPI Specification abuse carrier API
  slug: postman-ipinfo-carrier-api
- collection_type: postman
  name: IPinfo.io OpenAPI Specification abuse company API
  slug: postman-ipinfo-company-api
- collection_type: postman
  name: IPinfo.io OpenAPI Specification abuse domains API
  slug: postman-ipinfo-domains-api
- collection_type: postman
  name: IPinfo.io OpenAPI Specification abuse general API
  slug: postman-ipinfo-general-api
- collection_type: postman
  name: IPinfo.io OpenAPI Specification abuse ipinfo core API
  slug: postman-ipinfo-ipinfo-core-api
- collection_type: postman
  name: IPinfo.io OpenAPI Specification abuse ipinfo lite API
  slug: postman-ipinfo-ipinfo-lite-api
- collection_type: postman
  name: IPinfo.io OpenAPI Specification abuse ipinfo max API
  slug: postman-ipinfo-ipinfo-max-api
- collection_type: postman
  name: IPinfo.io OpenAPI Specification abuse ipinfo plus API
  slug: postman-ipinfo-ipinfo-plus-api
- collection_type: postman
  name: IPinfo.io OpenAPI Specification abuse places API
  slug: postman-ipinfo-places-api
- collection_type: postman
  name: IPinfo.io OpenAPI Specification abuse privacy detection API
  slug: postman-ipinfo-privacy-detection-api
- collection_type: postman
  name: IPinfo.io OpenAPI Specification abuse privacy detection extended API
  slug: postman-ipinfo-privacy-detection-extended-api
- collection_type: postman
  name: IPinfo.io OpenAPI Specification abuse ranges API
  slug: postman-ipinfo-ranges-api
- collection_type: postman
  name: IPinfo.io OpenAPI Specification abuse residential proxy detection API
  slug: postman-ipinfo-residential-proxy-detection-api
- collection_type: postman
  name: IPinfo.io OpenAPI Specification abuse single API
  slug: postman-ipinfo-single-api
- collection_type: postman
  name: IPinfo.io OpenAPI Specification abuse whois API
  slug: postman-ipinfo-whois-api
- collection_type: open
  name: IPinfo.io OpenAPI Specification abuse API
  slug: open-ipinfo-abuse-api
- collection_type: open
  name: IPinfo.io OpenAPI Specification abuse asn API
  slug: open-ipinfo-asn-api
- collection_type: open
  name: IPinfo.io OpenAPI Specification abuse carrier API
  slug: open-ipinfo-carrier-api
- collection_type: open
  name: IPinfo.io OpenAPI Specification abuse company API
  slug: open-ipinfo-company-api
- collection_type: open
  name: IPinfo.io OpenAPI Specification abuse domains API
  slug: open-ipinfo-domains-api
- collection_type: open
  name: IPinfo.io OpenAPI Specification abuse general API
  slug: open-ipinfo-general-api
- collection_type: open
  name: IPinfo.io OpenAPI Specification abuse ipinfo core API
  slug: open-ipinfo-ipinfo-core-api
- collection_type: open
  name: IPinfo.io OpenAPI Specification abuse ipinfo lite API
  slug: open-ipinfo-ipinfo-lite-api
- collection_type: open
  name: IPinfo.io OpenAPI Specification abuse ipinfo max API
  slug: open-ipinfo-ipinfo-max-api
- collection_type: open
  name: IPinfo.io OpenAPI Specification abuse ipinfo plus API
  slug: open-ipinfo-ipinfo-plus-api
- collection_type: open
  name: IPinfo.io OpenAPI Specification abuse places API
  slug: open-ipinfo-places-api
- collection_type: open
  name: IPinfo.io OpenAPI Specification abuse privacy detection API
  slug: open-ipinfo-privacy-detection-api
- collection_type: open
  name: IPinfo.io OpenAPI Specification abuse privacy detection extended API
  slug: open-ipinfo-privacy-detection-extended-api
- collection_type: open
  name: IPinfo.io OpenAPI Specification abuse ranges API
  slug: open-ipinfo-ranges-api
- collection_type: open
  name: IPinfo.io OpenAPI Specification abuse residential proxy detection API
  slug: open-ipinfo-residential-proxy-detection-api
- collection_type: open
  name: IPinfo.io OpenAPI Specification abuse single API
  slug: open-ipinfo-single-api
- collection_type: open
  name: IPinfo.io OpenAPI Specification abuse whois API
  slug: open-ipinfo-whois-api
- collection_type: open
  name: IPinfo.io OpenAPI Specification
  slug: open-ipinfo
common:
- group: other
  href: https://artifacts.apis.io/ipinfo/capabilities/ipinfo-capability-edges.yml
  title: IPinfo Business Capability Map
  type: CapabilityMap
  url: capabilities/ipinfo-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/ipinfo/plans/ipinfo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ipinfo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ipinfo/rate-limits/ipinfo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ipinfo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ipinfo/finops/ipinfo-finops.yml
  title: ''
  type: FinOps
  url: finops/ipinfo-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/ipinfo/overview
- group: agent
  href: https://artifacts.apis.io/ipinfo/agentic-access/ipinfo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ipinfo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ipinfo/security/ipinfo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ipinfo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ipinfo/authentication/ipinfo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ipinfo-authentication.yml
- group: design
  href: https://artifacts.apis.io/ipinfo/arazzo/ipinfo-abuse-reporting-workflow.yml
  title: IPinfo Abuse Contact and Hosted Domains
  type: Arazzo
  url: arazzo/ipinfo-abuse-reporting-workflow.yml
- group: design
  href: https://artifacts.apis.io/ipinfo/arazzo/ipinfo-asn-prefix-recon-workflow.yml
  title: IPinfo ASN Prefix Reconnaissance
  type: Arazzo
  url: arazzo/ipinfo-asn-prefix-recon-workflow.yml
- group: design
  href: https://artifacts.apis.io/ipinfo/arazzo/ipinfo-batch-then-detail-workflow.yml
  title: IPinfo Batch Enrich then Detail
  type: Arazzo
  url: arazzo/ipinfo-batch-then-detail-workflow.yml
- group: design
  href: https://artifacts.apis.io/ipinfo/arazzo/ipinfo-ip-to-company-workflow.yml
  title: IPinfo IP to Operating Company
  type: Arazzo
  url: arazzo/ipinfo-ip-to-company-workflow.yml
- group: design
  href: https://artifacts.apis.io/ipinfo/arazzo/ipinfo-my-ip-enrichment-workflow.yml
  title: IPinfo Enrich My Current IP
  type: Arazzo
  url: arazzo/ipinfo-my-ip-enrichment-workflow.yml
- group: design
  href: https://artifacts.apis.io/ipinfo/arazzo/ipinfo-summarize-and-map-workflow.yml
  title: IPinfo Summarize and Map IP Addresses
  type: Arazzo
  url: arazzo/ipinfo-summarize-and-map-workflow.yml
- group: design
  href: https://artifacts.apis.io/ipinfo/arazzo/ipinfo-threat-screening-workflow.yml
  title: IPinfo IP Threat Screening
  type: Arazzo
  url: arazzo/ipinfo-threat-screening-workflow.yml
- group: build
  href: https://artifacts.apis.io/ipinfo/packages/ipinfo-packages.yml
  title: ''
  type: Packages
  url: packages/ipinfo-packages.yml
- group: agent
  href: https://artifacts.apis.io/ipinfo/mcp/ipinfo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ipinfo-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ipinfo/llms/ipinfo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ipinfo-llms.txt
- group: agent
  href: https://artifacts.apis.io/ipinfo/well-known/ipinfo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ipinfo-well-known.yml
- group: other
  href: https://artifacts.apis.io/ipinfo/overlays/ipinfo-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ipinfo-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/ipinfo/conformance/ipinfo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ipinfo-conformance.yml
- group: design
  href: https://artifacts.apis.io/ipinfo/errors/ipinfo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ipinfo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ipinfo/lifecycle/ipinfo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ipinfo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ipinfo/conventions/ipinfo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ipinfo-conventions.yml
- group: design
  href: https://artifacts.apis.io/ipinfo/data-model/ipinfo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ipinfo-data-model.yml
- group: build
  href: https://artifacts.apis.io/ipinfo/cli/ipinfo-cli.yml
  title: IPinfo CLI command surface
  type: CLI
  url: cli/ipinfo-cli.yml
- group: company
  title: ''
  type: Website
  url: https://ipinfo.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ipinfo.io/developers
- group: start
  title: ''
  type: Signup
  url: https://ipinfo.io/signup
- group: start
  title: ''
  type: Login
  url: https://ipinfo.io/login
- group: commercial
  title: ''
  type: Pricing
  url: https://ipinfo.io/pricing
- group: start
  title: Dashboard
  type: Console
  url: https://ipinfo.io/account
- group: company
  title: ''
  type: Blog
  url: https://ipinfo.io/blog
- group: operate
  title: ''
  type: Support
  url: https://support.ipinfo.io
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ipinfo.io
- group: operate
  title: ''
  type: ChangeLog
  url: https://ipinfo.io/changelog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ipinfo.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ipinfo.io/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://ipinfo.io/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ipinfo
- group: build
  title: IPinfo CLI
  type: CLI
  url: https://github.com/ipinfo/cli
- group: build
  title: mmdbctl (MMDB File Management CLI)
  type: CLI
  url: https://github.com/ipinfo/mmdbctl
- group: build
  title: Summarize IPs Tool
  type: Tools
  url: https://ipinfo.io/tools/summarize-ips
- group: build
  title: Map IPs Tool
  type: Tools
  url: https://ipinfo.io/tools/map
- group: build
  title: Sample Database Repository
  type: CodeExamples
  url: https://github.com/ipinfo/sample-database
- group: build
  title: Rails Example App
  type: CodeExamples
  url: https://github.com/ipinfo/rails-example
- group: build
  title: Docker Image
  type: CodeExamples
  url: https://github.com/ipinfo/docker
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/ipinfo/main/rules/ipinfo-spectral-rules.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/ipinfo/main/vocabulary/ipinfo-vocabulary.yml
- group: design
  title: ''
  type: JSONLD
  url: https://raw.githubusercontent.com/api-evangelist/ipinfo/main/json-ld/ipinfo-context.jsonld
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: commercial
  href: https://artifacts.apis.io/ipinfo/terms/ipinfo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ipinfo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ipinfo/privacy/ipinfo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ipinfo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ipinfo/eligibility/ipinfo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ipinfo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ipinfo/ai-preferences/ipinfo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ipinfo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ipinfo/data-license/ipinfo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ipinfo-data-license.yml
created: '2026-05-28'
description: IPinfo is an IP address data and intelligence platform that provides geolocation (country, region, city, coordinates, postal, timezone), ASN data, company association, mobile carrier identification, hosted domains lookup, privacy detection (VPN, proxy, Tor, relay, hosting), residential proxy detection, WHOIS, IP ranges, abuse contacts, and an IP-to-Places product. Data is available via a unified REST API (Lite, Core, Plus, Max, Enterprise tiers), a Batch Enrichment endpoint, and downloadable databases (CSV, MMDB, JSON, Parquet). Authentication uses access tokens via Basic Auth, Bearer Token, or query parameter; dual-stack IPv4/IPv6 endpoints are available.
examples:
- key_count: 6
  name: IPinfo Abuse Response Example
  slug: ipinfo-abuse-response-example
- key_count: 14
  name: IPinfo Asn Response Example
  slug: ipinfo-asn-response-example
- key_count: 3
  name: IPinfo Carrier Response Example
  slug: ipinfo-carrier-response-example
- key_count: 3
  name: IPinfo Company Response Example
  slug: ipinfo-company-response-example
- key_count: 9
  name: IPinfo Core Response Example
  slug: ipinfo-core-response-example
- key_count: 4
  name: IPinfo Domains Response Example
  slug: ipinfo-domains-response-example
- key_count: 15
  name: IPinfo Full Response Example
  slug: ipinfo-full-response-example
- key_count: 8
  name: IPinfo Lite Response Example
  slug: ipinfo-lite-response-example
- key_count: 11
  name: IPinfo Max Response Example
  slug: ipinfo-max-response-example
- key_count: 3
  name: IPinfo Me Response Example
  slug: ipinfo-me-response-example
- key_count: 6
  name: IPinfo Places Response Example
  slug: ipinfo-places-response-example
- key_count: 10
  name: IPinfo Plus Response Example
  slug: ipinfo-plus-response-example
- key_count: 7
  name: IPinfo Prefix Example
  slug: ipinfo-prefix-example
- key_count: 7
  name: IPinfo Prefix6 Example
  slug: ipinfo-prefix6-example
- key_count: 16
  name: IPinfo Privacy Extended Response Example
  slug: ipinfo-privacy-extended-response-example
- key_count: 6
  name: IPinfo Privacy Response Example
  slug: ipinfo-privacy-response-example
- key_count: 4
  name: IPinfo Ranges Response Example
  slug: ipinfo-ranges-response-example
- key_count: 4
  name: IPinfo Residential Proxy Response Example
  slug: ipinfo-residential-proxy-response-example
- key_count: 4
  name: IPinfo Whois Asn Response Example
  slug: ipinfo-whois-asn-response-example
- key_count: 4
  name: IPinfo Whois Domain Response Example
  slug: ipinfo-whois-domain-response-example
- key_count: 4
  name: IPinfo Whois Ip Response Example
  slug: ipinfo-whois-ip-response-example
- key_count: 4
  name: IPinfo Whois Net Id Response Example
  slug: ipinfo-whois-net-id-response-example
- key_count: 4
  name: IPinfo Whois Org Response Example
  slug: ipinfo-whois-org-response-example
- key_count: 4
  name: IPinfo Whois Poc Response Example
  slug: ipinfo-whois-poc-response-example
features:
- description: City, region, country, postal code, coordinates, and timezone for any IP.
  name: IP Geolocation
- description: Autonomous System Number, organization, domain, type, peers, upstreams, downstreams, and prefixes.
  name: ASN Data
- description: Organization name, type, and domain associated with an IP block.
  name: Company Identification
- description: Carrier name, Mobile Country Code (MCC), and Mobile Network Code (MNC).
  name: Mobile Carrier Detection
- description: List of domains hosted on an IP address (up to 1,000 per request).
  name: Hosted Domains
- description: Identifies VPN, proxy, Tor, relay, and hosting provider anonymization services.
  name: Privacy Detection
- description: Detects residential, mobile, and datacenter proxies with last-seen recency.
  name: Residential Proxy Detection
- description: Network administrator address, email, and phone for reporting abuse.
  name: Abuse Contact
- description: WHOIS lookup by Net ID, IP, domain, ASN, organization, or point-of-contact.
  name: WHOIS
- description: Bulk lookup of up to thousands of IPs in a single request.
  name: Batch Enrichment
- description: Daily-refreshed CSV, MMDB, JSON, and Parquet database files.
  name: Database Downloads
- description: Dual-stack service with explicit v4.api.ipinfo.io and v6.api.ipinfo.io endpoints.
  name: IPv4 and IPv6 Support
- description: Request a single field (plaintext) or filtered object (JSON) per lookup.
  name: Field Filtering
- description: High-availability service with 50-200 ms typical response time.
  name: 99.999% Uptime
finops:
- has_sources: true
  method: derived
  name: IPinfo Finops
  primary_unit: database download
  service_category: ''
  slug: ipinfo-finops
  template: false
image: https://ipinfo.io/static/images/logo.svg
integrations:
- description: IPinfo Splunk app and lookups for SIEM enrichment.
  name: Splunk
- description: Logstash filter plugin for IPinfo MMDB database enrichment.
  name: Elastic / Logstash
- description: Enrich edge requests with IPinfo data inside Workers.
  name: Cloudflare Workers
- description: Serverless enrichment using IPinfo SDKs and Lambda layers.
  name: AWS Lambda
- description: Bulk database loads of IPinfo data for analytical warehouses.
  name: Snowflake
- description: Use IPinfo enrichment in Datadog dashboards and detection rules.
  name: Datadog
- description: Use IPinfo SDKs (Rails, Node, Python, etc.) in Heroku apps.
  name: Heroku
- description: Official Docker image and Compose files for self-hosted enrichment.
  name: Docker
- description: Install the IPinfo CLI and mmdbctl via Homebrew tap.
  name: Homebrew
json_schemas:
- name: AbuseResponse
  property_count: 6
  slug: ipinfo-abuse-response
- name: AsnResponse
  property_count: 14
  slug: ipinfo-asn-response
- name: CarrierResponse
  property_count: 3
  slug: ipinfo-carrier-response
- name: CompanyResponse
  property_count: 3
  slug: ipinfo-company-response
- name: CoreResponse
  property_count: 9
  slug: ipinfo-core-response
- name: DomainsResponse
  property_count: 4
  slug: ipinfo-domains-response
- name: FullResponse
  property_count: 15
  slug: ipinfo-full-response
- name: LiteResponse
  property_count: 8
  slug: ipinfo-lite-response
- name: MaxResponse
  property_count: 11
  slug: ipinfo-max-response
- name: MeResponse
  property_count: 3
  slug: ipinfo-me-response
- name: PlacesResponse
  property_count: 6
  slug: ipinfo-places-response
- name: PlusResponse
  property_count: 10
  slug: ipinfo-plus-response
- name: Prefix
  property_count: 7
  slug: ipinfo-prefix
- name: Prefix6
  property_count: 7
  slug: ipinfo-prefix6
- name: PrivacyExtendedResponse
  property_count: 16
  slug: ipinfo-privacy-extended-response
- name: PrivacyResponse
  property_count: 6
  slug: ipinfo-privacy-response
- name: RangesResponse
  property_count: 4
  slug: ipinfo-ranges-response
- name: ResidentialProxyResponse
  property_count: 4
  slug: ipinfo-residential-proxy-response
- name: WhoisAsnResponse
  property_count: 4
  slug: ipinfo-whois-asn-response
- name: WhoisDomainResponse
  property_count: 4
  slug: ipinfo-whois-domain-response
- name: WhoisIpResponse
  property_count: 4
  slug: ipinfo-whois-ip-response
- name: WhoisNetIdResponse
  property_count: 4
  slug: ipinfo-whois-net-id-response
- name: WhoisOrgResponse
  property_count: 4
  slug: ipinfo-whois-org-response
- name: WhoisPocResponse
  property_count: 4
  slug: ipinfo-whois-poc-response
json_structures:
- name: IPinfo Abuse Response Structure
  property_count: 6
  slug: ipinfo-abuse-response-structure
- name: IPinfo Asn Response Structure
  property_count: 14
  slug: ipinfo-asn-response-structure
- name: IPinfo Carrier Response Structure
  property_count: 3
  slug: ipinfo-carrier-response-structure
- name: IPinfo Company Response Structure
  property_count: 3
  slug: ipinfo-company-response-structure
- name: IPinfo Core Response Structure
  property_count: 9
  slug: ipinfo-core-response-structure
- name: IPinfo Domains Response Structure
  property_count: 4
  slug: ipinfo-domains-response-structure
- name: IPinfo Full Response Structure
  property_count: 15
  slug: ipinfo-full-response-structure
- name: IPinfo Lite Response Structure
  property_count: 8
  slug: ipinfo-lite-response-structure
- name: IPinfo Max Response Structure
  property_count: 11
  slug: ipinfo-max-response-structure
- name: IPinfo Me Response Structure
  property_count: 3
  slug: ipinfo-me-response-structure
- name: IPinfo Places Response Structure
  property_count: 6
  slug: ipinfo-places-response-structure
- name: IPinfo Plus Response Structure
  property_count: 10
  slug: ipinfo-plus-response-structure
- name: IPinfo Prefix Structure
  property_count: 7
  slug: ipinfo-prefix-structure
- name: IPinfo Prefix6 Structure
  property_count: 7
  slug: ipinfo-prefix6-structure
- name: IPinfo Privacy Extended Response Structure
  property_count: 16
  slug: ipinfo-privacy-extended-response-structure
- name: IPinfo Privacy Response Structure
  property_count: 6
  slug: ipinfo-privacy-response-structure
- name: IPinfo Ranges Response Structure
  property_count: 4
  slug: ipinfo-ranges-response-structure
- name: IPinfo Residential Proxy Response Structure
  property_count: 4
  slug: ipinfo-residential-proxy-response-structure
- name: IPinfo Whois Asn Response Structure
  property_count: 4
  slug: ipinfo-whois-asn-response-structure
- name: IPinfo Whois Domain Response Structure
  property_count: 4
  slug: ipinfo-whois-domain-response-structure
- name: IPinfo Whois Ip Response Structure
  property_count: 4
  slug: ipinfo-whois-ip-response-structure
- name: IPinfo Whois Net Id Response Structure
  property_count: 4
  slug: ipinfo-whois-net-id-response-structure
- name: IPinfo Whois Org Response Structure
  property_count: 4
  slug: ipinfo-whois-org-response-structure
- name: IPinfo Whois Poc Response Structure
  property_count: 4
  slug: ipinfo-whois-poc-response-structure
jsonld:
- class_count: 31
  name: Ipinfo Context
  property_count: 104
  slug: ipinfo-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.ipinfo.io over HTTP; 6 tools listed.
  name: IPinfo MCP Server
  slug: ipinfo
modified: '2026-09-16'
name: IPinfo
nav: Providers
network: true
overview: 'IPinfo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Abuse API, Asn API, Carrier API, and 14 more. Tagged areas include IP Intelligence, IP Geolocation, ASN, Privacy Detection, and VPN Detection.


  The IPinfo catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  IPinfo''s developer surface includes authentication, CLI, signup flow, pricing, developer console, engineering blog, support, and 49 more developer resources.'
plans:
- name: IPinfo Plans Pricing
  plan_count: 5
  slug: ipinfo-plans-pricing
- name: IPinfo Price Estimates
  plan_count: 0
  slug: ipinfo-price-estimates
random_paper: 5
rate_limits:
- limit_count: 9
  name: IPinfo Rate Limits
  slug: ipinfo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: IPinfo — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: ipinfo-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: IPinfo API Rules
  rule_count: 30
  severity_counts:
    error: 4
    hint: 0
    info: 2
    warn: 24
  slug: ipinfo-spectral-rules
score:
  band: strong
  composite: 65.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 20.4
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.01
  coverage:
    artifact_dirs: 44
    catalog_earned: 75.9
    catalog_earned_first_party: 12.0
    catalog_gap: 39.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 78.3
    developer_ergonomics: 89.5
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 65.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 17
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ipinfo/ipinfo-2026-06-20T183555.png
security:
- kind: authentication
  name: IPinfo Authentication
  slug: ipinfo-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: IPinfo Domain Security
  slug: ipinfo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ipinfo
solutions:
- description: Free, unlimited tier with country, continent, and ASN attributes.
  name: IPinfo Lite
- description: Paid tier with 16 attributes including city-level geolocation and basic privacy detection.
  name: IPinfo Core
- description: Paid tier with 32 attributes including carrier data and named privacy services.
  name: IPinfo Plus
- description: Paid tier with 35 attributes including residential proxy detection.
  name: IPinfo Max
- description: Custom tier with 40+ attributes, full WHOIS, IP ranges, dedicated account manager.
  name: IPinfo Enterprise
- description: Downloadable IP database in CSV, MMDB, JSON, and Parquet for offline lookups.
  name: IPinfo Database
tags:
- IP Intelligence
- IP Geolocation
- ASN
- Privacy Detection
- VPN Detection
- Threat Intelligence
- Network Data
- Mobile Carrier
- WHOIS
- Public APIs
- Development
use_cases:
- description: Block or flag traffic from VPNs, proxies, Tor, and known abuse sources.
  name: Fraud Prevention
- description: Personalize content, pricing, and language based on visitor country and city.
  name: Geo-Targeted Content
- description: Enforce geographic licensing or regulatory restrictions on content access.
  name: Compliance and Geofencing
- description: Enrich SIEM, SOAR, and EDR events with IP context for faster triage.
  name: Cybersecurity and Threat Intelligence
- description: Attribute conversions, dedupe sessions, and segment by carrier or ASN.
  name: Ad Tech and Marketing Analytics
- description: Add geolocation, ASN, and privacy flags to web, application, and network logs.
  name: Log Enrichment
- description: Identify datacenter and hosting-provider IPs that are likely bots.
  name: Bot Detection
- description: Detect anomalous logins from unusual countries or proxy networks.
  name: Account Takeover Prevention
- description: Surface visitor location and ISP to support agents in real time.
  name: Customer Support Triage
- description: Look up ASN peering, prefixes, and abuse contacts during incident response.
  name: Network Engineering
website: https://ipinfo.io
---
