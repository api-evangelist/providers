---
access_model:
  confidence: medium
  label: Free · Open harvesting endpoint, no key required
  onboarding: open
  pricing: free
  public: true
  source:
  - probes
  - authentication
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: University of Western Australia Agentic Access
  operation_count: 1
  slug: uwa-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: UWA operates its own Shibboleth identity provider and publishes signed SAML 2.0 federation metadata at https://idp.uwa.edu.au/idp/shibboleth (200, 5,081 bytes). The document is an EntityDescriptor wit
  name: UWA Shibboleth Identity Provider (SAML 2.0 metadata)
  slug: identity-federation
- description: UWA runs a Microsoft Azure API Management estate on its own domains. The developer portal at api-portal.uwa.edu.au returns 200 but serves the stock unbranded Azure APIM shell — title "Home - Microsoft
  name: UWA API Gateway and Developer Portal (Azure API Management)
  slug: developer-portal
- description: UWA's research information system and public research portal, running on Elsevier Pure at research-repository.uwa.edu.au with a CRIS web service at api.research-repository.uwa.edu.au/ws/api/524. The d
  name: UWA Profiles and Research Repository (Elsevier Pure tenancy)
  slug: research-repository
- description: UWA Library discovery, served from onesearch.library.uwa.edu.au and redirecting to an Ex Libris Primo VE application scoped to vid=61UWA_INST. The tenancy is UWA's; the discovery platform, its APIs an
  name: UWA Library OneSearch (Ex Libris Primo VE tenancy)
  slug: library-catalog
- baseURL: https://api.research-repository.uwa.edu.au/ws/oai
  baseurl_source: declared
  description: OAI-PMH 2.0 verbs exposed by the UWA research repository.
  name: University of Western Australia Oai Pmh API
  slug: uwa-oai-pmh-api
artifact_total: 13
common:
- group: auth
  href: https://artifacts.apis.io/uwa/well-known/uwa-alumni-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/uwa-alumni-security.txt
- group: agent
  href: https://artifacts.apis.io/uwa/agentic-access/uwa-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/uwa-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/uwa/rules/uwa-rules.yml
  title: ''
  type: Spectral
  url: rules/uwa-rules.yml
- group: design
  href: https://artifacts.apis.io/uwa/vocabulary/uwa-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/uwa-vocabulary.yml
- group: auth
  title: ''
  type: Security
  url: https://www.uwa.edu.au/policy
- group: auth
  href: https://artifacts.apis.io/uwa/well-known/uwa-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/uwa-www-security.txt
- group: auth
  href: https://artifacts.apis.io/uwa/well-known/uwa-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/uwa-security.txt
- group: auth
  href: https://artifacts.apis.io/uwa/well-known/uwa-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/uwa-api-security.txt
- group: auth
  href: https://artifacts.apis.io/uwa/well-known/uwa-api-portal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/uwa-api-portal-security.txt
- group: agent
  href: https://artifacts.apis.io/uwa/well-known/uwa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uwa-well-known.yml
- group: other
  href: https://artifacts.apis.io/uwa/hosts/uwa-hosts.yml
  title: ''
  type: Hosts
  url: hosts/uwa-hosts.yml
- group: other
  href: https://artifacts.apis.io/uwa/vendors/uwa-vendors.yml
  title: ''
  type: Vendors
  url: vendors/uwa-vendors.yml
- group: auth
  href: https://artifacts.apis.io/uwa/security/uwa-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/uwa-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Website
  url: https://www.uwa.edu.au/
- group: company
  title: ''
  type: Blog
  url: https://www.uwa.edu.au/news
- group: operate
  title: ''
  type: Support
  url: https://www.uwa.edu.au/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.uwa.edu.au/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.uwa.edu.au/disclaimer-copyright
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/uwa
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/the-university-of-western-australia/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/uwanews
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-portal.uwa.edu.au/
- group: other
  title: ''
  type: IdentityFederation
  url: https://idp.uwa.edu.au/idp/shibboleth
- group: other
  title: ''
  type: ResearchRepository
  url: https://research-repository.uwa.edu.au/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://onesearch.library.uwa.edu.au/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://www.handbooks.uwa.edu.au/
