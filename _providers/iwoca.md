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
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: verified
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
  score: 27.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Iwoca Agentic Access
  operation_count: 29
  slug: iwoca-agentic-access
  summary_line: 29 operations · 16 acting
api_count: 1
apis:
- baseURL: https://www.iwoca.co.uk/api/lending/v2.2
  baseurl_source: declared
  description: The Application API from Iwoca — 2 operation(s) for application.
  name: Iwoca Application API
  slug: iwoca-application-api
- baseURL: https://www.iwoca.co.uk/api/lending/v2.2
  baseurl_source: declared
  description: The Authentication Check API from Iwoca — 1 operation(s) for authentication check.
  name: Iwoca Authentication Check API
  slug: iwoca-authentication-check-api
- baseURL: https://www.iwoca.co.uk/api/lending/v2.2
  baseurl_source: declared
  description: The Customer API from Iwoca — 1 operation(s) for customer.
  name: Iwoca Customer API
  slug: iwoca-customer-api
- baseURL: https://www.iwoca.co.uk/api/lending/v2.2
  baseurl_source: declared
  description: The Developer Portal API from Iwoca — 1 operation(s) for developer portal.
  name: Iwoca Developer Portal API
  slug: iwoca-developer-portal-api
- baseURL: https://www.iwoca.co.uk/api/lending/v2.2
  baseurl_source: declared
  description: The Documents API from Iwoca — 2 operation(s) for documents.
  name: Iwoca Documents API
  slug: iwoca-documents-api
- baseURL: https://www.iwoca.co.uk/api/lending/v2.2
  baseurl_source: declared
  description: The Eligibility check API from Iwoca — 1 operation(s) for eligibility check.
  name: Iwoca Eligibility check API
  slug: iwoca-eligibility-check-api
- baseURL: https://www.iwoca.co.uk/api/lending/v2.2
  baseurl_source: declared
  description: The Funding Account Details API from Iwoca — 1 operation(s) for funding account details.
  name: Iwoca Funding Account Details API
  slug: iwoca-funding-account-details-api
- baseURL: https://www.iwoca.co.uk/api/lending/v2.2
  baseurl_source: declared
  description: The Fundings API from Iwoca — 1 operation(s) for fundings.
  name: Iwoca Fundings API
  slug: iwoca-fundings-api
- baseURL: https://www.iwoca.co.uk/api/lending/v2.2
  baseurl_source: declared
  description: The Introducers API from Iwoca — 1 operation(s) for introducers.
  name: Iwoca Introducers API
  slug: iwoca-introducers-api
- baseURL: https://www.iwoca.co.uk/api/lending/v2.2
  baseurl_source: declared
  description: The Login Link API from Iwoca — 1 operation(s) for login link.
  name: Iwoca Login Link API
  slug: iwoca-login-link-api
- baseURL: https://www.iwoca.co.uk/api/lending/v2.2
  baseurl_source: declared
  description: The Offers API from Iwoca — 1 operation(s) for offers.
  name: Iwoca Offers API
  slug: iwoca-offers-api
- baseURL: https://www.iwoca.co.uk/api/lending/v2.2
  baseurl_source: declared
  description: The Prequalification API from Iwoca — 1 operation(s) for prequalification.
  name: Iwoca Prequalification API
  slug: iwoca-prequalification-api
- baseURL: https://www.iwoca.co.uk/api/lending/v2.2
  baseurl_source: declared
  description: The Repayment Schedule API from Iwoca — 1 operation(s) for repayment schedule.
  name: Iwoca Repayment Schedule API
  slug: iwoca-repayment-schedule-api
- baseURL: https://www.iwoca.co.uk/api/lending/v2.2
  baseurl_source: declared
  description: Endpoints for moving your own sandbox customers through the application states you want to test against. Available in the sandbox environment only; production returns 404.
  name: Iwoca Sandbox API
  slug: iwoca-sandbox-api
- baseURL: https://www.iwoca.co.uk/api/lending/v2.2
  baseurl_source: declared
  description: The Select API from Iwoca — 1 operation(s) for select.
  name: Iwoca Select API
  slug: iwoca-select-api
- baseURL: https://www.iwoca.co.uk/api/lending/v2.2
  baseurl_source: declared
  description: Endpoints for partners to configure their webhook receiver and subscribe to or unsubscribe from individual webhook event types.
  name: Iwoca Webhook Management API
  slug: iwoca-webhook-management-api
- baseURL: https://www.iwoca.co.uk/api/lending/v2.2
  baseurl_source: declared
  description: Webhook events that iwoca sends to partner-hosted endpoints. Each webhook below documents the JSON body iwoca will POST when the corresponding event happens.
  name: Iwoca Webhooks API
  slug: iwoca-webhooks-api
artifact_total: 28
asyncapis:
- description: ''
  name: Iwoca Webhooks
  slug: iwoca-webhooks
common:
- group: build
  href: https://artifacts.apis.io/iwoca/packages/iwoca-packages.yml
  title: ''
  type: SDKs
  url: packages/iwoca-packages.yml
- group: build
  href: https://artifacts.apis.io/iwoca/packages/iwoca-packages.yml
  title: ''
  type: Packages
  url: packages/iwoca-packages.yml
