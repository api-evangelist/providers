---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 42.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: REALTOR.ca Agentic Access
  operation_count: 17
  slug: realtor-ca-agentic-access
  summary_line: 17 operations · 1 acting
api_count: 2
apis:
- description: A fire-and-forget listing-event logging service documented inside the DDF® Web API documentation. Sites and applications displaying DDF® listings call it to record View, Click and email_realtor events
  name: CREA Analytics Web Service
  slug: crea-analytics-web-service
- description: CREA's OAuth 2.0 / OpenID Connect authorization server at identity.crea.ca, which issues the access tokens every DDF® Web API call requires. Its discovery document is served anonymously and advertises
  name: CREA Identity Server
  slug: crea-identity-server
- baseURL: https://ddfapi.realtor.ca/odata/v1
  baseurl_source: declared
  description: Get details about each destination linked to the Technology Provider
  name: REALTOR.ca Destination API
  slug: realtor-ca-destination-api
- baseURL: https://ddfapi.realtor.ca/odata/v1
  baseurl_source: declared
  description: Create Lead
  name: REALTOR.ca Lead API
  slug: realtor-ca-lead-api
- baseURL: https://ddfapi.realtor.ca/odata/v1
  baseurl_source: declared
  description: Get Members
  name: REALTOR.ca Member API
  slug: realtor-ca-member-api
- baseURL: https://ddfapi.realtor.ca/odata/v1
  baseurl_source: declared
  description: Get Offices
  name: REALTOR.ca Office API
  slug: realtor-ca-office-api
- baseURL: https://ddfapi.realtor.ca/odata/v1
  baseurl_source: declared
  description: The OpenHouse API from REALTOR.ca — 2 operation(s) for openhouse.
  name: REALTOR.ca Open House API
  slug: realtor-ca-openhouse-api
- baseURL: https://ddfapi.realtor.ca/odata/v1
  baseurl_source: declared
  description: Get Properties
  name: REALTOR.ca Property API
  slug: realtor-ca-property-api
artifact_total: 19
collections:
- collection_type: open
  name: REALTOR.ca DDF® Web API Documentation
  slug: open-realtor-ca-ddf-web-api-docs
- collection_type: open
  name: REALTOR.ca DDF® Web API Documentation
  slug: open-realtor-ca-ddf-web-api
common:
- group: other
  href: https://artifacts.apis.io/realtor-ca/capabilities/realtor-ca-capability-edges.yml
  title: REALTOR.ca Business Capability Map
  type: CapabilityMap
  url: capabilities/realtor-ca-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/realtor-ca/overlays/realtor-ca-ddf-web-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/realtor-ca-ddf-web-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/realtor-ca/overlays/realtor-ca-ddf-web-api-docs-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/realtor-ca-ddf-web-api-docs-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/realtor-ca/skills/realtor-ca-submit-realtor-lead.md
  title: ''
  type: AgentSkill
  url: skills/realtor-ca-submit-realtor-lead.md
- group: agent
  href: https://artifacts.apis.io/realtor-ca/agentic-access/realtor-ca-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/realtor-ca-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/realtor-ca/security/realtor-ca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/realtor-ca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.realtor.ca/
- group: company
  title: ''
  type: Website
  url: https://www.crea.ca/
- group: docs
  title: ''
  type: Documentation
  url: https://ddfapi-docs.realtor.ca/
- group: docs
  title: ''
  type: Documentation
  url: https://www.crea.ca/ddf/
- group: docs
  title: ''
  type: APIReference
  url: https://ddfapi-docs.realtor.ca/
- group: start
  title: ''
  type: GettingStarted
  url: https://ddfapi-docs.realtor.ca/#section/Quickstart-Overview
- group: start
  title: ''
  type: GettingStarted
  url: https://www.crea.ca/ddf/get-started/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.crea.ca/ddf/member-policy-and-rules/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.crea.ca/privacy/
- group: commercial
  title: ''
  type: Legal
  url: https://www.crea.ca/legal/
- group: operate
  title: ''
  type: Support
  url: https://support.crea.ca/
- group: operate
  title: ''
  type: Forum
  url: https://crea.vanillacommunity.com/
- group: company
  title: ''
  type: Blog
  url: https://www.crea.ca/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.crea.ca/feed/
- group: operate
  title: ''
  type: ChangeLog
  url: https://ddfapi-docs.realtor.ca/releasenotes
- group: operate
  href: https://artifacts.apis.io/realtor-ca/changelog/realtor-ca-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/realtor-ca-changelog.yml
- group: auth
  href: https://artifacts.apis.io/realtor-ca/authentication/realtor-ca-authentication.yml
  title: ''
  type: Authentication
  url: authentication/realtor-ca-authentication.yml
- group: auth
  href: https://artifacts.apis.io/realtor-ca/authentication/realtor-ca-crea-identity-openid-configuration.json
  title: ''
  type: Authentication
  url: authentication/realtor-ca-crea-identity-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/realtor-ca/authentication/realtor-ca-auth0-openid-configuration.json
  title: ''
  type: Authentication
  url: authentication/realtor-ca-auth0-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/realtor-ca/scopes/realtor-ca-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/realtor-ca-scopes.yml
- group: design
  href: https://artifacts.apis.io/realtor-ca/conventions/realtor-ca-conventions.yml
  title: ''
  type: Conventions
  url: conventions/realtor-ca-conventions.yml
