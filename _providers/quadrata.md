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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Server-side REST API for Quadrata Passport: login/access-token authentication, ECDSA-signed privacy data requests, on-chain AML wallet screening, and passport attribute queries. Distributed as the @qu'
  name: Quadrata Passport API
  slug: quadrata-passport-api
artifact_total: 4
asyncapis:
- description: ''
  name: Quadrata Webhooks
  slug: quadrata-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://quadrata.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.quadrata.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.quadrata.com/integration/introduction/introduction-to-quadrata
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.quadrata.com/integration/how-to-integrate/quadrata-sdk/get-started-quickly
- group: docs
  title: ''
  type: APIReference
  url: https://docs.quadrata.com/integration/how-to-integrate/quadrata-sdk/advanced/api-libraries/api-service-libraries
- group: start
  title: ''
  type: SignUp
  url: https://quadrata.com/onboard
- group: commercial
  title: ''
  type: TermsOfService
  url: https://quadrata.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quadrata.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://medium.com/quadrata-network
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/67QgzrymHW
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/QuadrataNetwork
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/quadrata-inc/
- group: start
  title: ''
  type: Sandbox
  url: https://sandbox.quadrata.com
- group: auth
  href: https://artifacts.apis.io/quadrata/authentication/quadrata-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quadrata-authentication.yml
- group: design
  href: https://artifacts.apis.io/quadrata/conventions/quadrata-conventions.yml
  title: ''
  type: Conventions
  url: conventions/quadrata-conventions.yml
- group: design
  href: https://artifacts.apis.io/quadrata/errors/quadrata-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/quadrata-error-codes.yml
- group: design
  href: https://artifacts.apis.io/quadrata/asyncapi/quadrata-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/quadrata-webhooks.yml
- group: design
  href: https://artifacts.apis.io/quadrata/data-model/quadrata-data-model.yml
  title: ''
  type: DataModel
  url: data-model/quadrata-data-model.yml
- group: build
  href: https://artifacts.apis.io/quadrata/packages/quadrata-packages.yml
  title: ''
  type: Packages
  url: packages/quadrata-packages.yml
- group: build
  href: https://artifacts.apis.io/quadrata/packages/quadrata-packages.yml
  title: ''
  type: SDKs
  url: packages/quadrata-packages.yml
- group: design
  href: https://artifacts.apis.io/quadrata/components/quadrata-components.yml
  title: ''
  type: Components
  url: components/quadrata-components.yml
- group: agent
  href: https://artifacts.apis.io/quadrata/mcp/quadrata-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/quadrata-mcp.yml
- group: design
  href: https://artifacts.apis.io/quadrata/lifecycle/quadrata-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/quadrata-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/quadrata/security/quadrata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quadrata-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/quadrata/llms/quadrata-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quadrata-llms.txt
- group: start
  href: https://artifacts.apis.io/quadrata/sandbox/quadrata-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/quadrata-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/quadrata/terms/quadrata-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/quadrata-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/quadrata/privacy/quadrata-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/quadrata-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/quadrata/eligibility/quadrata-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/quadrata-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/quadrata/ai-preferences/quadrata-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/quadrata-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/quadrata/data-license/quadrata-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/quadrata-data-license.yml
created: '2026-07-17'
description: Quadrata is a privacy-preserving on-chain identity network for Web3, issuing a non-transferable (soulbound) NFT "Passport" that binds verified identity, compliance and reputation attributes to a user wallet without storing personal data on-chain. Integrators use the Quadrata SDK and REST API to onboard users (KYC), businesses (KYB), and accredited/sophisticated investors, run AML risk and on-chain wallet screening, request consented privacy (PII) data, and query passport attributes on-chain via smart contracts or off-chain via API. Passport attributes include DID (sybil resistance), AML score, COUNTRY, IS_BUSINESS, INVESTOR_STATUS, and Cred Protocol credit score. Supported networks include Ethereum, Polygon, Arbitrum, Optimism, Avalanche, Evmos, and KAVA.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/quadrata.png
layout: provider
modified: '2026-07-20'
name: Quadrata
nav: Providers
network: true
overview: 'Quadrata is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, Identity, Digital Identity, and KYC.


  The Quadrata catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Quadrata''s developer surface includes documentation, getting-started guide, API reference, signup flow, engineering blog, support, sandbox, and 24 more developer resources.'
random_paper: 11
score:
  band: thin
  composite: 32.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.16
      facet: regulatory
      mean: 19.5
      score: 5.1
      weight: 0.15
    base: 34.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.77
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 69.8
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 32.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 5.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/quadrata/quadrata-2026-09-02T152551.png
security:
- kind: authentication
  name: Quadrata Authentication
  slug: quadrata-authentication
  summary_line: apiKey/http-basic/ecdsa-request-signature/jwt-access-token · 4 schemes
- kind: domain-security
  name: Quadrata Domain Security
  slug: quadrata-domain-security
  summary_line: TLSv1.3
slug: quadrata
tags:
- Company
- Web3
- Identity
- Digital Identity
- KYC
- KYB
- AML
- Compliance
- Wallet Screening
- Blockchain
- Decentralized Identity
website: https://quadrata.com
---
