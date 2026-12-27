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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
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
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 28.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: RICS (Royal Institution of Chartered Surveyors) Agentic Access
  operation_count: 16
  slug: rics-agentic-access
  summary_line: 16 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.rics.org
  baseurl_source: declared
  description: The AzureStorage API from RICS (Royal Institution of Chartered Surveyors) — 6 operation(s) for azurestorage.
  name: RICS (Royal Institution of Chartered Surveyors) Azure Storage API
  slug: rics-azurestorage-api
- baseURL: https://api.rics.org
  baseurl_source: declared
  description: The OlaMerchantPost API from RICS (Royal Institution of Chartered Surveyors) — 1 operation(s) for olamerchantpost.
  name: RICS (Royal Institution of Chartered Surveyors) Ola Merchant Post API
  slug: rics-olamerchantpost-api
- baseURL: https://api.rics.org
  baseurl_source: declared
  description: The Payment API from RICS (Royal Institution of Chartered Surveyors) — 3 operation(s) for payment.
  name: RICS (Royal Institution of Chartered Surveyors) Payment API
  slug: rics-payment-api
- baseURL: https://api.rics.org
  baseurl_source: declared
  description: The Profile API from RICS (Royal Institution of Chartered Surveyors) — 1 operation(s) for profile.
  name: RICS (Royal Institution of Chartered Surveyors) Profile API
  slug: rics-profile-api
- baseURL: https://api.rics.org
  baseurl_source: declared
  description: The Regulation API from RICS (Royal Institution of Chartered Surveyors) — 3 operation(s) for regulation.
  name: RICS (Royal Institution of Chartered Surveyors) Regulation API
  slug: rics-regulation-api
- baseURL: https://api.rics.org
  baseurl_source: declared
  description: The SurveyWriter API from RICS (Royal Institution of Chartered Surveyors) — 1 operation(s) for surveywriter.
  name: RICS (Royal Institution of Chartered Surveyors) Survey Writer API
  slug: rics-surveywriter-api
- baseURL: https://api.rics.org
  baseurl_source: declared
  description: The Token API from RICS (Royal Institution of Chartered Surveyors) — 1 operation(s) for token.
  name: RICS (Royal Institution of Chartered Surveyors) Token API
  slug: rics-token-api
artifact_total: 22
collections:
- collection_type: open
  name: API Collection
  slug: open-rics-azure-ad-b2c-openid-configuration
- collection_type: open
  name: API Collection
  slug: open-rics-data-standard-3.3
- collection_type: open
  name: API Collection
  slug: open-rics-data-standard-3.3
- collection_type: open
  name: API Collection
  slug: open-rics-data-standard-3.3
- collection_type: open
  name: API Collection
  slug: open-rics-data-standard-3.3
- collection_type: open
  name: API Collection
  slug: open-rics-data-standard-3.3
- collection_type: open
  name: DigitalCommunity API
  slug: open-rics-digitalcommunity-api
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/RICS-Data-Standard/RDS/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/RICS-Data-Standard/RDS/releases
- group: other
  href: https://artifacts.apis.io/rics/overlays/rics-digitalcommunity-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rics-digitalcommunity-api-overlay.yaml
- group: commercial
  title: MIT
  type: License
  url: https://github.com/RICS-Data-Standard/RDS/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/rics/agentic-access/rics-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rics-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rics/security/rics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rics-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rics/authentication/rics-authentication.yml
  title: Derived auth profile - one Bearer scheme (apiKey in the Authorization header), credentials issued by RICS
  type: Authentication
  url: authentication/rics-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rics/scopes/rics-scopes.yml
  title: The single OIDC scope RICS advertises (openid, member sign-in) and why the API itself has no scope model
  type: OAuthScopes
  url: scopes/rics-scopes.yml
- group: agent
  href: https://artifacts.apis.io/rics/well-known/rics-well-known.yml
  title: Every /.well-known/ probe across the RICS estate with status - one hit, the Azure AD B2C OIDC discovery document
  type: WellKnown
  url: well-known/rics-well-known.yml
