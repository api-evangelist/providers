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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
  score: 26.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'On-demand last-mile delivery: generate binding shipment promises (price + ETA), create deliveries, calculate venueless delivery fees, cancel before courier acceptance, retrieve handshake PINs, and rec'
  name: Wolt Drive API
  slug: wolt-drive-api
- description: 'Receive and fulfill consumer marketplace orders in a POS/in-store system: accept, reject, mark ready, mark delivered, refund items or basket, and handle preorders and group orders.'
  name: Wolt Order / Marketplace API
  slug: wolt-order-marketplace-api
artifact_total: 9
asyncapis:
- description: ''
  name: Wolt Webhooks
  slug: wolt-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://wolt.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.wolt.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.wolt.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developer.wolt.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.wolt.com/docs/getting-started/restaurant
- group: operate
  title: ''
  type: Support
  url: https://developer.wolt.com/docs/faq
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/woltapp
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.wolt.com/docs/changelog
- group: operate
  href: https://artifacts.apis.io/wolt/changelog/wolt-changelog.yml
  title: Wolt changelog (captured)
  type: ChangeLog
  url: changelog/wolt-changelog.yml
- group: auth
  href: https://artifacts.apis.io/wolt/authentication/wolt-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wolt-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wolt/scopes/wolt-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/wolt-scopes.yml
- group: design
  href: https://artifacts.apis.io/wolt/errors/wolt-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wolt-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wolt/conventions/wolt-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wolt-conventions.yml
- group: design
  href: https://artifacts.apis.io/wolt/conventions/wolt-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/wolt-conventions.yml
- group: design
  href: https://artifacts.apis.io/wolt/lifecycle/wolt-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wolt-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wolt/asyncapi/wolt-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/wolt-webhooks.yml
- group: start
  href: https://artifacts.apis.io/wolt/sandbox/wolt-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/wolt-sandbox.yml
- group: design
  href: https://artifacts.apis.io/wolt/data-model/wolt-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wolt-data-model.yml
- group: design
  href: https://artifacts.apis.io/wolt/conformance/wolt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wolt-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wolt/mcp/wolt-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/wolt-mcp.yml
- group: agent
  href: https://artifacts.apis.io/wolt/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/wolt/well-known/wolt-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wolt-well-known.yml
- group: auth
  href: https://artifacts.apis.io/wolt/well-known/wolt-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wolt-security.txt
- group: auth
  href: https://artifacts.apis.io/wolt/security/wolt-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wolt-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://app.intigriti.com/programs/wolt/wolt
- group: auth
  href: https://artifacts.apis.io/wolt/security/wolt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wolt-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/wolt/llms/wolt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wolt-llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/woltapp/browserbug
created: '2026-07-17'
description: 'Wolt is a marketplace and last-mile delivery platform (part of DoorDash) operating across Europe and beyond. Its developer surface exposes two production APIs: the Order / Marketplace API, which delivers consumer orders into a merchant POS or in-store system and drives them through accept, ready, and delivered states with refunds and group-order support; and the Wolt Drive API, which provides on-demand last-mile delivery via shipment promises, delivery creation, courier tracking, and webhooks. Authentication is OAuth 2.0 issuing one-hour bearer JWTs (Wolt Drive uses a Merchant Key bearer token), with HMAC-SHA256 / HS256-JWT signed webhooks for order and delivery lifecycle events.'
image: https://wolt.com/favicon.ico
layout: provider
modified: '2026-07-21'
name: Wolt
nav: Providers
network: true
overview: 'Wolt is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Food Delivery, Last Mile Delivery, and Logistics.


  The Wolt catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Wolt''s developer surface includes documentation, API reference, getting-started guide, support, changelog, authentication, sandbox, and 21 more developer resources.'
random_paper: 14
scopes:
- name: Wolt Scopes
  scope_count: 1
  slug: wolt-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: thin
  composite: 37.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    base: 35.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.76
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 62.2
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 37.8
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wolt/wolt-2026-09-02T170901.png
security:
- kind: authentication
  name: Wolt Authentication
  slug: wolt-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Wolt Domain Security
  slug: wolt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Wolt Vulnerability Disclosure
  slug: wolt-vulnerability-disclosure
  summary_line: Intigriti · security.txt · contact published
skill_count: 2
skills:
- name: Create a Wolt Drive delivery
  slug: wolt-create-drive-delivery
  url: https://artifacts.apis.io/wolt/skills/wolt-create-drive-delivery.md
- name: Fulfill a Wolt Marketplace order
  slug: wolt-fulfill-marketplace-order
  url: https://artifacts.apis.io/wolt/skills/wolt-fulfill-marketplace-order.md
slug: wolt
tags:
- Company
- Marketplace
- Food Delivery
- Last Mile Delivery
- Logistics
- Webhook
- OAuth
- Point-of-Sale
- Restaurant
- Delivery
- Authentication
website: https://wolt.com
---
