---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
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
    dynamic_client_registration: documented
    error_semantics: derived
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Cardtonic Gift Card Developer API enables merchants and platforms to integrate gift card services into their websites, mobile apps, and point-of-sale systems. The API exposes a catalog of more tha
  name: Cardtonic Gift Card Developer API
  slug: gift-card-developer-api
- description: Cardtonic Virtual Dollar Cards are user-facing USD-denominated cards that let African customers pay merchants that accept Visa/Mastercard globally. The product is currently consumed through the Cardto
  name: Cardtonic Virtual Dollar Card
  slug: virtual-dollar-card
- description: Cardtonic Bill Payments cover airtime top-ups, mobile data, electricity, TV subscriptions, and betting wallets across more than 100 countries, consumed through the Cardtonic app and dashboard. Partner
  name: Cardtonic Bill Payments
  slug: bill-payments
- baseURL: https://api.cardtonic.com/v1
  baseurl_source: declared
  description: The Auth API from Cardtonic — 6 operation(s) for auth.
  name: Cardtonic Auth API
  phrasing_intents:
  - id: postAuthSignupBusiness
    intent: Sign up a business user
    question: How do I sign up a new business user with Cardtonic?
  - id: patchAuthVerifyEmail
    intent: Verify a business user's email
    question: How do I confirm a business user's email address?
  - id: postAuthResendVerificationEmail
    intent: Resend a business user's email verification
    question: Can I resend the email verification link to a business user?
  - id: postAuthLoginBusiness
    intent: Log in a business user
    question: How do I log in a business user with their email and password?
  - id: postAuthForgotPassword
    intent: Request a password reset for a business user
    question: How do I reset a business user's password if they forgot it?
  - id: postAuthResetPassword
    intent: Reset a forgotten password
    question: How do I recover a user's account password with a one-time link?
  phrasing_ops: 6
  slug: cardtonic-auth-api
- baseURL: https://api.cardtonic.com/v1
  baseurl_source: declared
  description: The User API from Cardtonic — 8 operation(s) for user.
  name: Cardtonic User API
  phrasing_intents:
  - id: postUsersKycVerifyBvn
    intent: Add a BVN to a user
    question: How do I add a Bank Verification Number to a user?
  - id: postUsersEnable2fa
    intent: Enable two-factor authentication
    question: How do I turn on 2FA for my account?
  - id: postUsersGenerateKey
    intent: Generate an API key
    question: How do I generate an API key for my account?
  - id: getUsersShowApiKey
    intent: Show my API key
    question: What is my current API key?
  - id: postUsersDisable2fa
    intent: Disable two-factor authentication
    question: How do I turn off 2FA on my account?
  - id: patchUsersChangePassword
    intent: Change a user's password
    question: How do I change a user's password?
  - id: postUsersKycVerifyKyc
    intent: Verify KYC documents
    question: How do I verify a user's KYC documents?
  - id: putUsersUpload
    intent: Upload a file for a user
    question: How do I upload a file for a user?
  phrasing_ops: 8
  slug: cardtonic-user-api
artifact_total: 16
collections:
- collection_type: open
  name: API Collection
  slug: open-cardtonic
common:
- group: other
  href: https://artifacts.apis.io/cardtonic/overlays/cardtonic-business-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cardtonic-business-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cardtonic/mcp/cardtonic-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cardtonic-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cardtonic/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://cardtonic.com/
- group: other
  title: ''
  type: Developer
  url: https://cardtonic.com/developer
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cardtonic.com/developer
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cardtonic.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cardtonic.com
- group: other
  title: ''
  type: Dashboard
  url: https://dashboard.cardtonic.com/
- group: start
  title: ''
  type: Login
  url: https://dashboard.cardtonic.com/signin
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.cardtonic.com/signup
- group: company
  title: ''
  type: About
  url: https://thetonictech.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://cardtonic.com/read
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.cardtonic.com/en/
- group: operate
  title: ''
  type: Support
  url: https://help.cardtonic.com/en/
- group: operate
  title: ''
  type: Contact
  url: https://cardtonic.com/contact-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cardtonic.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cardtonic.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cardtonic.com/privacy
- group: other
  title: ''
  type: X
  url: https://x.com/cardtonic
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/thetonictech
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/cardtonic
- group: agent
  title: ''
  type: LlmsText
  url: https://cardtonic.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/cardtonic/llms/cardtonic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cardtonic-llms.txt
- group: design
  href: https://artifacts.apis.io/cardtonic/conformance/cardtonic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cardtonic-conformance.yml