- group: agent
  href: https://artifacts.apis.io/iwoca/agentic-access/iwoca-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/iwoca-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/iwoca/rules/iwoca-rules.yml
  title: ''
  type: Spectral
  url: rules/iwoca-rules.yml
- group: design
  href: https://artifacts.apis.io/iwoca/vocabulary/iwoca-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/iwoca-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/iwoca/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/iwoca/asyncapi/iwoca-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/iwoca-webhooks.yml
- group: start
  href: https://artifacts.apis.io/iwoca/sandbox/iwoca-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/iwoca-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://link.iwoca.com/security
- group: auth
  href: https://artifacts.apis.io/iwoca/authentication/iwoca-authentication.yml
  title: ''
  type: Authentication
  url: authentication/iwoca-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://lending-api-docs.iwoca.co.uk/guides/general/api-versioning-policy.md
- group: design
  href: https://artifacts.apis.io/iwoca/lifecycle/iwoca-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/iwoca-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/iwoca/errors/iwoca-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/iwoca-problem-types.yml
- group: design
  href: https://artifacts.apis.io/iwoca/conformance/iwoca-conformance.yml
  title: ''
  type: Conformance
  url: conformance/iwoca-conformance.yml
- group: agent
  href: https://artifacts.apis.io/iwoca/llms/iwoca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iwoca-llms.txt
- group: auth
  href: https://artifacts.apis.io/iwoca/well-known/iwoca-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/iwoca-support-security.txt
- group: auth
  href: https://artifacts.apis.io/iwoca/well-known/iwoca-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/iwoca-security.txt
- group: agent
  href: https://artifacts.apis.io/iwoca/well-known/iwoca-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/iwoca-well-known.yml
- group: other
  href: https://artifacts.apis.io/iwoca/hosts/iwoca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iwoca-hosts.yml
- group: other
  href: https://artifacts.apis.io/iwoca/vendors/iwoca-vendors.yml
  title: ''
  type: Vendors
  url: vendors/iwoca-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.iwoca.co.uk/compliance/pricing
- group: start
  title: ''
  type: Login
  url: https://www.iwoca.co.uk/login/
- group: start
  title: ''
  type: GettingStarted
  url: https://lending-api-docs.iwoca.co.uk/guides/getting-started/ai-integration
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/iwoca
- group: auth
  href: https://artifacts.apis.io/iwoca/security/iwoca-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/iwoca-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/iwoca/security/iwoca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iwoca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.iwoca.co.uk
- group: docs
  title: ''
  type: Documentation
  url: https://lending-api-docs.iwoca.co.uk
- group: operate
  title: ''
  type: Support
  url: https://support.iwoca.co.uk/en/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.iwoca.co.uk/compliance/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iwoca.co.uk/compliance/customer-privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.iwoca.co.uk/news
created: '2026-12-04'
description: Iwoca provides flexible business loans and credit cards to small and medium-sized enterprises in the UK. Their mission is to make finance feel like a superpower, not a headache, helping owners focus on growth rather than paperwork. The company offers a range of products including Flexi‑Loans, iwocaPay, and business credit cards, with dedicated support and resources for various industries.
layout: provider
modified: '2026-12-04'
name: Iwoca
nav: Providers
network: true
overview: 'Iwoca publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Application API, Authentication Check API, Customer API, and 14 more. Tagged areas include Finance, Small Business, Loans, Credit Cards, and United Kingdom.


  The Iwoca catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Iwoca''s developer surface includes sandbox, authentication, pricing, getting-started guide, documentation, support, engineering blog, and 25 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Iwoca API Rules
  rule_count: 46
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 4
  slug: iwoca-rules
score:
  band: developing
  composite: 51.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 19.5
      score: 28.3
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 47.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.37
  coverage:
    artifact_dirs: 24
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 59.0
    developer_ergonomics: 55.2
    discoverability: 80.4
    operational_transparency: 28.6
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
  previous_composite: 51.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/iwoca/iwoca-2026-12-08T221454.png
security:
- kind: authentication
  name: Iwoca Authentication
  slug: iwoca-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Iwoca Domain Security
  slug: iwoca-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Iwoca Vulnerability Disclosure
  slug: iwoca-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: iwoca-introducer-create
  slug: iwoca-introducer-create
  url: https://artifacts.apis.io/iwoca/skills/iwoca-introducer-create.md
- name: iwoca-manage-webhooks
  slug: iwoca-manage-webhooks
  url: https://artifacts.apis.io/iwoca/skills/iwoca-manage-webhooks.md
- name: iwoca-prequalification
  slug: iwoca-prequalification
  url: https://artifacts.apis.io/iwoca/skills/iwoca-prequalification.md
- name: iwoca-submit-application
  slug: iwoca-submit-application
  url: https://artifacts.apis.io/iwoca/skills/iwoca-submit-application.md
- name: iwoca-upload-document
  slug: iwoca-upload-document
  url: https://artifacts.apis.io/iwoca/skills/iwoca-upload-document.md
slug: iwoca
tags:
- Finance
- Small Business
- Loans
- Credit Cards
- United Kingdom
website: https://www.iwoca.co.uk
---
