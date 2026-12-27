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
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 37.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Flexa Agentic Access
  operation_count: 8
  slug: flexa-agentic-access
  summary_line: 8 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.flexa.co
  baseurl_source: declared
  description: Assets encompass all the value that flows through the Flexa platform. In the Flexa API, both national currencies (“fiat“) and digital currencies (“crypto“ or “digital assets“) are returned together in
  name: Flexa Assets API
  slug: flexa-assets-api
- baseURL: https://api.flexa.co
  baseurl_source: declared
  description: Commerce intents offer a versatile way to process digital asset payments from your customers using any sales channel.
  name: Flexa Commerce Intents API
  slug: flexa-commerce-intents-api
- baseURL: https://api.flexa.co
  baseurl_source: declared
  description: Events are created when any of the core resources on the Flexa platform change in a meaningful way, such as when a commerce intent succeeds or a digital asset transaction is requested. Clients subscri
  name: Flexa Events API
  slug: flexa-events-api
- baseURL: https://api.flexa.co
  baseurl_source: declared
  description: Refunds are the only way by which a Flexa payment can be reversed. Refunds are always initiated by the recipient, and can be made for either a partial amount or the full value of the original payment.
  name: Flexa Refunds API
  slug: flexa-refunds-api
artifact_total: 16
asyncapis:
- description: ''
  name: Flexa Events Webhooks
  slug: flexa-events-webhooks
collections:
- collection_type: open
  name: Flexa Assets API
  slug: open-flexa-assets-api
- collection_type: open
  name: Flexa Assets Commerce Intents API
  slug: open-flexa-commerce-intents-api
- collection_type: open
  name: Flexa Assets Events API
  slug: open-flexa-events-api
- collection_type: open
  name: Flexa Assets Refunds API
  slug: open-flexa-refunds-api
common:
- group: other
  href: https://artifacts.apis.io/flexa/capabilities/flexa-capability-edges.yml
  title: Flexa Business Capability Map
  type: CapabilityMap
  url: capabilities/flexa-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://flexa.co/newsroom
- group: agent
  href: https://artifacts.apis.io/flexa/agentic-access/flexa-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flexa-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://flexa.co/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.flexa.co/introduction
- group: docs
  title: ''
  type: Documentation
  url: https://docs.flexa.co/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.flexa.co/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.flexa.co/payments/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.flexa.co/en/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flexa.co/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flexa.co/legal/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flexa
- group: agent
  href: https://artifacts.apis.io/flexa/llms/flexa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flexa-llms.txt
- group: build
  href: https://artifacts.apis.io/flexa/packages/flexa-packages.yml
  title: ''
  type: Packages
  url: packages/flexa-packages.yml
- group: build
  href: https://artifacts.apis.io/flexa/packages/flexa-packages.yml
  title: ''
  type: SDKs
  url: packages/flexa-packages.yml
- group: auth
  href: https://artifacts.apis.io/flexa/authentication/flexa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flexa-authentication.yml
- group: start
  href: https://artifacts.apis.io/flexa/sandbox/flexa-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/flexa-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/flexa/well-known/flexa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flexa-well-known.yml
- group: auth
  href: https://artifacts.apis.io/flexa/security/flexa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flexa-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/flexa/security/flexa-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/flexa-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://flexa.co/security/bug-bounty-program
- group: design
  href: https://artifacts.apis.io/flexa/errors/flexa-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flexa-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flexa/conventions/flexa-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flexa-conventions.yml
- group: design
  href: https://artifacts.apis.io/flexa/lifecycle/flexa-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/flexa-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/flexa/conformance/flexa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flexa-conformance.yml
- group: design
  href: https://artifacts.apis.io/flexa/data-model/flexa-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flexa-data-model.yml
- group: other
  href: https://artifacts.apis.io/flexa/overlays/flexa-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/flexa-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/flexa/mcp/flexa-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/flexa-mcp.yml
- group: design
  href: https://artifacts.apis.io/flexa/asyncapi/flexa-events-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/flexa-events-webhooks.yml
- group: design
  href: https://artifacts.apis.io/flexa/components/flexa-components.yml
  title: ''
  type: Components
  url: components/flexa-components.yml
- group: agent
  href: https://artifacts.apis.io/flexa/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/flexa/terms/flexa-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flexa-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flexa/privacy/flexa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flexa-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flexa/eligibility/flexa-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flexa-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/flexa/ai-preferences/flexa-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/flexa-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/flexa/data-license/flexa-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flexa-data-license.yml
created: '2026-07-17'
description: Flexa is a digital-currency payments network that lets businesses accept crypto and other digital assets from customers anywhere, with instant authorization, fraud-resistant settlement, and automatic conversion into a preferred payout currency so merchants avoid price volatility. The Flexa Payments API is built around the "commerce intent" resource, which represents any attempt to collect a digital-currency payment and tracks requested debits against actual credits; supporting resources include assets, refunds, events, links, brands, and flexcodes. Flexa ships prebuilt mobile UI Components for iOS, Android, and React Native, plus in-person (Point of Sale) and online acceptance options, and a production-grade test mode that uses a valueless ERC-20 "Credit" (CR) token. Flexa is backed by Pantera Capital and supports 99+ digital assets across Ethereum, Bitcoin, Lightning, Solana, and more.
image: https://framerusercontent.com/assets/GHzfAvG7SahlNocEC2Agsubvp0.png
layout: provider
modified: '2026-10-06'
name: Flexa
nav: Providers
network: true
overview: 'Flexa publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Assets API, Commerce Intents API, Events API, and 1 more. Tagged areas include Company, Cryptocurrency, Payments, Digital Currency, and Fintech.


  The Flexa catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Flexa''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, authentication, sandbox, and 29 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Flexa API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: flexa-rules
score:
  band: developing
  composite: 49.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 19.5
      score: 27.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.26
  coverage:
    artifact_dirs: 36
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 63.3
    developer_ergonomics: 71.5
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 49.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/flexa/flexa-2026-07-25T214746.png
security:
- kind: authentication
  name: Flexa Authentication
  slug: flexa-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Flexa Domain Security
  slug: flexa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Flexa Vulnerability Disclosure
  slug: flexa-vulnerability-disclosure
  summary_line: contact published
skill_count: 2
skills:
- name: Collect a digital-currency payment
  slug: flexa-collect-a-payment
  url: https://artifacts.apis.io/flexa/skills/flexa-collect-a-payment.md
- name: Refund a completed payment
  slug: flexa-refund-a-payment
  url: https://artifacts.apis.io/flexa/skills/flexa-refund-a-payment.md
slug: flexa
tags:
- Company
- Cryptocurrency
- Payments
- Digital Currency
- Fintech
- Blockchain
- Merchant Payments
- Web3
website: https://flexa.co/
---
