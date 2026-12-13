---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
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
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.7
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 36
  human_in_the_loop: 0
  name: Goodlord Agentic Access
  operation_count: 65
  slug: goodlord-agentic-access
  summary_line: 65 operations · 36 acting
api_count: 3
apis:
- baseURL: https://insurance-app.goodlord.co
  baseurl_source: contract
  description: Resource 'Agent' operations.
  name: Goodlord Agent API
  slug: goodlord-agent-api
- baseURL: https://api.goodoverlord.com
  baseurl_source: declared
  description: An application contains rental information and all of the applicants/guarantors which are applying for a tenancy.
  name: Goodlord Application API
  slug: goodlord-application-api
- baseURL: https://api.goodoverlord.com
  baseurl_source: declared
  description: Authentication operations
  name: Goodlord Authentication API
  slug: goodlord-authentication-api
- baseURL: https://insurance-app.goodlord.co
  baseurl_source: contract
  description: Resource 'Company' operations.
  name: Goodlord Company API
  slug: goodlord-company-api
- baseURL: https://insurance-app.goodlord.co
  baseurl_source: contract
  description: Resource 'File' operations.
  name: Goodlord File API
  slug: goodlord-file-api
- baseURL: https://insurance-app.goodlord.co
  baseurl_source: contract
  description: Resource 'InsuranceClaim' operations.
  name: Goodlord Insurance Claim API
  slug: goodlord-insuranceclaim-api
- baseURL: https://api.goodoverlord.com
  baseurl_source: declared
  description: Operations which are concerned around retrieving files
  name: Goodlord Media API
  slug: goodlord-media-api
- baseURL: https://insurance-app.goodlord.co
  baseurl_source: contract
  description: Resource 'Payment' operations.
  name: Goodlord Payment API
  slug: goodlord-payment-api
- baseURL: https://insurance-app.goodlord.co
  baseurl_source: contract
  description: Resource 'RentSchedule' operations.
  name: Goodlord Rent Schedule API
  slug: goodlord-rentschedule-api
- baseURL: https://insurance-app.goodlord.co
  baseurl_source: contract
  description: Resource 'RentScheduleRow' operations.
  name: Goodlord Rent Schedule Row API
  slug: goodlord-rentschedulerow-api
- baseURL: https://insurance-app.goodlord.co
  baseurl_source: contract
  description: Resource 'RentScheduleRowPostDto' operations.
  name: Goodlord Rent Schedule Row Post Dto API
  slug: goodlord-rentschedulerowpostdto-api
- baseURL: https://insurance-app.goodlord.co
  baseurl_source: contract
  description: Resource 'RentScheduleRowUpdate' operations.
  name: Goodlord Rent Schedule Row Update API
  slug: goodlord-rentschedulerowupdate-api
- baseURL: https://insurance-app.goodlord.co
  baseurl_source: contract
  description: Resource 'Role' operations.
  name: Goodlord Role API
  slug: goodlord-role-api
- baseURL: https://insurance-app.goodlord.co
  baseurl_source: contract
  description: Resource 'RoleGroup' operations.
  name: Goodlord Role Group API
  slug: goodlord-rolegroup-api
- baseURL: https://api.goodoverlord.com
  baseurl_source: declared
  description: A person who exists on an application.
  name: Goodlord Subject API
  slug: goodlord-subject-api
artifact_total: 30
asyncapis:
- description: ''
  name: Goodlord Referencing Webhooks
  slug: goodlord-referencing-webhooks
collections:
- collection_type: open
  name: Insurance App
  slug: open-goodlord-insurance-app-api
- collection_type: open
  name: Referencing API
  slug: open-goodlord-referencing-api-sandbox
- collection_type: open
  name: Referencing API
  slug: open-goodlord-referencing-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/goodlord/overview
