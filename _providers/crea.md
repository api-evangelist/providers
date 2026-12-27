---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - scopes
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: CREA (REALTOR.ca) Agentic Access
  operation_count: 38
  slug: crea-agentic-access
  summary_line: 38 operations · 2 acting
api_count: 3
apis:
- baseURL: https://ddfapi.realtor.ca/odata/v1
  baseurl_source: declared
  description: Get details about each destination linked to the Technology Provider
  name: CREA (REALTOR.ca) Destination API
  slug: crea-destination-api
- baseURL: https://ddfapi.realtor.ca/odata/v1
  baseurl_source: declared
  description: Create Lead
  name: CREA (REALTOR.ca) Lead API
  slug: crea-lead-api
- baseURL: https://ddfapi.realtor.ca/odata/v1
  baseurl_source: declared
  description: This transaction is used to retrieve Member list for the specific board. Boards can access Member information of other Boards based on permissions granted.
  name: CREA (REALTOR.ca) Member API
  slug: crea-member-api
- baseURL: https://ddfapi.realtor.ca/odata/v1
  baseurl_source: declared
  description: This transaction is used to retrieve Office details for the specific board. Boards can access Office information of other Boards based on permissions granted.
  name: CREA (REALTOR.ca) Office API
  slug: crea-office-api
- baseURL: https://ddfapi.realtor.ca/odata/v1
  baseurl_source: declared
  description: The OpenHouse API from CREA (REALTOR.ca) — 2 operation(s) for openhouse.
  name: CREA (REALTOR.ca) Open House API
  slug: crea-openhouse-api
- baseURL: https://ddfapi.realtor.ca/odata/v1
  baseurl_source: declared
  description: Get Properties
  name: CREA (REALTOR.ca) Property API
  slug: crea-property-api
artifact_total: 21
collections:
- collection_type: open
  name: API Collection
  slug: open-crea-identity-openid-configuration
- collection_type: open
  name: REALTOR.ca Board API Documentation
  slug: open-crea-realtor-ca-board-api
- collection_type: open
  name: REALTOR.ca DDF® Web API Documentation
  slug: open-crea-realtor-ca-ddf-web-api-swagger-endpoint
- collection_type: open
  name: REALTOR.ca DDF® Web API Documentation
  slug: open-crea-realtor-ca-ddf-web-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.crea.ca/media-hub/news/
- group: other
  href: https://artifacts.apis.io/crea/capabilities/crea-capability-edges.yml
  title: CREA (REALTOR.ca) Business Capability Map
  type: CapabilityMap
  url: capabilities/crea-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/crea/overlays/crea-realtor-ca-ddf-web-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/crea-realtor-ca-ddf-web-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/crea/overlays/crea-realtor-ca-ddf-web-api-swagger-endpoint-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/crea-realtor-ca-ddf-web-api-swagger-endpoint-overlay.yaml
- group: other
  href: https://artifacts.apis.io/crea/overlays/crea-realtor-ca-board-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/crea-realtor-ca-board-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/crea/agentic-access/crea-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/crea-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/crea/security/crea-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/crea-vulnerability-disclosure.yml