- group: design
  href: https://artifacts.apis.io/rics/conventions/rics-conventions.yml
  title: Cross-cutting semantics of the DigitalCommunity API - bearer auth, no idempotency, no pagination, no rate-limit signalling
  type: Conventions
  url: conventions/rics-conventions.yml
- group: design
  href: https://artifacts.apis.io/rics/errors/rics-problem-types.yml
  title: The ProblemDetails envelope and every declared 4xx/5xx, plus the undeclared 500 observed on /token
  type: ErrorCatalog
  url: errors/rics-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rics/data-model/rics-data-model.yml
  title: Derived entity-relationship graph of the 52 DigitalCommunity schemas, hubbed on RegulationScheme
  type: DataModel
  url: data-model/rics-data-model.yml
- group: design
  href: https://artifacts.apis.io/rics/lifecycle/rics-lifecycle.yml
  title: Versioning and maintenance posture - unversioned v1 API with no deprecation policy, SLA or status page
  type: Lifecycle
  url: lifecycle/rics-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/rics/changelog/rics-changelog.yml
  title: RICS Data Standard release history from GitHub Releases (v3.3.3 March 2022, v3.2.1 April 2021)
  type: ChangeLog
  url: changelog/rics-changelog.yml
- group: design
  href: https://artifacts.apis.io/rics/conformance/rics-conformance.yml
  title: Standards conformance - OpenAPI 3.0.1, JSON Schema draft-04, OIDC, IVS/IPMS/ICMS/ILMS/IBOS; no RESO, no OData, no OAuth on the API
  type: Conformance
  url: conformance/rics-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rics/mcp/rics-mcp.yml
  title: Candidate MCP tool list derived from the OpenAPI - RICS publishes no MCP server (api.rics.org/mcp returns 404)
  type: X-MCPServerCandidate
  url: mcp/rics-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rics/skills/_index.yml
  title: Three generated agent skills grounded in the real read operations of the DigitalCommunity API
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/rics/llms/rics-llms.txt
  title: Generated llms.txt for RICS - no /llms.txt is published on any RICS host
  type: LLMsTxt
  url: llms/rics-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.rics.org/
- group: company
  title: ''
  type: About
  url: https://www.rics.org/about-rics
- group: other
  title: RICS Standards and Guidance
  type: Standards
  url: https://www.rics.org/profession-standards/rics-standards-and-guidance
- group: other
  title: RICS Valuation - Global Standards (the Red Book), incorporating IVS
  type: Standards
  url: https://www.rics.org/profession-standards/rics-standards-and-guidance/sector-standards/valuation-standards/red-book
- group: other
  title: RICS Property Measurement, 2nd edition (IPMS)
  type: Standards
  url: https://www.rics.org/profession-standards/rics-standards-and-guidance/sector-standards/real-estate-standards/rics-property-measurement-2nd-edition
- group: other
  title: RICS Data Standards
  type: Standards
  url: https://www.rics.org/profession-standards/rics-standards-and-guidance/sector-standards/construction-standards/rics-data-standards
- group: docs
  href: https://artifacts.apis.io/rics/openapi/rics-data-standard-3.3.3-schema.json
  title: RICS Data Standard (RDS) 3.3.3 JSON Schema (draft-04), MIT licensed
  type: JSONSchema
  url: openapi/rics-data-standard-3.3.3-schema.json
- group: docs
  href: https://artifacts.apis.io/rics/openapi/rics-data-standard-3.3.3-schema.xsd
  title: RICS Data Standard (RDS) 3.3.3 XSD, MIT licensed
  type: XMLSchema
  url: openapi/rics-data-standard-3.3.3-schema.xsd
- group: design
  href: https://artifacts.apis.io/rics/openapi/rics-data-standard-3.3.3-description.json
  title: RICS Data Standard 3.3.3 schema description, licence and contact block
  type: DataModel
  url: openapi/rics-data-standard-3.3.3-description.json
