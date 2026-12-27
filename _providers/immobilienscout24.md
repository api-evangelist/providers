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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST APIs for real-estate listing import/export, search and exposés, geo services, energy certificates and construction financing, documented on the ImmoScout24 API Developer Portal.
  name: ImmoScout24 API
  slug: immoscout24-api
- baseURL: https://rest.immobilienscout24.de
  baseurl_source: declared
  description: 'ImmobilienScout24 API as documented publicly: 42 operations. Contract generated from the documentation by API Evangelist (2026-10-28); not the provider''s own document.'
  name: ImmobilienScout24 API
  slug: immobilienscout24-api
artifact_total: 21
common:
- group: commercial
  href: https://artifacts.apis.io/immobilienscout24/plans/immobilienscout24-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/immobilienscout24-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/immobilienscout24/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/immobilienscout24/changelog/immobilienscout24-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/immobilienscout24-changelog.yml
- group: design
  href: https://artifacts.apis.io/immobilienscout24/conventions/immobilienscout24-conventions.yml
  title: ''
  type: Conventions
  url: conventions/immobilienscout24-conventions.yml
- group: design
  href: https://artifacts.apis.io/immobilienscout24/lifecycle/immobilienscout24-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/immobilienscout24-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/immobilienscout24/overlays/immobilienscout24-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/immobilienscout24-openapi-generated-overlay.yaml
- group: build
  href: https://artifacts.apis.io/immobilienscout24/packages/immobilienscout24-packages.yml
  title: ''
  type: SDKs
  url: packages/immobilienscout24-packages.yml
- group: build
  href: https://artifacts.apis.io/immobilienscout24/packages/immobilienscout24-packages.yml
  title: ''
  type: Packages
  url: packages/immobilienscout24-packages.yml
- group: operate
  href: https://artifacts.apis.io/immobilienscout24/rate-limits/immobilienscout24-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/immobilienscout24-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/immobilienscout24/rules/immobilienscout24-rules.yml
  title: ''
  type: Spectral
  url: rules/immobilienscout24-rules.yml
- group: design
  href: https://artifacts.apis.io/immobilienscout24/json-ld/immobilienscout24-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/immobilienscout24-context.jsonld
- group: design
  href: https://artifacts.apis.io/immobilienscout24/vocabulary/immobilienscout24-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/immobilienscout24-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/immobilienscout24/data-model/immobilienscout24-data-model.yml
  title: ''
  type: DataModel
  url: data-model/immobilienscout24-data-model.yml
- group: start
  href: https://artifacts.apis.io/immobilienscout24/sandbox/immobilienscout24-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/immobilienscout24-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/immobilienscout24/security/immobilienscout24-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/immobilienscout24-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/immobilienscout24/authentication/immobilienscout24-authentication.yml
  title: ''
  type: Authentication
  url: authentication/immobilienscout24-authentication.yml
- group: design
  href: https://artifacts.apis.io/immobilienscout24/errors/immobilienscout24-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/immobilienscout24-problem-types.yml
- group: design
  href: https://artifacts.apis.io/immobilienscout24/conformance/immobilienscout24-conformance.yml
  title: ''
  type: Conformance
  url: conformance/immobilienscout24-conformance.yml
- group: auth
  href: https://artifacts.apis.io/immobilienscout24/well-known/immobilienscout24-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/immobilienscout24-security.txt
- group: agent
  href: https://artifacts.apis.io/immobilienscout24/well-known/immobilienscout24-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/immobilienscout24-well-known.yml
- group: other
  href: https://artifacts.apis.io/immobilienscout24/hosts/immobilienscout24-hosts.yml
  title: ''
  type: Hosts
  url: hosts/immobilienscout24-hosts.yml
- group: other
  href: https://artifacts.apis.io/immobilienscout24/vendors/immobilienscout24-vendors.yml
  title: ''
  type: Vendors
  url: vendors/immobilienscout24-vendors.yml
- group: auth
  href: https://artifacts.apis.io/immobilienscout24/security/immobilienscout24-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/immobilienscout24-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/immobilienscout24/security/immobilienscout24-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/immobilienscout24-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.immobilienscout24.de/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.immobilienscout24.de/
- group: docs
  title: ''
  type: Documentation
  url: https://api.immobilienscout24.de/
- group: docs
  title: ''
  type: APIReference
  url: https://api.immobilienscout24.de/
- group: start
  title: ''
  type: GettingStarted
  url: https://api.immobilienscout24.de/api-docs/get-started/introduction/
- group: operate
  title: ''
  type: Support
  url: https://api.immobilienscout24.de/more/support-feedback/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api.immobilienscout24.de/terms-of-use/en/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/immobilienscout24
- group: build
  title: ''
  type: Postman
  url: https://api.immobilienscout24.de/api-docs/postman/postman-collections/
- group: operate
  title: ''
  type: FAQ
  url: https://api.immobilienscout24.de/more/faq/faq-developer/
- group: company
  title: ''
  type: Blog
  url: https://api.immobilienscout24.de/more/newsupdates/
- group: operate
  title: ''
  type: ChangeLog
  url: https://api.immobilienscout24.de/more/changelog/
- group: commercial
  title: ''
  type: Pricing
  url: https://api.immobilienscout24.de/terms-of-use/en/
- group: start
  title: ''
  type: SignUp
  url: https://selfservice.immobilienscout24.de/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.immobilienscout24.de/agb/datenschutz.html
- group: other
  title: ''
  type: Imprint
  url: https://www.immobilienscout24.de/impressum.html
