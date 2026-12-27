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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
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
  score: 28.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: APOLLO Insurance Agentic Access
  operation_count: 8
  slug: apollo-insurance-agentic-access
  summary_line: 8 operations · 5 acting
api_count: 3
apis:
- baseURL: https://fpl95knwc1.execute-api.ca-central-1.amazonaws.com/1_0_0
  baseurl_source: declared
  description: The Affiliates API from APOLLO Insurance — 2 operation(s) for affiliates.
  name: APOLLO Insurance Affiliates API
  phrasing_intents:
  - id: public-api-affiliates-application-post
    intent: Create a pre-filled application
    question: How do I pre-fill a tenant application with the tenant's answers?
  - id: public-api-affiliates-quote-post
    intent: Quote a tenant application
    question: How do I get a quote for a tenant application?
  - id: post-api-affiliates-affiliateId-tenant-quote
    intent: Generate a tenant quote
    question: How do I generate a quote for a tenant application?
  - id: post-affiliates-affiliateId-application
    intent: Create a tenant application
    question: How do I create a pre-filled tenant application?
  phrasing_ops: 4
  slug: apollo-insurance-affiliates-api
- baseURL: https://fpl95knwc1.execute-api.ca-central-1.amazonaws.com/1_0_0
  baseurl_source: declared
  description: The Compliance API from APOLLO Insurance — 3 operation(s) for compliance.
  name: APOLLO Insurance Compliance API
  phrasing_intents:
  - id: get-compliance-status
    intent: Get one tenant's insurance compliance status
    question: Is a specific tenant compliant with insurance requirements?
  - id: get-compliance-partnerId-propertyId
    intent: Get compliance status for all tenants of a property
    question: Which tenants at a property are compliant?
  - id: post-compliance-callback-example
    intent: Send a policy event to a partner destination
    question: How does a partner receive policy event notifications?
  phrasing_ops: 3
  slug: apollo-insurance-compliance-api
- baseURL: https://fpl95knwc1.execute-api.ca-central-1.amazonaws.com/1_0_0
  baseurl_source: declared
  description: The Quote API from APOLLO Insurance — 1 operation(s) for quote.
  name: APOLLO Insurance Quote API
  phrasing_intents:
  - id: post-quote-tenant-partnerId
    intent: Get a tenant insurance quote
    question: How do I get a quote for a tenant's insurance?
  phrasing_ops: 1
  slug: apollo-insurance-quote-api
artifact_total: 24
asyncapis:
- description: ''
  name: Apollo Insurance Covertrack Webhooks
  slug: apollo-insurance-covertrack-webhooks
- description: ''
  name: Apollo Insurance Webhooks
  slug: apollo-insurance-webhooks
collections:
- collection_type: open
  name: Public API - Affiliates
  slug: open-apollo-insurance-affiliates-legacy
- collection_type: open
  name: Affiliates API
  slug: open-apollo-insurance-affiliates
- collection_type: open
  name: CoverTrack API's
  slug: open-apollo-insurance-covertrack
common:
- group: design
  href: https://artifacts.apis.io/apollo-insurance/asyncapi/apollo-insurance-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/apollo-insurance-webhooks.yml
- group: design
  href: https://artifacts.apis.io/apollo-insurance/rules/apollo-insurance-rules.yml
  title: ''
  type: Spectral
  url: rules/apollo-insurance-rules.yml
- group: design
  href: https://artifacts.apis.io/apollo-insurance/json-ld/apollo-insurance-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apollo-insurance-context.jsonld
- group: design
  href: https://artifacts.apis.io/apollo-insurance/vocabulary/apollo-insurance-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/apollo-insurance-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/apollo-insurance/lifecycle/apollo-insurance-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/apollo-insurance-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/apollo-insurance/hosts/apollo-insurance-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apollo-insurance-hosts.yml
- group: other
  href: https://artifacts.apis.io/apollo-insurance/vendors/apollo-insurance-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apollo-insurance-vendors.yml
- group: other
  href: https://artifacts.apis.io/apollo-insurance/capabilities/apollo-insurance-capability-edges.yml
  title: APOLLO Insurance Business Capability Map
  type: CapabilityMap
  url: capabilities/apollo-insurance-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/apollo-insurance/overlays/apollo-insurance-affiliates-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/apollo-insurance-affiliates-overlay.yaml
- group: other
  href: https://artifacts.apis.io/apollo-insurance/overlays/apollo-insurance-affiliates-legacy-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/apollo-insurance-affiliates-legacy-overlay.yaml
- group: other
  href: https://artifacts.apis.io/apollo-insurance/overlays/apollo-insurance-covertrack-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/apollo-insurance-covertrack-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/apollo-insurance/mcp/apollo-insurance-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/apollo-insurance-mcp.yml
