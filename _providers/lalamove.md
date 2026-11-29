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
    agent_skills: derived
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.1
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: 'The Lalamove Delivery API (v3) is a REST API for on-demand and scheduled courier delivery. Partners request a quotation for a route of stops, place an order against that quotation, retrieve order and '
  name: Lalamove Delivery API
  slug: lalamove-delivery-api
artifact_total: 6
asyncapis:
- description: ''
  name: Lalamove Delivery Webhooks
  slug: lalamove-delivery-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/lalamove/mcp/lalamove-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/lalamove-mcp.yml
- group: company
  title: ''
  type: Website
  url: https://lalamove.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.lalamove.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.lalamove.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.lalamove.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.lalamove.com/
- group: start
  title: ''
  type: SignUp
  url: https://partnerportal.lalamove.com/
- group: operate
  title: ''
  type: Support
  url: mailto:partner.support@lalamove.com
- group: company
  title: ''
  type: Blog
  url: https://www.lalamove.com/en-hk/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lalamove
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lalamove.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lalamove.com/en-hk/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lalamove.com/en-hk/privacy-policy
- group: build
  href: https://artifacts.apis.io/lalamove/packages/lalamove-packages.yml
  title: ''
  type: Packages
  url: packages/lalamove-packages.yml
- group: build
  href: https://artifacts.apis.io/lalamove/packages/lalamove-packages.yml
  title: ''
  type: SDKs
  url: packages/lalamove-packages.yml
- group: auth
  href: https://artifacts.apis.io/lalamove/authentication/lalamove-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lalamove-authentication.yml
- group: design
  href: https://artifacts.apis.io/lalamove/conventions/lalamove-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lalamove-conventions.yml
- group: design
  href: https://artifacts.apis.io/lalamove/errors/lalamove-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lalamove-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lalamove/lifecycle/lalamove-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lalamove-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/lalamove/changelog/lalamove-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lalamove-changelog.yml
- group: start
  href: https://artifacts.apis.io/lalamove/sandbox/lalamove-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/lalamove-sandbox.yml
- group: design
  href: https://artifacts.apis.io/lalamove/conformance/lalamove-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lalamove-conformance.yml
- group: design
  href: https://artifacts.apis.io/lalamove/data-model/lalamove-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lalamove-data-model.yml
- group: design
  href: https://artifacts.apis.io/lalamove/asyncapi/lalamove-delivery-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/lalamove-delivery-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/lalamove/llms/lalamove-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lalamove-llms.txt
- group: agent
  href: https://artifacts.apis.io/lalamove/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/lalamove/security/lalamove-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lalamove-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/lalamove/terms/lalamove-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lalamove-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lalamove/privacy/lalamove-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lalamove-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lalamove/eligibility/lalamove-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lalamove-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lalamove/ai-preferences/lalamove-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lalamove-ai-preferences.yml
created: '2026-07-17'
description: Lalamove is a Hong Kong-founded on-demand logistics and same-day delivery platform operating across Asia and Latin America, matching businesses and consumers with a fleet of motorcycle, car, van and truck drivers. Its Delivery API (v3) lets partners programmatically request quotations, place and edit delivery orders, track assigned drivers in real time, add priority fees, and receive order lifecycle webhooks. The REST API is authenticated with HMAC SHA256 request signing, is segmented by market via a UN/LOCODE `Market` header, and is available in eleven markets including Hong Kong SAR, Singapore, Malaysia, Thailand, Philippines, Indonesia, Vietnam, Taiwan, Japan, Mexico and Brazil. Lalamove publishes a sandbox environment, a Node.js SDK, multi-language code examples, and a public status page.
image: https://avatars.githubusercontent.com/u/20277126?v=4
layout: provider
modified: '2026-07-19'
name: Lalamove
nav: Providers
network: true
overview: 'Lalamove is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, Logistics, Delivery, and Last Mile Delivery.


  The Lalamove catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Lalamove''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, engineering blog, authentication, and 24 more developer resources.'
random_paper: 17
score:
  band: developing
  composite: 44.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    base: 43.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.0
  coverage:
    artifact_dirs: 26
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 73.2
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 44.0
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lalamove/lalamove-2026-07-25T224438.png
security:
- kind: authentication
  name: Lalamove Authentication
  slug: lalamove-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Lalamove Domain Security
  slug: lalamove-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: lalamove-book-delivery
  slug: lalamove-book-delivery
- name: lalamove-track-delivery
  slug: lalamove-track-delivery
slug: lalamove
tags:
- Company
- Technology
- Logistics
- Delivery
- Last Mile Delivery
- Couriers
- Transportation
- On-Demand
- Fleet Management
- Shipping
website: https://lalamove.com
---