- group: build
  href: https://artifacts.apis.io/rics/openapi/rics-data-standard-3.3.3-example.json
  title: RICS Data Standard 3.3.3 reference example instance (rics:DataTransfer)
  type: Examples
  url: openapi/rics-data-standard-3.3.3-example.json
- group: build
  href: https://artifacts.apis.io/rics/openapi/rics-data-standard-3.3.3-ipms-example.json
  title: RICS Data Standard 3.3.3 IPMS example instance
  type: Examples
  url: openapi/rics-data-standard-3.3.3-ipms-example.json
- group: build
  href: https://artifacts.apis.io/rics/openapi/rics-data-standard-3.3.3-icms-example.json
  title: RICS Data Standard 3.3.3 ICMS example instance
  type: Examples
  url: openapi/rics-data-standard-3.3.3-icms-example.json
- group: build
  title: RICS Data Standard canonical repository (MIT licence, latest release v3.3.3, March 2022)
  type: SourceCode
  url: https://github.com/RICS-Data-Standard/RDS
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RICS-Data-Standard
- group: other
  href: https://artifacts.apis.io/rics/openapi/rics-azure-ad-b2c-openid-configuration.json
  title: RICS Azure AD B2C OpenID Connect discovery document (member sign-in, tenant ricsb2clive.onmicrosoft.com, policy B2C_1A_RICS_signup_signin) fetched anonymously 2026-07-26
  type: OpenIDConnect
  url: openapi/rics-azure-ad-b2c-openid-configuration.json
- group: auth
  title: Live OIDC discovery endpoint for RICS member sign-in
  type: Authentication
  url: https://b2clogin.rics.org/ricsb2clive.onmicrosoft.com/B2C_1A_RICS_signup_signin/v2.0/.well-known/openid-configuration
- group: start
  title: RICS Intermediary Identity Service sign-in (Azure AD B2C)
  type: Login
  url: https://services.rics.org/Rics.IntermediaryIdentityService/
- group: other
  title: RICS regulation of members and regulated firms
  type: Regulation
  url: https://www.rics.org/regulation
- group: other
  title: Find a Surveyor - public directory of RICS-regulated firms (no documented API)
  type: Directory
  url: https://www.ricsfirms.com/
- group: other
  title: isurv - RICS subscription platform carrying the standards, guidance and document downloads
  type: KnowledgeBase
  url: https://www.isurv.com/
- group: company
  title: RICS Tech Partner Programme
  type: Partners
  url: https://www.rics.org/get-involved/rics-tech-partner-programme
- group: company
  title: RICS news and insights - the professional body's editorial and research publishing
  type: Blog
  url: https://www.rics.org/news-insights
- group: operate
  title: Contact RICS - the only published support route; there is no developer support channel
  type: Support
  url: https://www.rics.org/footer/contact-us
- group: operate
  title: myRICS community - member discussion platform
  type: Community
  url: https://community.rics.org/home
- group: start
  title: Apply to join RICS - membership signup (there is no API signup of any kind)
  type: SignUp
  url: https://www.rics.org/join-rics/apply-to-join-rics
- group: commercial
  title: RICS join fees - published membership pricing (no API pricing exists)
  type: Pricing
  url: https://www.rics.org/join-rics/join-fees
- group: commercial
  title: RICS professional fees - annual subscription rates by region
  type: Pricing
  url: https://www.rics.org/renew-my-membership/professional-fees
- group: commercial
  title: rics.org terms and conditions
  type: TermsOfService
  url: https://www.rics.org/footer/rics-org-terms-and-conditions
- group: commercial
  title: RICS privacy policy
  type: PrivacyPolicy
  url: https://www.rics.org/footer/rics-privacy-policy
- group: other
  title: RICS Data Standard support contact, per the RDS schema description block
  type: Email
  url: mailto:datastandards@rics.org
- group: other
  title: RICS membership enquiries
  type: Email
  url: mailto:join@rics.org
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rics
- group: commercial
  href: https://artifacts.apis.io/rics/terms/rics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rics/privacy/rics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rics/eligibility/rics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rics/ai-preferences/rics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rics/data-license/rics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rics-data-license.yml