- group: auth
  title: CREA security contact, RFC 9116 security.txt (the estate's only disclosure channel; the Policy page it advertises returns 404)
  type: Security
  url: https://www.crea.ca/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/crea/security/crea-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crea-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/crea/well-known/crea-well-known.yml
  title: Indexed /.well-known/ probe results across every CREA and REALTOR.ca host
  type: WellKnown
  url: well-known/crea-well-known.yml
- group: auth
  href: https://artifacts.apis.io/crea/well-known/crea-security.txt
  title: Harvested copy of https://www.crea.ca/.well-known/security.txt (2026-07-26)
  type: SecurityTxt
  url: well-known/crea-security.txt
- group: auth
  href: https://artifacts.apis.io/crea/authentication/crea-authentication.yml
  title: OAuth 2.0 client-credentials profile for every REALTOR.ca API
  type: Authentication
  url: authentication/crea-authentication.yml
- group: auth
  href: https://artifacts.apis.io/crea/scopes/crea-scopes.yml
  title: Five scopes advertised by identity.crea.ca, two of them documented
  type: OAuthScopes
  url: scopes/crea-scopes.yml
- group: design
  href: https://artifacts.apis.io/crea/conventions/crea-conventions.yml
  title: OData query surface, two pagination models, UTC timestamps, replication pattern, no idempotency, no published rate limits
  type: Conventions
  url: conventions/crea-conventions.yml
- group: design
  href: https://artifacts.apis.io/crea/errors/crea-problem-types.yml
  title: Both published error tables plus both response envelopes
  type: ErrorCatalog
  url: errors/crea-problem-types.yml
- group: design
  href: https://artifacts.apis.io/crea/lifecycle/crea-lifecycle.yml
  title: Versioning, deprecation practice, support and the absence of a status page or SLA
  type: Lifecycle
  url: lifecycle/crea-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/crea/changelog/crea-changelog.yml
  title: 24 dated DDF Web API releases, 2022-06-08 to 2026-05-07
  type: ChangeLog
  url: changelog/crea-changelog.yml
- group: design
  href: https://artifacts.apis.io/crea/conformance/crea-conformance.yml
  title: OData v4, OAuth/OIDC and RESO alignment - RESO-aligned but not RESO-certified
  type: Conformance
  url: conformance/crea-conformance.yml
- group: design
  href: https://artifacts.apis.io/crea/data-model/crea-data-model.yml
  title: Entity graph derived from the OpenAPI schemas and key-reference fields
  type: DataModel
  url: data-model/crea-data-model.yml
- group: build
  href: https://artifacts.apis.io/crea/packages/crea-packages.yml
  title: No first-party SDKs; two community npm packages and a dlt source
  type: Packages
  url: packages/crea-packages.yml
- group: agent
  href: https://artifacts.apis.io/crea/mcp/crea-mcp.yml
  title: Candidate MCP tool surface derived from the OpenAPI, plus the third-party crea-ddf-mcp server
  type: X-MCPServerCandidate
  url: mcp/crea-mcp.yml
- group: build
  href: https://artifacts.apis.io/crea/mcp/crea-tool-crosswalk.yml
  title: Every agent tool bound to its backing REST operation
  type: ToolCrosswalk
  url: mcp/crea-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/crea/llms/crea-llms.txt
  title: Generated llms.txt (CREA publishes none)
  type: LLMsTxt
  url: llms/crea-llms.txt
- group: design
  href: https://artifacts.apis.io/crea/components/crea-components.yml
  title: Mandatory Powered by REALTOR.ca badge embeds
  type: Components
  url: components/crea-components.yml
- group: agent
  href: https://artifacts.apis.io/crea/skills/_index.yml
  title: Five packaged agent skills for the REALTOR.ca APIs
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/crea/skills/crea-authenticate-and-query-listings.md
  title: Authenticate and query REALTOR.ca DDF listings
  type: AgentSkill
  url: skills/crea-authenticate-and-query-listings.md
- group: agent
  href: https://artifacts.apis.io/crea/skills/crea-replicate-ddf-feed.md
  title: Replicate a DDF feed into your own database
  type: AgentSkill
  url: skills/crea-replicate-ddf-feed.md
- group: agent
  href: https://artifacts.apis.io/crea/skills/crea-send-lead-to-realtor.md
  title: Send a consumer lead to a REALTOR
  type: AgentSkill
  url: skills/crea-send-lead-to-realtor.md
- group: agent
  href: https://artifacts.apis.io/crea/skills/crea-pull-board-roster.md
  title: Pull a member board roster from the REALTOR.ca Board API
  type: AgentSkill
  url: skills/crea-pull-board-roster.md
- group: agent
  href: https://artifacts.apis.io/crea/skills/crea-comply-with-ddf-display-rules.md
  title: Comply with DDF display and analytics rules
  type: AgentSkill
  url: skills/crea-comply-with-ddf-display-rules.md
- group: start
  title: The DDF Web API Redoc site is the entire developer surface; there is no separate portal
  type: DeveloperPortal
  url: https://ddfapi-docs.realtor.ca/
- group: start
  title: DDF Web API Quickstart Overview - prerequisites, get a token, first call, first OData query
  type: GettingStarted
  url: https://ddfapi-docs.realtor.ca/#section/Quickstart-Overview
- group: company
  title: ''
  type: Website
  url: https://www.crea.ca/
- group: company
  title: REALTOR.ca national consumer listing portal
  type: Website
  url: https://www.realtor.ca/
- group: company
  title: ''
  type: About
  url: https://www.crea.ca/who-we-are/
- group: docs
  title: REALTOR.ca DDF Web API documentation
  type: Documentation
  url: https://ddfapi-docs.realtor.ca/
- group: docs
  title: REALTOR.ca Board API documentation
  type: Documentation
  url: https://boardapi-docs.realtor.ca/
- group: auth
  title: CREA OpenID Connect discovery document, served anonymously
  type: Authentication
  url: https://identity.crea.ca/.well-known/openid-configuration
- group: start
  title: REALTOR.ca DDF Dashboard, member login via sso.realtor.ca
  type: Login
  url: https://ddf.realtor.ca/
- group: commercial
  title: REALTOR.ca DDF Policy and Rules, January 2024
  type: TermsOfService
  url: https://www.crea.ca/files/technology/english/DDFR-Policy-and-Rules-February-2024-ENG.pdf
- group: operate
  title: ''
  type: SupportForum
  url: https://support.crea.ca/DDF
- group: operate
  title: REALTOR Support contact listed in the DDF Web API OpenAPI document
  type: Support
  url: mailto:support@realtor.ca
- group: auth
  title: ''
  type: SecurityTxt
  url: https://www.crea.ca/.well-known/security.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.crea.ca/privacy/
- group: other
  title: Canadian housing market statistics, published as web reports rather than as an API
  type: Statistics
  url: https://www.crea.ca/housing-market-stats/
- group: other
  title: CREA Stats
  type: Statistics
  url: https://stats.crea.ca/
- group: company
  title: CREA Cafe
  type: Blog
  url: https://www.creacafe.ca/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/canadian-real-estate-association
- group: commercial
  href: https://artifacts.apis.io/crea/terms/crea-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/crea-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/crea/eligibility/crea-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/crea-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/crea/ai-preferences/crea-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/crea-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/crea/data-license/crea-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/crea-data-license.yml
created: '2026-07-26'
description: 'The Canadian Real Estate Association (CREA) is the national industry body for Canadian residential real estate, representing roughly 160,000 REALTORS through some 60 member boards and associations, owning the MLS and REALTOR trademarks in Canada, and operating REALTOR.ca - the country''s single national consumer listing portal. Where the United States fragments into roughly 500 independently governed MLSs, Canada consolidates: CREA runs the REALTOR.ca Data Distribution Facility (DDF), one national syndication seam that collects listing content from member boards'' MLS Systems and redistributes it to member websites, franchisor pools, and a network of Real Estate Advertising Websites. That makes CREA simultaneously the standards-setter (it writes the DDF Policy and Rules that boards must adopt and enforce), the operator of the pipe, and the gatekeeper of the data. Its API posture is unusually good for an industry body and still firmly gated. Three real machine-readable contracts
  are downloadable anonymously - an OpenAPI 3.0.4 document for the DDF Web API served from ddfapi.realtor.ca/swagger/v1/swagger.json and embedded in the public Redoc site at ddfapi-docs.realtor.ca, an OpenAPI 3.0.1 document for the REALTOR.ca Board API at boardapi-docs.realtor.ca, and a full OpenID Connect discovery document at identity.crea.ca. The DDF Web API is an OData v4 surface normalized to the RESO Data Dictionary and described by CREA as built on the RESO Web API specification, but CREA is RESO-aligned rather than RESO-certified - it does not appear in RESO''s public certification directory of 578 organizations, where the only Canadian entries are individual boards such as the Toronto Regional Real Estate Board and Greater Vancouver REALTORS, none of them Certified Current. Nothing is self-serve. There is no signup, no sandbox and no free tier; client_id and client_secret are, in CREA''s own words, provided by CREA. A REALTOR must opt in through the DDF Dashboard on CREA''s member
  portal, and a third-party developer must enter a data access agreement with CREA as a Technology Provider operating a National Pool Website or Member Website on behalf of that opted-in member. The OData $metadata document, the actual RESO contract, returns HTTP 401 to anonymous callers. No open, unlicensed Canadian listing dataset exists behind any of it.'
image: https://www.crea.ca/dist/favicons/apple-touch-icon.png
layout: provider
modified: '2026-10-06'
name: CREA (REALTOR.ca)
nav: Providers
network: true
overview: 'CREA (REALTOR.ca) publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Destination API, Lead API, Member API, and 3 more. Tagged areas include Real Estate, Canada, Property Listings, MLS, and IDX.


  The CREA (REALTOR.ca) catalog on APIs.io includes 1 Spectral governance ruleset.


  CREA (REALTOR.ca)''s developer surface includes engineering blog, authentication, changelog, getting-started guide, documentation, support, and 46 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: CREA (REALTOR.ca) API Rules
  rule_count: 54
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 1
  slug: crea-rules
scopes:
- name: CREA (REALTOR.ca) Scopes
  scope_count: 5
  slug: crea-scopes
  summary_line: 5 scopes · clientCredentials/authorizationCode
score:
  band: developing
  composite: 50.2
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
    base: 47.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.16
  coverage:
    artifact_dirs: 35
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 31.8
    contract_quality: 54.9
    developer_ergonomics: 49.4
    discoverability: 89.3
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 50.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 66.7
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/crea/crea-2026-08-07T163831.png
security:
- kind: authentication
  name: CREA (REALTOR.ca) Authentication
  slug: crea-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: CREA (REALTOR.ca) Domain Security
  slug: crea-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CREA (REALTOR.ca) Vulnerability Disclosure
  slug: crea-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 5
skills:
- name: Authenticate and query REALTOR.ca DDF listings
  slug: crea-authenticate-and-query-listings
  url: https://artifacts.apis.io/crea/skills/crea-authenticate-and-query-listings.md
- name: Comply with DDF display and analytics rules
  slug: crea-comply-with-ddf-display-rules
  url: https://artifacts.apis.io/crea/skills/crea-comply-with-ddf-display-rules.md
- name: Pull a member board roster from the REALTOR.ca Board API
  slug: crea-pull-board-roster
  url: https://artifacts.apis.io/crea/skills/crea-pull-board-roster.md
- name: Replicate a DDF feed into your own database
  slug: crea-replicate-ddf-feed
  url: https://artifacts.apis.io/crea/skills/crea-replicate-ddf-feed.md
- name: Send a consumer lead to a REALTOR
  slug: crea-send-lead-to-realtor
  url: https://artifacts.apis.io/crea/skills/crea-send-lead-to-realtor.md
slug: crea
tags:
- Real Estate
- Canada
- Property Listings
- MLS
- IDX
- RESO
- OData
- Industry Body
- PropTech
- Data Syndication
website: https://www.crea.ca/
---