- group: auth
  href: https://artifacts.apis.io/cardtonic/conformance/cardtonic-conformance.yml
  title: ''
  type: Compliance
  url: conformance/cardtonic-conformance.yml
- group: design
  href: https://artifacts.apis.io/cardtonic/lifecycle/cardtonic-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cardtonic-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/cardtonic/packages/cardtonic-packages.yml
  title: ''
  type: Packages
  url: packages/cardtonic-packages.yml
- group: commercial
  href: https://artifacts.apis.io/cardtonic/plans/cardtonic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cardtonic-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cardtonic/rate-limits/cardtonic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cardtonic-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/cardtonic/security/cardtonic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cardtonic-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/cardtonic/finops/cardtonic-finops.yml
  title: ''
  type: FinOps
  url: finops/cardtonic-finops.yml
- group: commercial
  href: https://artifacts.apis.io/cardtonic/terms/cardtonic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cardtonic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cardtonic/privacy/cardtonic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cardtonic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cardtonic/eligibility/cardtonic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cardtonic-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cardtonic/ai-preferences/cardtonic-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cardtonic-ai-preferences.yml
created: '2025-02-08'
description: Cardtonic is an Africa-focused fintech platform, operated by The Tonic Technologies, that lets users trade gift cards (sell unused cards for cash and buy over 14,000 local and international gift cards), issue virtual dollar cards, pay bills (airtime, data, electricity, TV, betting), purchase eSIMs in 140+ countries, and shop for gadgets through its Just Gadgets storefront. Cardtonic supports Naira and Cedi settlement for users in Nigeria and Ghana, carries a PCI DSS certification badge, and is registered with the Nigeria Data Protection Commission (NDPC) as a Data Controller of Major Importance under the Nigeria Data Protection Act 2023. For businesses, Cardtonic advertises a Gift Card Developer API (waitlist-only, no published contract) and separately publishes a real OpenAPI 3.0.1 contract for its Business API - business signup, login, 2FA, BVN and corporate KYC, and API-key issuance - through an Apidog-hosted documentation site at docs.cardtonic.com, against the base https://api.cardtonic.com/v1.
finops:
- has_sources: true
  method: generated
  name: Cardtonic Finops
  primary_unit: ''
  service_category: Fintech / Gift Cards
  slug: cardtonic-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cardtonic.png
layout: provider
mcp_servers:
- description: A CANDIDATE tool list derived from Cardtonic's published OpenAPI operations. Cardtonic ships no MCP server of any kind. Nothing below is offered by the provider; each entry inherits its input schema f
  name: Cardtonic MCP Server
  slug: cardtonic-mcp-yml
modified: '2026-09-05'
name: Cardtonic
nav: Providers
network: true
overview: 'Cardtonic publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Auth API, User API, and 3 more. Tagged areas include Africa, Bill Payments, eSIM, Finance, and Fintech.


  The Cardtonic catalog on APIs.io includes 1 Spectral governance ruleset.


  Cardtonic''s developer surface includes documentation, API reference, signup flow, engineering blog, support, and 31 more developer resources.'
plans:
- name: Cardtonic Plans Pricing
  plan_count: 1
  slug: cardtonic-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 1
  name: Cardtonic Rate Limits
  slug: cardtonic-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Cardtonic API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: cardtonic-rules
score:
  band: developing
  composite: 47.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 19.5
      score: 35.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.55
  coverage:
    artifact_dirs: 33
    catalog_earned: 52.5
    catalog_earned_first_party: 16.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 31.8
    contract_quality: 43.0
    developer_ergonomics: 48.3
    discoverability: 64.3
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - ghana
    - nigeria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 47.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 35.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cardtonic/cardtonic-2026-06-20T173956.png
security:
- kind: authentication
  name: Cardtonic Authentication
  slug: cardtonic-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Cardtonic Domain Security
  slug: cardtonic-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: cardtonic-account-security
  slug: cardtonic-account-security
  url: https://artifacts.apis.io/cardtonic/skills/cardtonic-account-security.md
- name: cardtonic-api-credentials
  slug: cardtonic-api-credentials
  url: https://artifacts.apis.io/cardtonic/skills/cardtonic-api-credentials.md
- name: cardtonic-business-onboarding
  slug: cardtonic-business-onboarding
  url: https://artifacts.apis.io/cardtonic/skills/cardtonic-business-onboarding.md
slug: cardtonic
tags:
- Africa
- Bill Payments
- eSIM
- Finance
- Fintech
- Gift Cards
- Ghana
- Nigeria
- Payments
- Virtual Dollar Cards
website: https://cardtonic.com/
---
