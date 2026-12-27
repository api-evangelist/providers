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
    agent_skills: false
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
    event_surface_described: verified
    idempotency: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.4
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Hosted Payment Pages (HPP) integration. The merchant's browser POSTs a URL-encoded request to the Gateway, which collects and processes the cardholder's payment details on a Cardstream-hosted page (li
  name: Cardstream Gateway - Hosted Integration
  slug: cardstream-gateway-hosted
- description: Server-to-server integration. The merchant collects payment details on its own secure server and sends a URL-encoded HTTP POST directly to the Gateway for processing, supporting sales, refunds, cancel
  name: Cardstream Gateway - Direct Integration
  slug: cardstream-gateway-direct
- description: An enhancement to the Direct Integration that submits multiple transactions in a single multipart/mixed HTTP POST. The Gateway queues the transactions and returns a batch reference number used to down
  name: Cardstream Gateway - Batch Integration
  slug: cardstream-gateway-batch
- description: A client-side library where only the individual input fields that collect sensitive cardholder data are hosted by the Gateway while the rest of the payment form is served by the merchant. On submissio
  name: Cardstream Hosted Payment Fields
  slug: cardstream-hosted-payment-fields
artifact_total: 7
asyncapis:
- description: ''
  name: Cardstream Webhooks
  slug: cardstream-webhooks
common:
- group: company
  title: ''
  type: Blog
  url: https://cardstream.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://cardstream.com/feed/
- group: auth
  href: https://artifacts.apis.io/cardstream/security/cardstream-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cardstream-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cardstream.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cardstream.com/developer/
- group: docs
  title: ''
  type: Documentation
  url: https://guides.gitbook.io/integrationguide/
- group: docs
  title: ''
  type: APIReference
  url: https://guides.gitbook.io/integrationguide/gateway-functionality/features/new-transactions/request-fields
- group: start
  title: ''
  type: GettingStarted
  url: https://guides.gitbook.io/integrationguide/getting-started/setting-up-your-integration
- group: auth
  title: ''
  type: Authentication
  url: https://guides.gitbook.io/integrationguide/getting-started/setting-up-your-integration/authentication
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cardstream
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cardstream.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.cardstream.com/hc/
- group: start
  title: ''
  type: Login
  url: https://mms.cardstream.com/
- group: company
  title: ''
  type: Blog
  url: https://cardstream.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cardstream.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cardstream
- group: build
  href: https://artifacts.apis.io/cardstream/packages/cardstream-packages.yml
  title: ''
  type: Packages
  url: packages/cardstream-packages.yml
- group: build
  href: https://artifacts.apis.io/cardstream/packages/cardstream-packages.yml
  title: ''
  type: SDKs
  url: packages/cardstream-packages.yml
- group: auth
  href: https://artifacts.apis.io/cardstream/authentication/cardstream-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cardstream-authentication.yml
- group: design
  href: https://artifacts.apis.io/cardstream/conventions/cardstream-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cardstream-conventions.yml
- group: design
  href: https://artifacts.apis.io/cardstream/conventions/cardstream-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cardstream-conventions.yml
- group: design
  href: https://artifacts.apis.io/cardstream/errors/cardstream-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cardstream-problem-types.yml
- group: build
  href: https://artifacts.apis.io/cardstream/errors/cardstream-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/cardstream-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/cardstream/conformance/cardstream-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cardstream-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://guides.gitbook.io/integrationguide/getting-started/introduction-to-our-gateway/security-and-compliance
- group: design
  href: https://artifacts.apis.io/cardstream/lifecycle/cardstream-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cardstream-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/cardstream/changelog/cardstream-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cardstream-changelog.yml
- group: start
  href: https://artifacts.apis.io/cardstream/sandbox/cardstream-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cardstream-sandbox.yml
- group: design
  href: https://artifacts.apis.io/cardstream/components/cardstream-components.yml
  title: ''
  type: Components
  url: components/cardstream-components.yml
- group: design
  href: https://artifacts.apis.io/cardstream/asyncapi/cardstream-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cardstream-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/cardstream/llms/cardstream-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cardstream-llms.txt
- group: other
  href: https://artifacts.apis.io/cardstream/privacy/cardstream-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cardstream-privacy-policy.yml
created: '2026-07-24'
description: Cardstream is an independent United Kingdom payment gateway providing a white-label payment platform that banks, PSPs, ISOs, acquirers and software companies resell under their own brand. It connects merchants to card schemes (Visa, Mastercard), digital wallets and 150+ Alternative Payment Methods from a single integration, with PCI DSS Level 1 processing, tokenisation, recurring billing, 3-D Secure 2 authentication, risk and fraud checking, and dynamic currency conversion. Its developer surface is a mature form-post gateway API exposed through three integration methods — Hosted (Hosted Payment Pages and Hosted Payment Fields), Direct (server-to-server), and Batch — documented in a public GitBook integration guide and supported by SDKs for PHP, Java, Node.js, Go, Ruby, C#, iOS and Android plus e-commerce modules. Requests are HTTP POST with application/x-www-form-urlencoded fields authenticated by merchantID plus optional password, HMAC message signing and IP allow-listing;
  the gateway does not publish a downloadable OpenAPI/Swagger definition or a JSON/REST surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-10-06'
name: Cardstream
nav: Providers
network: true
overview: 'Cardstream is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, United Kingdom, Payment Gateway, Payment Processing, and White Label.


  The Cardstream catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Cardstream''s developer surface includes engineering blog, documentation, API reference, getting-started guide, authentication, changelog, sandbox, and 25 more developer resources.'
random_paper: 22
score:
  band: developing
  composite: 46.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.55
      facet: regulatory
      mean: 19.5
      score: 29.8
      weight: 0.15
    base: 44.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.52
  coverage:
    artifact_dirs: 21
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 69.8
    discoverability: 78.6
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 46.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: psd2-sca
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cardstream/cardstream-2026-07-25T204520.png
security:
- kind: authentication
  name: Cardstream Authentication
  slug: cardstream-authentication
  summary_line: merchantID/password/message-signing/ip-allowlist · 4 schemes
- kind: domain-security
  name: Cardstream Domain Security
  slug: cardstream-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cardstream
tags:
- Payments
- United Kingdom
- Payment Gateway
- Payment Processing
- White Label
- Card Payments
- Acquiring
- Hosted Payment Pages
- Tokenization
- 3D Secure
- Alternative Payment Methods
- Subscription
website: https://cardstream.com/
---