created: '2026-07-26'
description: 'RICS, the Royal Institution of Chartered Surveyors, is the British royal-chartered professional body founded in London in 1868 that qualifies, regulates and sets standards for surveyors, valuers and built-environment professionals worldwide, with the United Kingdom as its home market. In the property value chain it sits on the professional and valuation side rather than the listings side: it writes the RICS Valuation - Global Standards (the Red Book, incorporating IVS), the RICS Home Survey Standard, RICS Property Measurement / IPMS, ICMS, ILMS and the Rules of Conduct, it regulates roughly 12,000 RICS-regulated firms, and it runs the consumer-facing Find a Surveyor directory at ricsfirms.com and the isurv knowledge platform. Because the United Kingdom has no MLS, there is no RESO here at all - no RESO Web API or Data Dictionary certification, no OData $metadata, no Universal Property Identifier - so the "certified but unreachable" pattern does not apply; there is simply no
  listing-data certification layer in this market. What RICS does publish is genuinely machine-readable: the RICS Data Standard (RDS) 3.3.3 is an MIT-licensed JSON Schema and XSD covering land, property and infrastructure assets and incorporating ICMS, ILMS, IPMS, IVS and IBOS, hosted openly on GitHub at RICS-Data-Standard/RDS and downloadable anonymously. RICS also operates one real production API - the DigitalCommunity API at api.rics.org, whose OpenAPI 3.0.1 contract is served publicly and anonymously from a live Swagger UI - but it is not a public data API: it exposes RICS firm regulation schemes, PII and redress records, subscriptions, payments, member profiles and survey-writer integration, and its own description states that credentials must first be issued by RICS. There is no developer portal, no self-serve signup, and no open dataset from RICS; the UK''s open property data layer belongs to HM Land Registry and Ordnance Survey, not to the professional body.'
layout: provider
modified: '2026-07-26'
name: RICS (Royal Institution of Chartered Surveyors)
nav: Providers
network: true
overview: 'RICS (Royal Institution of Chartered Surveyors) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Azure Storage API, Ola Merchant Post API, Payment API, and 4 more. Tagged areas include Real Estate, United Kingdom, Industry Body, Valuation, and Standards.


  The RICS (Royal Institution of Chartered Surveyors) catalog on APIs.io includes 1 Spectral governance ruleset.


  RICS (Royal Institution of Chartered Surveyors)''s developer surface includes authentication, changelog, code examples, engineering blog, support, signup flow, pricing, and 48 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: RICS (Royal Institution of Chartered Surveyors) API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: rics-rules
scopes:
- name: RICS (Royal Institution of Chartered Surveyors) Scopes
  scope_count: 1
  slug: rics-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 39.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: base
      contribution: -1.44
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.36
  coverage:
    artifact_dirs: 30
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 51.3
    developer_ergonomics: 27.3
    discoverability: 62.5
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  open_source:
    applies: true
    score: 25.0
  previous_composite: 39.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rics/rics-2026-09-02T153806.png
security:
- kind: authentication
  name: RICS (Royal Institution of Chartered Surveyors) Authentication
  slug: rics-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: RICS (Royal Institution of Chartered Surveyors) Domain Security
  slug: rics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Authenticate with RICS and read a firm's regulation scheme
  slug: rics-authenticate-and-read-regulation-scheme
  url: https://artifacts.apis.io/rics/skills/rics-authenticate-and-read-regulation-scheme.md
- name: Check a RICS firm's subscriptions and billing position
  slug: rics-check-firm-subscriptions-and-billing
  url: https://artifacts.apis.io/rics/skills/rics-check-firm-subscriptions-and-billing.md
- name: Validate a RICS survey-writer software licence
  slug: rics-validate-survey-writer-licence
  url: https://artifacts.apis.io/rics/skills/rics-validate-survey-writer-licence.md
slug: rics
tags:
- Real Estate
- United Kingdom
- Industry Body
- Valuation
- Standards
- Surveying
- Property Measurement
- Regulations
- Construction
- PropTech
website: https://www.rics.org/
---