- group: agent
  href: https://artifacts.apis.io/apollo-insurance/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/apollo-insurance/conventions/apollo-insurance-conventions.yml
  title: ''
  type: Conventions
  url: conventions/apollo-insurance-conventions.yml
- group: design
  href: https://artifacts.apis.io/apollo-insurance/conventions/apollo-insurance-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/apollo-insurance-conventions.yml
- group: design
  href: https://artifacts.apis.io/apollo-insurance/errors/apollo-insurance-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/apollo-insurance-problem-types.yml
- group: design
  href: https://artifacts.apis.io/apollo-insurance/lifecycle/apollo-insurance-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/apollo-insurance-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/apollo-insurance/sandbox/apollo-insurance-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/apollo-insurance-sandbox.yml
- group: design
  href: https://artifacts.apis.io/apollo-insurance/data-model/apollo-insurance-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apollo-insurance-data-model.yml
- group: build
  href: https://artifacts.apis.io/apollo-insurance/examples/apollo-insurance-examples.yml
  title: ''
  type: Examples
  url: examples/apollo-insurance-examples.yml
- group: design
  href: https://artifacts.apis.io/apollo-insurance/components/apollo-insurance-components.yml
  title: ''
  type: Components
  url: components/apollo-insurance-components.yml
- group: design
  href: https://artifacts.apis.io/apollo-insurance/asyncapi/apollo-insurance-covertrack-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/apollo-insurance-covertrack-webhooks.yml
- group: design
  href: https://artifacts.apis.io/apollo-insurance/conformance/apollo-insurance-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apollo-insurance-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://apollocover.com/security
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://apollocover.com/security
- group: agent
  href: https://artifacts.apis.io/apollo-insurance/agentic-access/apollo-insurance-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apollo-insurance-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apollo-insurance/security/apollo-insurance-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/apollo-insurance-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/apollo-insurance/security/apollo-insurance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apollo-insurance-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/apollo-insurance/authentication/apollo-insurance-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apollo-insurance-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://apollocover.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.apollocover.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.apollocover.com/docs/public-affiliate-api/27500feeac1b7-introduction
- group: company
  title: ''
  type: Partners
  url: https://apollocover.com/partnerships
- group: operate
  title: ''
  type: SupportCenter
  url: https://help.apollocover.com/
- group: start
  title: ''
  type: CustomerPortal
  url: https://policy-portal.apollocover.com/
- group: company
  title: ''
  type: Blog
  url: https://apollocover.com/magazine
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://apollocover.com/privacy-policy
- group: docs
  title: ''
  type: APIReference
  url: https://docs.apollocover.com/docs/public-affiliate-api/a8a7ea17b0889-affiliates-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.apollocover.com/docs/public-affiliate-api/27500feeac1b7-introduction
- group: operate
  title: ''
  type: Support
  url: https://help.apollocover.com/en/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://apollocover.com/terms-conditions/
- group: start
  title: ''
  type: Login
  url: https://policy-portal.apollocover.com/
- group: operate
  title: ''
  type: Contact
  url: https://apollocover.com/contact-us
- group: company
  title: ''
  type: About
  url: https://apollocover.com/about-us
- group: company
  title: ''
  type: Careers
  url: https://apollocover.com/about-us/join-the-team
- group: company
  title: ''
  type: InvestorRelations
  url: https://apollocover.com/about-us/investor-relations
- group: company
  title: ''
  type: Press
  url: https://apollocover.com/about-us/in-the-news
- group: other
  title: ''
  type: Reviews
  url: https://apollocover.com/reviews
- group: other
  title: ''
  type: SiteMap
  url: https://apollocover.com/site-map
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/apolloexchange
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/theapollomag
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/apolloinsurance
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/apolloinsurance
- group: commercial
  href: https://artifacts.apis.io/apollo-insurance/terms/apollo-insurance-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apollo-insurance-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/apollo-insurance/privacy/apollo-insurance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/apollo-insurance-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/apollo-insurance/compliance/apollo-insurance-compliance.yml
  title: ''
  type: Attestations
  url: compliance/apollo-insurance-compliance.yml
- group: other
  href: https://artifacts.apis.io/apollo-insurance/eligibility/apollo-insurance-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/apollo-insurance-eligibility.yml
- group: company
  title: APOLLO Insurance
  type: Website
  url: https://apollocover.com
- group: docs
  href: https://artifacts.apis.io/apollo-insurance/ai-preferences/apollo-insurance-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/apollo-insurance-ai-preferences.yml