- group: commercial
  href: https://artifacts.apis.io/immobilienscout24/terms/immobilienscout24-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/immobilienscout24-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/immobilienscout24/privacy/immobilienscout24-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/immobilienscout24-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/immobilienscout24/eligibility/immobilienscout24-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/immobilienscout24-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/immobilienscout24/ai-preferences/immobilienscout24-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/immobilienscout24-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/immobilienscout24/data-license/immobilienscout24-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/immobilienscout24-data-license.yml
coverage:
  checked: '2026-10-28'
  detail: The only machine-readable contract is a WADL with embedded XSD grammars for the Offer (import/export) API at rest.immobilienscout24.de/restapi/api/offer/v1.0/?_wadl (119 methods); no OpenAPI, AsyncAPI or GraphQL contract is published for the offer, search, geo, homeseller-lead, webhook or construction-financing APIs, which are documented only as HTML pages and Postman collections.
  evidence:
  - status: 200
    url: https://api.immobilienscout24.de/
  - note: WADL application/xml, 300981 bytes, 119 methods, linked as "XSD files" from /api-docs/import-export/introduction/
    status: 200
    url: https://rest.immobilienscout24.de/restapi/api/offer/v1.0/?_wadl&_schema.xml
  - note: homepage answers a bot challenge ("Ich bin kein Roboter"); same host serves impressum.html 200
    status: 401
    url: https://www.immobilienscout24.de/
  - note: names Immobilien Scout GmbH, Berlin
    status: 200
    url: https://www.immobilienscout24.de/impressum.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: ImmobilienScout24 (operated by Immobilien Scout GmbH, Berlin) is a German online real-estate marketplace for property listings to buy and rent. Its ImmoScout24 API developer portal at api.immobilienscout24.de documents REST APIs under rest.immobilienscout24.de/restapi/api for importing and exporting real-estate listings (real estates, attachments, contacts, publishing, OnTop placements, projects), search and exposés, geo services, energy certificates and construction financing. Access uses OAuth 1.0a (two- and three-legged) or personal access tokens with API keys created in a business account, offers a sandbox, and production use is charged per the Terms of Use price list.
finops:
- has_sources: true
  method: derived
  name: ImmobilienScout24 Finops
  primary_unit: subscription
  service_category: ''
  slug: immobilienscout24-finops
  template: false
image: https://api.immobilienscout24.de/pic/logo2x.png
json_schemas:
- name: GetOfferV10UserUsernameContactResponse
  property_count: 28
  slug: immobilienscout24-get-offer-v10-user-username-contact-response
- name: PostOfferV10UserUsernameContactRequest
  property_count: 27
  slug: immobilienscout24-post-offer-v10-user-username-contact-request
- name: PostOfferV10UserUsernameRealestateprojectProjectProposalRequ
  property_count: 11
  slug: immobilienscout24-post-offer-v10-user-username-realestateproject-project-proposal-requ
- name: PostOfferV10UserUsernameRealestateprojectRealestateprojectid3
  property_count: 7
  slug: immobilienscout24-post-offer-v10-user-username-realestateproject-realestateprojectid3
- name: PutOfferV10UserUsernameContactIdOrExtExternalidRequest
  property_count: 27
  slug: immobilienscout24-put-offer-v10-user-username-contact-id-or-ext-externalid-request
- name: PutOfferV10UserUsernameRealestateprojectRealestateprojectidR
  property_count: 40
  slug: immobilienscout24-put-offer-v10-user-username-realestateproject-realestateprojectid-r
jsonld:
- class_count: 49
  name: Immobilienscout24 Context
  property_count: 118
  slug: immobilienscout24-context
layout: provider
modified: '2026-10-28'
name: ImmobilienScout24
nav: Providers
network: true
overview: 'ImmobilienScout24 is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Marketplace, Germany, and Property Listings.


  The ImmobilienScout24 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ImmobilienScout24''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, support, and 38 more developer resources.'
plans:
- name: ImmobilienScout24 Plans Pricing
  plan_count: 8
  slug: immobilienscout24-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 1
  name: ImmobilienScout24 Rate Limits
  slug: immobilienscout24-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: ImmobilienScout24 API Rules
  rule_count: 11
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 2
  slug: immobilienscout24-rules
score:
  band: strong
  composite: 56.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 53.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.1
  coverage:
    artifact_dirs: 40
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 76.2
    discoverability: 76.8
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/immobilienscout24/immobilienscout24-2026-11-03T133715.png
security:
- kind: authentication
  name: ImmobilienScout24 Authentication
  slug: immobilienscout24-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ImmobilienScout24 Domain Security
  slug: immobilienscout24-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: ImmobilienScout24 Vulnerability Disclosure
  slug: immobilienscout24-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: manage-building-projects
  slug: immobilienscout24-manage-building-projects
  url: https://artifacts.apis.io/immobilienscout24/skills/immobilienscout24-manage-building-projects.md
- name: manage-contacts
  slug: immobilienscout24-manage-contacts
  url: https://artifacts.apis.io/immobilienscout24/skills/immobilienscout24-manage-contacts.md
- name: manage-listing-attachments
  slug: immobilienscout24-manage-listing-attachments
  url: https://artifacts.apis.io/immobilienscout24/skills/immobilienscout24-manage-listing-attachments.md
- name: manage-real-estate-listings
  slug: immobilienscout24-manage-real-estate-listings
  url: https://artifacts.apis.io/immobilienscout24/skills/immobilienscout24-manage-real-estate-listings.md
- name: publish-real-estate
  slug: immobilienscout24-publish-real-estate
  url: https://artifacts.apis.io/immobilienscout24/skills/immobilienscout24-publish-real-estate.md
slug: immobilienscout24
tags:
- Company
- Real Estate
- Marketplace
- Germany
- Property Listings
- OAuth
- Search
- Construction Financing
website: https://www.immobilienscout24.de/
---