- group: commercial
  href: https://artifacts.apis.io/goodlord/plans/goodlord-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/goodlord-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/goodlord/capabilities/goodlord-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/goodlord-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/goodlord/overlays/goodlord-referencing-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/goodlord-referencing-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/goodlord/overlays/goodlord-referencing-api-sandbox-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/goodlord-referencing-api-sandbox-overlay.yaml
- group: other
  href: https://artifacts.apis.io/goodlord/overlays/goodlord-insurance-app-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/goodlord-insurance-app-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/goodlord/conventions/goodlord-conventions.yml
  title: ''
  type: Conventions
  url: conventions/goodlord-conventions.yml
- group: design
  href: https://artifacts.apis.io/goodlord/errors/goodlord-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/goodlord-problem-types.yml
- group: design
  href: https://artifacts.apis.io/goodlord/data-model/goodlord-data-model.yml
  title: ''
  type: DataModel
  url: data-model/goodlord-data-model.yml
- group: design
  href: https://artifacts.apis.io/goodlord/lifecycle/goodlord-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/goodlord-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://goodlord.statuspal.io/
- group: design
  href: https://artifacts.apis.io/goodlord/conformance/goodlord-conformance.yml
  title: ''
  type: Conformance
  url: conformance/goodlord-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.goodlord.com/
- group: start
  href: https://artifacts.apis.io/goodlord/sandbox/goodlord-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/goodlord-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/goodlord/well-known/goodlord-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/goodlord-well-known.yml
- group: agent
  href: https://artifacts.apis.io/goodlord/llms/goodlord-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goodlord-llms.txt
- group: agent
  href: https://artifacts.apis.io/goodlord/mcp/goodlord-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/goodlord-mcp.yml
- group: design
  href: https://artifacts.apis.io/goodlord/asyncapi/goodlord-referencing-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/goodlord-referencing-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/goodlord/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  title: ''
  type: APIReference
  url: https://portal.goodlord.co/portal/catalogue-products/referencing-product-1/dHlrL3Byb2QtcmVmZXJlbmNpbmctYXBp/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://portal.goodlord.co/blog/2024/8/22/getting-started-with-goodlords-referencing-api
- group: operate
  title: ''
  type: Support
  url: https://www.goodlord.com/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://agenthelp.goodlord.co/s/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.goodlord.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.goodlord.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/goodlord/security/goodlord-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/goodlord-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/goodlord/security/goodlord-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goodlord-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/goodlord/agentic-access/goodlord-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/goodlord-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/goodlord/scopes/goodlord-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/goodlord-scopes.yml
- group: auth
  href: https://artifacts.apis.io/goodlord/authentication/goodlord-authentication.yml
  title: ''
  type: Authentication
  url: authentication/goodlord-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.goodlord.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.goodlord.co/
- group: docs
  title: ''
  type: Documentation
  url: https://portal.goodlord.co/portal/catalogue-products
- group: company
  title: ''
  type: Blog
  url: https://www.goodlord.com/newsagent
- group: company
  title: ''
  type: Blog
  url: https://portal.goodlord.co/blog
- group: auth
  title: ''
  type: Authentication
  url: https://portal.goodlord.co/portal/catalogue-products/referencing-product-1
- group: other
  title: ''
  type: OpenIDConnectDiscovery
  url: https://login.goodlord.co/7ddbafdc-ee33-46fb-968a-3011e2a0a825/B2C_1A_2_SIGNUPORSIGNIN/v2.0/.well-known/openid-configuration
- group: start
  title: ''
  type: Login
  url: https://app.goodlord.co/
- group: company
  title: ''
  type: Partners
  url: https://www.goodlord.com/about/our-partners
- group: commercial
  title: ''
  type: Pricing
  url: https://www.goodlord.com/platform
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/goodlord
- group: operate
  title: ''
  type: Contact
  url: https://www.goodlord.com/contact-us
