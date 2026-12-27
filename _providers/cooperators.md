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
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: The Co-operators Agentic Access
  operation_count: 10
  slug: cooperators-agentic-access
  summary_line: 10 operations · 9 acting
api_count: 1
apis:
- baseURL_template: https://{partnerHost}
  baseurl_source: spec_template
  description: Quote and bind Duuo event insurance. Ordered flow — create entity, create quote, get quote, make payment. With bindOnPayment=true (the default for API partners) the policy is created and emailed autom
  name: The Co-operators Event Insurance API
  slug: cooperators-event-insurance-api
- baseURL_template: https://{partnerHost}
  baseurl_source: spec_template
  description: Quote and bind Duuo tenant (renters) insurance. Ordered flow — check eligibility, update quote, add insured, make payment. Duuo notes that Get Quote Status and Get Policies were documented as "to be r
  name: The Co-operators Tenant Insurance API
  slug: cooperators-tenant-insurance-api
arazzos:
- description: 'The full Duuo event insurance partner flow in Duuo''s mandatory order: create the entity, price the event, retrieve the quote for display, then generate the Duuo-hosted payment redirect. With bindOnPay'
  name: Duuo event insurance — quote and bind
  slug: cooperators-event-insurance-quote-and-bind
- description: 'The full Duuo tenant (renters) insurance partner flow in Duuo''s mandatory order: check eligibility with consent, add the risk detail and price it into four options, record the selection and any additi'
  name: Duuo tenant insurance — quote and bind
  slug: cooperators-tenant-insurance-quote-and-bind
artifact_total: 11
collections:
- collection_type: open
  name: Duuo Platform API
  slug: open-cooperators-duuo-platform
common:
- group: other
  href: https://artifacts.apis.io/cooperators/overlays/cooperators-duuo-platform-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cooperators-duuo-platform-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cooperators/mcp/cooperators-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/cooperators-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cooperators/agentic-access/cooperators-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cooperators-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cooperators/authentication/cooperators-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cooperators-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cooperators/security/cooperators-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cooperators-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cooperators.ca/
- group: company
  title: ''
  type: About
  url: https://www.cooperators.ca/en/about-us/corporate-overview
- group: other
  title: ''
  type: SignIn
  url: https://www.cooperators.ca/en/advisors/sign-in
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.cooperators.ca/en/about-us/corporate-overview/investor-relations
- group: auth
  title: ''
  type: SecurityAndPrivacy
  url: https://www.cooperators.ca/en/security-privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/co-operators
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cooperators.ca/en/security-privacy/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cooperators.ca/en/security-privacy/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.cooperators.ca/en/contact-us
- group: company
  title: ''
  type: News
  url: https://www.cooperators.ca/en/about-us/newsroom
- group: company
  title: Duuo blog (the group's only public developer-adjacent publishing surface)
  type: Blog
  url: https://duuo.ca/blog/
- group: company
  title: ''
  type: Careers
  url: https://www.cooperators.ca/en/about-us/careers
- group: other
  title: ''
  type: Sustainability
  url: https://www.cooperators.ca/en/about-us/sustainability
- group: build
  title: ''
  type: CodeOfConduct
  url: https://www.cooperators.ca/en/about-us/code-of-ethics-business-conduct
- group: other
  title: ''
  type: Accessibility
  url: https://www.cooperators.ca/en/client-resources/accessibility-plan-details
- group: agent
  href: https://artifacts.apis.io/cooperators/llms/cooperators-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cooperators-llms.txt
- group: design
  href: https://artifacts.apis.io/cooperators/conventions/cooperators-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cooperators-conventions.yml
- group: design
  href: https://artifacts.apis.io/cooperators/errors/cooperators-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cooperators-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cooperators/lifecycle/cooperators-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cooperators-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cooperators/conformance/cooperators-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cooperators-conformance.yml
- group: design
  href: https://artifacts.apis.io/cooperators/data-model/cooperators-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cooperators-data-model.yml
- group: start
  href: https://artifacts.apis.io/cooperators/sandbox/cooperators-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cooperators-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/cooperators/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/cooperators/terms/cooperators-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cooperators-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cooperators/privacy/cooperators-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cooperators-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cooperators/eligibility/cooperators-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cooperators-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cooperators/ai-preferences/cooperators-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cooperators-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cooperators/data-license/cooperators-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cooperators-data-license.yml
created: '2026-07-25'
description: The Co-operators is a Canadian insurance and financial services co-operative, formed in 1978 from the amalgamation of the Saskatchewan and Ontario co-operative insurers whose roots run back to the Co-operative Life Insurance Company founded in Regina in 1945. It is owned by Canadian co-operatives, credit union centrals and farm organizations rather than public shareholders, and writes multi-line property and casualty, home, auto, farm, travel and life insurance alongside group benefits, group retirement and savings, wealth management and institutional asset management, reporting more than $62 billion in assets under administration, nearly 7,000 employees and more than 2,800 licensed insurance representatives across Canada. Its API posture is partner-gated. There is no first-party developer portal on cooperators.ca — developer, developers, docs, api and partners subdomains do not resolve in DNS, and /developers, /developer, /api, /partners and /integrations all return HTTP 404
  — while the advisor and broker channel is a set of sign-in walls (lifeportal.cooperators.ca, benefitsnowlogon.cooperators.ca, basis.cooperators.ca, illustration.cumis.com). The only public API surface in the group belongs to its embedded-insurance brand Duuo, whose Duuo Platform partner APIs cover account, quote, payment and policy issuance for tenant and event insurance behind a signed partnership agreement and issued OAuth 2.0 client credentials; the developer portal Duuo advertises at developer.duuo.ca is a Postman-hosted documentation domain that returns HTTP 404 as of 2026-07-25. No ACORD, AL3 or CSIO reference was found anywhere in the company's public materials.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: The Co-operators
nav: Providers
network: true
overview: 'The Co-operators publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Event Insurance API and Tenant Insurance API. Tagged areas include Insurance, Canada, Property and Casualty, Life Insurance, and Group Benefits.


  The The Co-operators catalog on APIs.io includes 1 Spectral governance ruleset.


  The Co-operators'' developer surface includes authentication, support, product news, engineering blog, sandbox, and 28 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: The Co-operators API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: cooperators-rules
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 16.6
      score: 17.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.37
  coverage:
    artifact_dirs: 29
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 15.7
    developer_ergonomics: 48.3
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 30.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cooperators/cooperators-2026-07-25T210405.png
security:
- kind: authentication
  name: The Co-operators Authentication
  slug: cooperators-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: The Co-operators Domain Security
  slug: cooperators-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: Quote and bind Duuo event insurance
  slug: cooperators-event-insurance-quote-and-bind
  url: https://artifacts.apis.io/cooperators/skills/cooperators-event-insurance-quote-and-bind.md
- name: Quote and bind Duuo tenant insurance
  slug: cooperators-tenant-insurance-quote-and-bind
  url: https://artifacts.apis.io/cooperators/skills/cooperators-tenant-insurance-quote-and-bind.md
slug: cooperators
tags:
- Insurance
- Canada
- Property and Casualty
- Life Insurance
- Group Benefits
- Embedded Insurance
- Cooperative
- Wealth Management
- Partner API
website: https://www.cooperators.ca/
---
