---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: false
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 0
  name: Rocket Lawyer Agentic Access
  operation_count: 51
  slug: rocket-lawyer-agentic-access
  summary_line: 51 operations · 34 acting
api_count: 4
apis:
- baseURL: https://api.rocketlawyer.com/partners/v1/auth
  baseurl_source: declared
  description: The Binders API from Rocket Lawyer — 19 operation(s) for binders.
  name: Rocket Lawyer Binders API
  slug: rocket-lawyer-binders-api
- baseURL: https://api.rocketlawyer.com/partners/v1/auth
  baseurl_source: declared
  description: The Documents API from Rocket Lawyer — 1 operation(s) for documents.
  name: Rocket Lawyer Documents API
  slug: rocket-lawyer-documents-api
- baseURL: https://api.rocketlawyer.com/partners/v1/auth
  baseurl_source: declared
  description: The Event Consumption API from Rocket Lawyer — 2 operation(s) for event consumption.
  name: Rocket Lawyer Event Consumption API
  slug: rocket-lawyer-event-consumption-api
- baseURL: https://api.rocketlawyer.com/partners/v1/auth
  baseurl_source: declared
  description: The Interviews API from Rocket Lawyer — 5 operation(s) for interviews.
  name: Rocket Lawyer Interviews API
  slug: rocket-lawyer-interviews-api
- baseURL: https://api.rocketlawyer.com/partners/v1/auth
  baseurl_source: declared
  description: The Servicetoken API from Rocket Lawyer — 1 operation(s) for servicetoken.
  name: Rocket Lawyer Servicetoken API
  slug: rocket-lawyer-servicetoken-api
- baseURL: https://api.rocketlawyer.com/partners/v1/auth
  baseurl_source: declared
  description: The Subscription Management API from Rocket Lawyer — 3 operation(s) for subscription management.
  name: Rocket Lawyer Subscription Management API
  slug: rocket-lawyer-subscription-management-api
- baseURL: https://api.rocketlawyer.com/partners/v1/auth
  baseurl_source: declared
  description: The Templates API from Rocket Lawyer — 5 operation(s) for templates.
  name: Rocket Lawyer Templates API
  slug: rocket-lawyer-templates-api
- baseURL: https://api.rocketlawyer.com/partners/v1/auth
  baseurl_source: declared
  description: The Access Token API from Rocket Lawyer — 1 operation(s) for access token.
  name: Rocket Lawyer Access Token API
  slug: rocket-lawyer-access-token-api
artifact_total: 25
collections:
- collection_type: open
  name: Authentication Accesstoken API
  slug: open-rocket-lawyer-accesstoken-api
- collection_type: open
  name: Authentication API
  slug: open-rocket-lawyer-authentication-api
- collection_type: open
  name: Authentication Accesstoken Binders API
  slug: open-rocket-lawyer-binders-api
- collection_type: open
  name: Authentication Accesstoken Documents API
  slug: open-rocket-lawyer-documents-api
- collection_type: open
  name: Authentication Accesstoken Event Consumption API
  slug: open-rocket-lawyer-event-consumption-api
- collection_type: open
  name: Events API
  slug: open-rocket-lawyer-events-api
- collection_type: open
  name: Authentication Accesstoken Interviews API
  slug: open-rocket-lawyer-interviews-api
- collection_type: open
  name: RocketDocument v2 API
  slug: open-rocket-lawyer-rocketdocument-api
- collection_type: open
  name: RocketSign & Binders API
  slug: open-rocket-lawyer-rocketsign-binders-api
- collection_type: open
  name: Authentication Accesstoken Servicetoken API
  slug: open-rocket-lawyer-servicetoken-api
- collection_type: open
  name: Authentication Accesstoken Subscription Management API
  slug: open-rocket-lawyer-subscription-management-api
- collection_type: open
  name: Authentication Accesstoken Templates API
  slug: open-rocket-lawyer-templates-api
common:
- group: other
  href: https://artifacts.apis.io/rocket-lawyer/capabilities/rocket-lawyer-capability-edges.yml
  title: Rocket Lawyer Business Capability Map
  type: CapabilityMap
  url: capabilities/rocket-lawyer-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rocket-lawyer/agentic-access/rocket-lawyer-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rocket-lawyer-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rocket-lawyer/security/rocket-lawyer-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rocket-lawyer-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rocket-lawyer/security/rocket-lawyer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rocket-lawyer-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rocket-lawyer/authentication/rocket-lawyer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rocket-lawyer-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.rocketlawyer.com
- group: start
  title: ''
  type: Portal
  url: https://developer.rocketlawyer.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.rocketlawyer.com/welcome-guide
- group: docs
  title: ''
  type: Documentation
  url: https://developer.rocketlawyer.com/welcome-guide
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rocketlawyer.net/
- group: docs
  title: RocketDocument v2 Embedded UX
  type: Documentation
  url: https://developer.rocketlawyer.com/rocketdocument-v2-embedded-ux
- group: docs
  title: RocketDocument v2 Build Your Own UX
  type: Documentation
  url: https://developer.rocketlawyer.com/rocketdocument-v2-build-your-own-ux
- group: docs
  title: RocketSign Embedded UX
  type: Documentation
  url: https://developer.rocketlawyer.com/rocketsign-embedded-ux
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://developer.rocketlawyer.com/rocketdocument-v2-release-notes
- group: other
  title: ''
  type: Glossary
  url: https://developer.rocketlawyer.com/glossary