- group: design
  href: https://artifacts.apis.io/realtor-ca/errors/realtor-ca-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/realtor-ca-problem-types.yml
- group: design
  href: https://artifacts.apis.io/realtor-ca/lifecycle/realtor-ca-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/realtor-ca-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/realtor-ca/conformance/realtor-ca-conformance.yml
  title: ''
  type: Conformance
  url: conformance/realtor-ca-conformance.yml
- group: design
  href: https://artifacts.apis.io/realtor-ca/data-model/realtor-ca-data-model.yml
  title: ''
  type: DataModel
  url: data-model/realtor-ca-data-model.yml
- group: build
  href: https://artifacts.apis.io/realtor-ca/packages/realtor-ca-packages.yml
  title: ''
  type: Packages
  url: packages/realtor-ca-packages.yml
- group: agent
  href: https://artifacts.apis.io/realtor-ca/well-known/realtor-ca-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/realtor-ca-well-known.yml
- group: auth
  href: https://artifacts.apis.io/realtor-ca/well-known/realtor-ca-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/realtor-ca-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.crea.ca/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/realtor-ca/security/realtor-ca-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/realtor-ca-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/realtor-ca/mcp/realtor-ca-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/realtor-ca-mcp.yml
- group: agent
  href: https://artifacts.apis.io/realtor-ca/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/realtor-ca/llms/realtor-ca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/realtor-ca-llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/realtor-ca/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/canadian-real-estate-association/
- group: commercial
  href: https://artifacts.apis.io/realtor-ca/terms/realtor-ca-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/realtor-ca-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/realtor-ca/eligibility/realtor-ca-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/realtor-ca-eligibility.yml
created: '2026-07-26'
description: 'REALTOR.ca is the national residential property listing portal of the Canadian Real Estate Association (CREA), the cooperative trade association representing roughly 160,000 REALTORS® across some 60 member boards and associations in Canada. Unlike the United States, where roughly 500 independent MLSs each run their own data pipe, Canadian listing distribution is consolidated through CREA''s REALTOR.ca Data Distribution Facility (DDF®), a single national syndication service that normalizes MLS® System data from member boards and republishes it to member websites, franchisor sites, real estate advertising websites and technology providers. CREA sits squarely in the middle of the Canadian value chain — it owns the consumer portal, the national listing pool, and the syndication rails that every downstream site depends on. Its API posture is real but closed: the DDF® Web API is a genuine OData surface at https://ddfapi.realtor.ca/odata/v1 with public, browsable documentation and
  a downloadable OpenAPI 3.0.4 description, yet every endpoint (including the OData $metadata document) returns 401 without a Bearer token, and tokens are only issued via client_credentials against identity.crea.ca using data-feed credentials that a REALTOR® or broker owner must first create and link in the member portal. CREA is a RESO member and states its data is normalized to the RESO Data Dictionary, but no CREA entry could be confirmed in the RESO certification directory, so this profile records the DDF® Web API as RESO-aligned rather than RESO-certified. There is no self-serve developer signup, no sandbox, no open data product, and no public consumer search API for realtor.ca itself.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/realtor-ca.png
layout: provider
modified: '2026-07-26'
name: REALTOR.ca
nav: Providers
network: true
overview: 'REALTOR.ca publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Destination API, Lead API, Member API, and 5 more. Tagged areas include Real Estate, Canada, Property Listings, MLS, and RESO.


  The REALTOR.ca catalog on APIs.io includes 1 Spectral governance ruleset.


  REALTOR.ca''s developer surface includes documentation, API reference, getting-started guide, legal docs, support, engineering blog, changelog, and 36 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: REALTOR.ca API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: realtor-ca-rules
scopes:
- name: REALTOR.ca Scopes
  scope_count: 5
  slug: realtor-ca-scopes
  summary_line: 5 scopes · clientCredentials
score:
  band: developing
  composite: 42.5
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
    base: 39.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.54
  coverage:
    artifact_dirs: 31
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 53.0
    developer_ergonomics: 48.3
    discoverability: 66.1
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 42.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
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
screenshot: https://apis.io/screenshots/realtor-ca/realtor-ca-2026-09-02T153017.png
security:
- kind: authentication
  name: REALTOR.ca Authentication
  slug: realtor-ca-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: REALTOR.ca Domain Security
  slug: realtor-ca-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: REALTOR.ca Vulnerability Disclosure
  slug: realtor-ca-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 3
skills:
- name: Authenticate and query REALTOR.ca DDF listings
  slug: realtor-ca-authenticate-and-query-listings
  url: https://artifacts.apis.io/realtor-ca/skills/realtor-ca-authenticate-and-query-listings.md
- name: Replicate REALTOR.ca DDF listing data into your own database
  slug: realtor-ca-replicate-listing-data
  url: https://artifacts.apis.io/realtor-ca/skills/realtor-ca-replicate-listing-data.md
- name: Submit an Email REALTOR lead through the DDF Lead API
  slug: realtor-ca-submit-realtor-lead
  url: https://artifacts.apis.io/realtor-ca/skills/realtor-ca-submit-realtor-lead.md
slug: realtor-ca
tags:
- Real Estate
- Canada
- Property Listings
- MLS
- RESO
- IDX
- Listing Syndication
- PropTech
- OData
- Rentals
website: https://www.realtor.ca/
---