- group: commercial
  href: https://artifacts.apis.io/goodlord/terms/goodlord-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/goodlord-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/goodlord/privacy/goodlord-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/goodlord-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/goodlord/compliance/goodlord-compliance.yml
  title: ''
  type: Attestations
  url: compliance/goodlord-compliance.yml
- group: other
  href: https://artifacts.apis.io/goodlord/eligibility/goodlord-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/goodlord-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/goodlord/ai-preferences/goodlord-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/goodlord-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/goodlord/data-license/goodlord-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/goodlord-data-license.yml
created: '2026-07-26'
description: 'Goodlord (Oh Goodlord Limited, London) is a United Kingdom PropTech platform that digitises the pre-tenancy and tenancy lifecycle for residential letting agents, landlords and tenants — tenant referencing, e-signed tenancy contracts, rent and deposit payments, rent protection insurance, guarantors, PEPs and sanctions checks, inventories, utility switching and end-of-tenancy. It sits in the middle of the UK rental value chain, between the agency CRM (Reapit, Alto, Street, Qube) and the regulated deposit schemes, insurers and utility suppliers, rather than on the listings side controlled by the Rightmove/Zoopla portal duopoly. Its API posture is unusually open for the UK sector but is honestly split in two — the documentation is genuinely public and the machine-readable contracts are downloadable without a login from a Tyk-powered developer portal at portal.goodlord.co, yet credentials are not self-serve: the portal''s own registration page returns "Registration is not allowed"
  and requires an invite code, and Goodlord''s own getting-started guide instructs developers to obtain sandbox and production access through a Goodlord sales manager or account manager. Public contract, partner-gated keys. There is no RESO reference of any kind — RESO is a US NAR/MLS construct with no United Kingdom counterpart — and Goodlord publishes no open data.'
finops:
- has_sources: true
  method: derived
  name: Goodlord Finops
  primary_unit: ''
  service_category: ''
  slug: goodlord-finops
  template: true
image: https://www.goodlord.com/hubfs/goodlord-logo-1.jpg
layout: provider
modified: '2026-07-26'
name: Goodlord
nav: Providers
network: true
overview: 'Goodlord publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Agent API, Application API, Authentication API, and 12 more. Tagged areas include Real Estate, United Kingdom, PropTech, Property Management, and Rentals.


  The Goodlord catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Goodlord''s developer surface includes sandbox, API reference, getting-started guide, support, authentication, documentation, engineering blog, and 41 more developer resources.'
plans:
- name: Goodlord Plans Pricing
  plan_count: 0
  slug: goodlord-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Goodlord API Rules
  rule_count: 70
  severity_counts:
    error: 57
    hint: 0
    info: 3
    warn: 10
  slug: goodlord-rules
scopes:
- name: Goodlord Scopes
  scope_count: 2
  slug: goodlord-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: strong
  composite: 61.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.91
      facet: regulatory
      mean: 16.6
      score: 36.0
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 55.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.98
  coverage:
    artifact_dirs: 38
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.3
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 66.1
    developer_ergonomics: 68.7
    discoverability: 71.4
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 73.3
      derived: 0
      marker_coverage: 26.7
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 36.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/goodlord/goodlord-2026-08-07T165804.png
security:
- kind: authentication
  name: Goodlord Authentication
  slug: goodlord-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Goodlord Domain Security
  slug: goodlord-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Goodlord Trust Center
  slug: goodlord-trust-center
  summary_line: ISO 27001, GDPR
skill_count: 3
skills:
- name: Collect a guarantor and clear referencing conditions
  slug: goodlord-collect-a-guarantor
- name: File a rent protection insurance claim with Goodlord
  slug: goodlord-file-a-rent-protection-claim
- name: Reference a tenant with Goodlord
  slug: goodlord-reference-a-tenant
slug: goodlord
tags:
- Real Estate
- United Kingdom
- PropTech
- Property Management
- Rentals
- Lettings
- Tenant Referencing
- Tenancy Management
- Insurance
- Payments
website: https://www.goodlord.com/
---