- group: start
  title: ''
  type: Signup
  url: https://developer.rocketlawyer.com/accounts/create
- group: start
  title: ''
  type: Login
  url: https://developer.rocketlawyer.com/accounts/login
- group: operate
  title: ''
  type: Contact
  url: https://www.rocketlawyer.com/developers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.rocketlawyer.com/terms
- group: commercial
  title: ''
  type: DeveloperTermsOfService
  url: https://www.rocketlawyer.com/developer-terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.rocketlawyer.com/help
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/rocket-lawyer/workspaces
- group: build
  title: RocketDocument v2 API Postman Documentation
  type: Postman
  url: https://documenter.getpostman.com/view/36551580/2sAXjGbtoR
- group: commercial
  title: ''
  type: LegalDocuments
  url: https://www.rocketlawyer.com/legal-documents
- group: other
  title: ''
  type: BusinessFormation
  url: https://www.rocketlawyer.com/business/business-operations/start-a-business
- group: other
  title: ''
  type: RocketSign
  url: https://www.rocketlawyer.com/rocketsign-digital-signatures
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rocketlawyer.com/pricing
- group: company
  title: ''
  type: About
  url: https://www.rocketlawyer.com/about-us
- group: company
  title: ''
  type: Press
  url: https://www.rocketlawyer.com/news
- group: company
  title: ''
  type: Careers
  url: https://www.rocketlawyer.com/about-us/careers
- group: company
  title: ''
  type: Blog
  url: https://www.rocketlawyer.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rocketlawyer.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rocketlawyer
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rocket-lawyer
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/rocketlawyer
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/RocketLawyer
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/rocketlawyer
- group: commercial
  href: https://artifacts.apis.io/rocket-lawyer/terms/rocket-lawyer-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rocket-lawyer-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rocket-lawyer/privacy/rocket-lawyer-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rocket-lawyer-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rocket-lawyer/eligibility/rocket-lawyer-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rocket-lawyer-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/rocket-lawyer/data-license/rocket-lawyer-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rocket-lawyer-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/rocketlawyer/agent-plugins
created: '2026-05-25'
description: 'Rocket Lawyer is a San Francisco, California online legal technology company that has helped over 20 million businesses and individuals get online legal help. Founded in 2008, Rocket Lawyer offers self-service lawyer-vetted legal documents (contracts, NDAs, leases, wills, living trusts, power of attorney, business formation paperwork) plus DIY business services (LLC and corporation formation, registered agent service, DBA filings, annual reports, trademark registration), RocketTax tax preparation, and an "Ask a Legal Pro" attorney network for live consultations and document review. The platform is anchored by a membership model — Standard, Plus, and Pro tiers — that bundles unlimited documents, e-signatures, Rocket Copilot AI contract review, and varying numbers of Legal Pro questions and live consultations. Rocket Lawyer also operates a partner developer program with public REST APIs — exposed through an Apigee-backed developer portal at developer.rocketlawyer.com — that lets
  third parties embed lawyer-vetted document creation, electronic signature, and event-driven workflows into their own products. Four APIs are published with OpenAPI 3.0 specifications and live sandbox + production environments: the Authentication API (OAuth 2.0 access / service / scoped tokens), the RocketDocument v2 API (interview-driven document creation), the RocketSign and Binders API (electronic signature and document bundle management), and the Events API (subscription + pull-based event notifications). Both Embedded UX components and a "build your own UX" path are supported, and partner onboarding is managed through api@rocketlawyer.com and a self-service developer portal.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rocket-lawyer.png
layout: provider
modified: '2026-05-25'
name: Rocket Lawyer
nav: Providers
network: true
overview: 'Rocket Lawyer publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Binders API, Documents API, Event Consumption API, and 5 more. Tagged areas include Legal, Legal Tech, Legal Documents, E-Signature, and Document Creation.


  The Rocket Lawyer catalog on APIs.io includes 1 Spectral governance ruleset.


  Rocket Lawyer''s developer surface includes authentication, developer portal, getting-started guide, documentation, release notes, signup flow, support, and 35 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Rocket Lawyer API Rules
  rule_count: 49
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 11
  slug: rocket-lawyer-rules
score:
  band: developing
  composite: 45.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.29
      facet: regulatory
      mean: 15.1
      score: 23.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.84
  coverage:
    artifact_dirs: 17
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 13.6
    contract_quality: 58.5
    developer_ergonomics: 45.8
    discoverability: 80.4
    operational_transparency: 28.6
  previous_composite: 45.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rocket-lawyer/rocket-lawyer-2026-06-20T193152.png
security:
- kind: authentication
  name: Rocket Lawyer Authentication
  slug: rocket-lawyer-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Rocket Lawyer Domain Security
  slug: rocket-lawyer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Rocket Lawyer Vulnerability Disclosure
  slug: rocket-lawyer-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: rocket-lawyer
tags:
- Legal
- Legal Tech
- Legal Documents
- E-Signature
- Document Creation
- Document Management
- Business Formation
- LLC Formation
- Registered Agent
- Trademarks
- Wills
- Estate Planning
- Attorney Network
- Small Business
- Membership
- Embedded UX
- Partner API
- Apigee
- OpenAPI
website: https://www.rocketlawyer.com
---