created: '2026-07-25'
description: 'APOLLO Insurance (APOLLO Insurance Agency Ltd., apollocover.com) is a Vancouver-founded Canadian digital insurance brokerage and MGA-style distribution platform that sells personal and small-commercial coverage entirely online — tenant and student tenant insurance in every province, homeowner, condo and townhouse, landlord and pet insurance on the personal side, and general liability, professional liability and directors and officers coverage on the business side. APOLLO does not underwrite; it distributes on a commission basis on behalf of A+ to A- rated Canadian carriers, and it sits in the thin digital-broker layer of a Big-Few Canadian market dominated by Intact, Definity, Co-operators and Desjardins. Its distinctive business is embedded tenant insurance for REITs and property managers: automated resident enrolment at lease signing, renewal handling, and real-time building-level compliance tracking, delivered through a Yardi Systems integration and its CoverTrack compliance
  product. Unusually for the Canadian insurance sector, APOLLO publishes a genuine, publicly readable developer portal at docs.apollocover.com — a Stoplight workspace with three public projects and downloadable OpenAPI definitions covering quote and application (pre-fill) for tenant insurance and compliance-status lookup for partner properties. The surface is real but partner-scoped: every call needs an affiliateId (a co-branded APOLLO subdomain) and an x-api-key token that APOLLO issues by hand to affiliates and property-manager partners, so there is no self-serve credential path and no consumer-facing API. Canada has no open-insurance mandate — OSFI supervises prudentially, the provinces (FSRA, AMF) supervise market conduct, and Consumer-Driven Banking excludes insurance entirely — so nothing forces this disclosure; APOLLO published it as a distribution strategy. No ACORD, AL3, IVANS or agency-management-system reference appears anywhere in its public site or documentation.'
image: https://platform-assets.apollocover.com/apollo.svg
json_schemas:
- name: ComplianceStatus
  property_count: 6
  slug: apollo-insurance-compliance-status
- name: EmbeddedOptions
  property_count: 4
  slug: apollo-insurance-embedded-options
- name: ExternalId
  property_count: 0
  slug: apollo-insurance-external-id
- name: LeadSource
  property_count: 2
  slug: apollo-insurance-lead-source
- name: PaymentPeriod
  property_count: 0
  slug: apollo-insurance-payment-period
- name: TenantInsuranceQuestions
  property_count: 49
  slug: apollo-insurance-tenant-insurance-questions
- name: TenantInsuranceQuoteQuestions
  property_count: 49
  slug: apollo-insurance-tenant-insurance-quote-questions
jsonld:
- class_count: 7
  name: Apollo Insurance Context
  property_count: 60
  slug: apollo-insurance-context
layout: provider
modified: '2026-07-25'
name: APOLLO Insurance
nav: Providers
network: true
overview: 'APOLLO Insurance publishes 3 API contracts indexed on the [APIs.io](https://apis.io/) network: Affiliates API, Compliance API, and Quote API. Tagged areas include Insurance, Canada, Insurtech, Brokerage, and Embedded Insurance.


  The APOLLO Insurance catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 1 Spectral governance ruleset.


  APOLLO Insurance''s developer surface includes sandbox, code examples, authentication, documentation, engineering blog, API reference, getting-started guide, and 52 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: APOLLO Insurance API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: apollo-insurance-rules
score:
  band: strong
  composite: 58.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 16.6
      score: 26.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.07
  coverage:
    artifact_dirs: 42
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 35.6
    contract_quality: 70.3
    developer_ergonomics: 64.5
    discoverability: 80.4
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 58.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 26.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apollo-insurance/apollo-insurance-2026-07-25T200828.png
security:
- kind: authentication
  name: APOLLO Insurance Authentication
  slug: apollo-insurance-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: APOLLO Insurance Domain Security
  slug: apollo-insurance-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: APOLLO Insurance Trust Center
  slug: apollo-insurance-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS
skill_count: 3
skills:
- name: check-tenant-insurance-compliance-across-a-property-portfolio
  slug: apollo-insurance-check-tenant-compliance
  url: https://artifacts.apis.io/apollo-insurance/skills/apollo-insurance-check-tenant-compliance.md
- name: create-a-pre-filled-tenant-application-and-hand-off-to-the-launc
  slug: apollo-insurance-create-prefilled-application
  url: https://artifacts.apis.io/apollo-insurance/skills/apollo-insurance-create-prefilled-application.md
- name: quote-tenant-insurance-for-an-affiliate
  slug: apollo-insurance-quote-tenant-insurance
  url: https://artifacts.apis.io/apollo-insurance/skills/apollo-insurance-quote-tenant-insurance.md
slug: apollo-insurance
tags:
- Insurance
- Canada
- Insurtech
- Brokerage
- Embedded Insurance
- Property and Casualty
- Tenant Insurance
- Quoting
- Distribution
- Compliance
website: https://apollocover.com/
---