- group: other
  title: ''
  type: AIPolicy
  url: https://guides.library.uwa.edu.au/artificial_intelligence
- group: other
  title: ''
  type: AIPolicy
  url: https://www.uwa.edu.au/students/-/media/project/uwa/uwa/students/academic-support/using-artificial-intelligence-tools-at-uwa---a-guide-for-students-(2026).pdf
- group: auth
  href: https://artifacts.apis.io/uwa/authentication/uwa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uwa-authentication.yml
- group: design
  href: https://artifacts.apis.io/uwa/conformance/uwa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uwa-conformance.yml
- group: auth
  href: https://artifacts.apis.io/uwa/security/uwa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uwa-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/uwa/plans/uwa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uwa-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/uwa/rate-limits/uwa-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/uwa-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/uwa/finops/uwa-finops.yml
  title: ''
  type: FinOps
  url: finops/uwa-finops.yml
- group: other
  href: https://artifacts.apis.io/uwa/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/uwa/terms/uwa-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/uwa-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/uwa/privacy/uwa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/uwa-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/uwa/data-license/uwa-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/uwa-data-license.yml
created: '2026-06-03'
description: 'The University of Western Australia (UWA) is a public research university in Perth, Western Australia, a member of the Group of Eight, and ranked in the top 100 of the QS World University Rankings. Its programmable footprint is small, and most of what appears to be a UWA API is not: the research repository at research-repository.uwa.edu.au runs on Elsevier Pure and its /ws/api/524 web service is Elsevier''s contract, and library discovery at onesearch.library.uwa.edu.au is Ex Libris Primo VE under tenant 61UWA_INST. Both are real UWA services and neither is UWA engineering. What UWA genuinely operates and exposes is narrower and more interesting: a fully open, unauthenticated OAI-PMH 2.0 harvesting endpoint at api.research-repository.uwa.edu.au/ws/oai serving 167 sets across five metadata formats with no key required, and a Shibboleth SAML 2.0 identity provider publishing signed federation metadata at idp.uwa.edu.au/idp/shibboleth. UWA also runs a Microsoft Azure API Management
  estate — a developer portal at api-portal.uwa.edu.au and a live gateway at api.uwa.edu.au — but the product catalog sits behind sign-in and the portal''s own signup path returns 404, so nothing there is publicly enumerable. No open data portal, no public course or timetable API, and no first-party OpenAPI of any kind was found.'
finops:
- has_sources: true
  method: generated
  name: University of Western Australia Finops
  primary_unit: ''
  service_category: Education
  slug: uwa-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/uwa.png
layout: provider
modified: '2026-08-30'
name: University of Western Australia
nav: Providers
network: true
overview: 'University of Western Australia publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Oai Pmh API, and 4 more. Tagged areas include Education, Higher Education, University, Australia, and Group of Eight.


  The University of Western Australia catalog on APIs.io includes 1 Spectral governance ruleset.


  University of Western Australia''s developer surface includes engineering blog, support, authentication, and 35 more developer resources.'
plans:
- name: University of Western Australia Plans Pricing
  plan_count: 2
  slug: uwa-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 1
  name: University of Western Australia Rate Limits
  slug: uwa-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: University of Western Australia API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: uwa-rules
score:
  band: developing
  composite: 47.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 18.4
      score: 38.9
      weight: 0.15
    base: 44.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.51
  coverage:
    artifact_dirs: 33
    catalog_earned: 50.5
    catalog_earned_first_party: 5.0
    catalog_gap: 64.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 31.9
    contract_governance: 47.0
    contract_quality: 59.3
    developer_ergonomics: 37.2
    discoverability: 76.8
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 47.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 38.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/uwa/uwa-2026-06-20T200736.png
security:
- kind: authentication
  name: University of Western Australia Authentication
  slug: uwa-authentication
  summary_line: none/apiKey/saml2 · 3 schemes
- kind: domain-security
  name: University of Western Australia Domain Security
  slug: uwa-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: University of Western Australia Vulnerability Disclosure
  slug: uwa-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: uwa
tags:
- Education
- Higher Education
- University
- Australia
- Group of Eight
- Perth
- Research
- Research Data
- Research Repository
- Identity Federation
- OAI-PMH
- Library
website: https://www.uwa.edu.au/
---
