---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - tag:Partner Gated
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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.2
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'CCC''s only publicly named API product. Secure Share is described by CCC as "a network using cloud-based APIs to permit more than 22,000 collision repairers to connect to apps using the CIECA BMS data '
  name: CCC Secure Share API
  slug: ccc-secure-share-api
- description: CCC's production API gateway. GET https://api.cccis.com/v1 returns HTTP 401 with an RFC 6750 Bearer challenge and an Apigee fault body ({"fault":{"faultstring":"Invalid access token","detail":{"errorc
  name: CCC Platform API Gateway
  slug: ccc-platform-api
- description: The Okta-hosted identity service behind CCC Connect and the CCC customer and partner portals, running on the custom domain auth.cccis.com (cccis.customdomains.okta.com). This is the only CCC surface t
  name: CCC Identity (OpenID Connect)
  slug: ccc-identity-oidc
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/ccc-intelligent-solutions/lifecycle/ccc-intelligent-solutions-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/ccc-intelligent-solutions-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/ccc-intelligent-solutions/hosts/ccc-intelligent-solutions-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ccc-intelligent-solutions-hosts.yml
- group: build
  href: https://artifacts.apis.io/ccc-intelligent-solutions/integrations/ccc-intelligent-solutions-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ccc-intelligent-solutions-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ccc-intelligent-solutions/vendors/ccc-intelligent-solutions-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ccc-intelligent-solutions-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.cccis.com/news-and-insights/news
- group: company
  title: ''
  type: Website
  url: https://www.cccis.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cccis.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.cccis.com/product-documentation
- group: company
  title: ''
  type: Blog
  url: https://www.cccis.com/news-and-insights
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cccis
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ccc-intelligent-solutions
- group: company
  title: ''
  type: Partners
  url: https://www.cccis.com/about/partners
- group: operate
  title: ''
  type: Support
  url: https://www.cccis.com/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.cccis.com/contact
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.cccis.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cccis.com/policy/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cccis.com/policy/terms-and-conditions
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://www.cccis.com/policy/terms-of-use
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cccis.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.cccis.com/
- group: auth
  title: ''
  type: Compliance
  url: https://www.cccis.com/policy/information-security-program
- group: auth
  title: ''
  type: Security
  url: https://www.cccis.com/policy/information-security-program
- group: start
  title: ''
  type: SignUp
  url: https://www.cccsecureshare.com/Register
- group: start
  title: ''
  type: Login
  url: https://connect.cccis.com/
- group: agent
  href: https://artifacts.apis.io/ccc-intelligent-solutions/llms/ccc-intelligent-solutions-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ccc-intelligent-solutions-llms.txt
- group: agent
  href: https://artifacts.apis.io/ccc-intelligent-solutions/well-known/ccc-intelligent-solutions-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ccc-intelligent-solutions-well-known.yml
- group: auth
  href: https://artifacts.apis.io/ccc-intelligent-solutions/authentication/ccc-intelligent-solutions-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ccc-intelligent-solutions-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ccc-intelligent-solutions/scopes/ccc-intelligent-solutions-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ccc-intelligent-solutions-scopes.yml
- group: design
  href: https://artifacts.apis.io/ccc-intelligent-solutions/conformance/ccc-intelligent-solutions-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ccc-intelligent-solutions-conformance.yml
- group: design
  href: https://artifacts.apis.io/ccc-intelligent-solutions/errors/ccc-intelligent-solutions-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ccc-intelligent-solutions-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ccc-intelligent-solutions/lifecycle/ccc-intelligent-solutions-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ccc-intelligent-solutions-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ccc-intelligent-solutions/conventions/ccc-intelligent-solutions-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ccc-intelligent-solutions-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ccc-intelligent-solutions/security/ccc-intelligent-solutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ccc-intelligent-solutions-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ccc-intelligent-solutions/security/ccc-intelligent-solutions-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ccc-intelligent-solutions-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ccc-intelligent-solutions/security/ccc-intelligent-solutions-security-policy.yml
  title: ''
  type: Security
  url: security/ccc-intelligent-solutions-security-policy.yml
- group: commercial
  href: https://artifacts.apis.io/ccc-intelligent-solutions/terms/ccc-intelligent-solutions-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ccc-intelligent-solutions-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ccc-intelligent-solutions/privacy/ccc-intelligent-solutions-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ccc-intelligent-solutions-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ccc-intelligent-solutions/eligibility/ccc-intelligent-solutions-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ccc-intelligent-solutions-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ccc-intelligent-solutions/ai-preferences/ccc-intelligent-solutions-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ccc-intelligent-solutions-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ccc-intelligent-solutions/data-license/ccc-intelligent-solutions-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ccc-intelligent-solutions-data-license.yml
coverage:
  checked: '2026-12-08'
  detail: Documentation pages are served as JavaScript-rendered shells, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://docs.cccis.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-25'
description: CCC Intelligent Solutions (CCCIS, NASDAQ CCCS) is a Chicago-headquartered cloud software company that sits between US property and casualty insurance carriers and the auto claims economy. Its IX Cloud platform and CCC ONE estimating products run auto physical damage estimating, total-loss valuation, reinspection, subrogation, first- and third-party casualty medical bill review, parts procurement, and claim payments across tens of thousands of insurers, collision repair facilities, automakers, parts suppliers and lenders. CCC is a claims-technology intermediary rather than a risk carrier, and it is one of the software layers that accumulated value in a US market with no federal insurance regulator and no open-insurance mandate. Its API posture is honest to that seam and is entirely partner-gated - there is no public, self-serve developer portal, no downloadable OpenAPI, and no public API reference. The production gateway at api.cccis.com is live but answers unauthenticated calls
  with an OAuth 2.0 bearer token fault, portal access runs through an Okta-hosted OAuth 2.0 authorization-code flow at auth.cccis.com, and the one named public API product - CCC Secure Share - publishes only a marketing developer page whose documentation, samples and dashboard require registration, CCC approval and active CIECA membership. CCC's data-standards posture is CIECA (BMS/EMS) rather than ACORD. The only machine-readable surfaces CCC serves anonymously are the Okta OpenID Connect discovery documents at auth.cccis.com and an llms.txt at www.cccis.com that maps the marketing and policy site but names no API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: CCC Intelligent Solutions
nav: Providers
network: true
overview: 'CCC Intelligent Solutions is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, United States, Property and Casualty, Claims, and Auto Physical Damage.


  CCC Intelligent Solutions'' developer surface includes documentation, engineering blog, support, signup flow, authentication, and 35 more developer resources.'
random_paper: 18
scopes:
- name: CCC Intelligent Solutions Scopes
  scope_count: 9
  slug: ccc-intelligent-solutions-scopes
  summary_line: 9 scopes · authorizationCode/implicit/deviceCode/clientCredentials
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.81
      facet: regulatory
      mean: 16.6
      score: 42.0
      weight: 0.15
    base: 30.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.39
  coverage:
    artifact_dirs: 24
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 80.4
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 34.4
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 42.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ccc-intelligent-solutions/ccc-intelligent-solutions-2026-07-25T204826.png
security:
- kind: authentication
  name: CCC Intelligent Solutions Authentication
  slug: ccc-intelligent-solutions-authentication
  summary_line: oauth2/openIdConnect · 4 schemes
- kind: domain-security
  name: CCC Intelligent Solutions Domain Security
  slug: ccc-intelligent-solutions-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: CCC Intelligent Solutions Trust Center
  slug: ccc-intelligent-solutions-trust-center
  summary_line: SOC 2
slug: ccc-intelligent-solutions
tags:
- Insurance
- United States
- Property and Casualty
- Claims
- Auto Physical Damage
- Collision Repair
- Insurtech
- Claims Technology
- CIECA
- OAuth
- Authentication
website: https://www.cccis.com/
---
