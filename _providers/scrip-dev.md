---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    idempotency: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 61
  human_in_the_loop: 0
  name: Scrip Agentic Access
  operation_count: 133
  slug: scrip-dev-agentic-access
  summary_line: 133 operations · 61 acting
api_count: 1
apis:
- baseURL: https://api.scrip.dev
  baseurl_source: declared
  description: Define and manage units of value (points, cashback, credits).
  name: Scrip Assets API
  slug: scrip-dev-assets-api
- baseURL: https://api.scrip.dev
  baseurl_source: declared
  description: Schedule recurring, one-time, or participant-state-triggered events.
  name: Scrip Automations API
  slug: scrip-dev-automations-api
- baseURL: https://api.scrip.dev
  baseurl_source: declared
  description: Ingest, inspect, retry, and reverse user events.
  name: Scrip Events API
  slug: scrip-dev-events-api
- baseURL: https://api.scrip.dev
  baseurl_source: declared
  description: Group programs and other folders inside your organization.
  name: Scrip Folders API
  slug: scrip-dev-folders-api
- baseURL: https://api.scrip.dev
  baseurl_source: declared
  description: Inspect the gift-card provider accounts that fulfill redemptions, and the products each one offers.
  name: Scrip Fulfillment Accounts API
  slug: scrip-dev-fulfillment-accounts-api
- baseURL: https://api.scrip.dev
  baseurl_source: declared
  description: Manage participant groups with shared balances and state.
  name: Scrip Groups API
  slug: scrip-dev-groups-api
- baseURL: https://api.scrip.dev
  baseurl_source: declared
  description: Inspect double-entry ledger records for auditing and reconciliation.
  name: Scrip Journal Entries API
  slug: scrip-dev-journal-entries-api
- baseURL: https://api.scrip.dev
  baseurl_source: declared
  description: Manage participants, balances, state, and transaction history.
  name: Scrip Participants API
  slug: scrip-dev-participants-api
- baseURL: https://api.scrip.dev
  baseurl_source: declared
  description: Create and manage rewards programs and program wallets.
  name: Scrip Programs API
  slug: scrip-dev-programs-api
- baseURL: https://api.scrip.dev
  baseurl_source: declared
  description: Redeem participant balances for catalog items, gift cards, or custom amounts.
  name: Scrip Redemptions API
  slug: scrip-dev-redemptions-api
- baseURL: https://api.scrip.dev
  baseurl_source: declared
  description: Liability, rollforward, attribution, expiration, activity, and fulfillment cost reports.
  name: Scrip Reporting API
  slug: scrip-dev-reporting-api
- baseURL: https://api.scrip.dev
  baseurl_source: declared
  description: Connect a program to a fulfillment account so its catalog backs rewards, and choose which products the program offers.
  name: Scrip Reward Sources API
  slug: scrip-dev-reward-sources-api
- baseURL: https://api.scrip.dev
  baseurl_source: declared
  description: Manage items in a program's rewards catalog.
  name: Scrip Rewards API
  slug: scrip-dev-rewards-api
- baseURL: https://api.scrip.dev
  baseurl_source: declared
  description: Create, validate, simulate, and version earn rules.
  name: Scrip Rules API
  slug: scrip-dev-rules-api
- baseURL: https://api.scrip.dev
  baseurl_source: declared
  description: Configure ranked tier tracks, qualification criteria, and downgrade policies.
  name: Scrip Tiers API
  slug: scrip-dev-tiers-api
- baseURL: https://api.scrip.dev
  baseurl_source: declared
  description: Transfer balances between participants and groups.
  name: Scrip Transfers API
  slug: scrip-dev-transfers-api
- baseURL: https://api.scrip.dev
  baseurl_source: declared
  description: Events Scrip sends to your webhook endpoints. Each key under `webhooks` is an event type, and its request body is the delivery.
  name: Scrip Webhook events API
  slug: scrip-dev-webhook-events-api
- baseURL: https://api.scrip.dev
  baseurl_source: declared
  description: Manage webhook endpoints and delivery logs. Webhooks notify your application of real-time events via HTTP POST with HMAC-SHA256 signatures.
  name: Scrip Webhooks API
  slug: scrip-dev-webhooks-api
- baseURL: https://api.scrip.dev
  baseurl_source: declared
  description: Group a program's rules into ordered sets, and reorder the sets and the rules inside them.
  name: Scrip Rulesets API
  slug: scrip-dev-rulesets-api
artifact_total: 37
asyncapis:
- description: ''
  name: Scrip Dev Webhooks
  slug: scrip-dev-webhooks
common:
- group: other
  href: https://artifacts.apis.io/scrip-dev/capabilities/scrip-dev-capability-edges.yml
  title: Scrip Business Capability Map
  type: CapabilityMap
  url: capabilities/scrip-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/scrip-dev/agentic-access/scrip-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scrip-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/scrip-dev/plans/scrip-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scrip-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/scrip-dev/rules/scrip-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/scrip-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/scrip-dev/json-ld/scrip-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scrip-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/scrip-dev/vocabulary/scrip-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scrip-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/scrip-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/scrip-dev/asyncapi/scrip-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/scrip-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/scrip-dev/data-model/scrip-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scrip-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/scrip-dev/conventions/scrip-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/scrip-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/scrip-dev/conventions/scrip-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/scrip-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/scrip-dev/authentication/scrip-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scrip-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/scrip-dev/errors/scrip-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scrip-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scrip-dev/conformance/scrip-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scrip-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scrip-dev/llms/scrip-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scrip-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/scrip-dev/a2a/scrip-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/scrip-dev-a2a.yml
- group: other
  href: https://artifacts.apis.io/scrip-dev/hosts/scrip-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scrip-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/scrip-dev/vendors/scrip-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scrip-dev-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.scrip.dev`
- group: auth
  href: https://artifacts.apis.io/scrip-dev/security/scrip-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scrip-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scrip.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.scrip.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.scrip.dev/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.scrip.dev/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://scrip.dev/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scrip.dev/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scrip.dev/terms
- group: start
  title: ''
  type: SignUp
  url: https://app.scrip.dev/login
created: '2026-11-23'
description: Scrip provides an operating system for rewards and loyalty programs, handling ledgers, rules, and redemptions so teams can focus on program design rather than accounting. It supports points, cards, marketplaces, subscriptions, and AI products, offering robust reconciliation for events, refunds, and chargebacks. The platform aims to simplify prototyping while ensuring accurate, scalable reward infrastructure for businesses.
image: https://scrip.dev/og-image.png
json_schemas:
- name: AutomationResponse
  property_count: 32
  slug: scrip-dev-automation-response
- name: EventDetailResponse
  property_count: 22
  slug: scrip-dev-event-detail-response
- name: EventImpactResponse
  property_count: 24
  slug: scrip-dev-event-impact-response
- name: ParticipantDetailResponse
  property_count: 20
  slug: scrip-dev-participant-detail-response
- name: RedemptionResponse
  property_count: 29
  slug: scrip-dev-redemption-response
- name: RewardResponse
  property_count: 30
  slug: scrip-dev-reward-response
jsonld:
- class_count: 120
  name: Scrip Dev Context
  property_count: 344
  slug: scrip-dev-context
layout: provider
modified: '2026-11-23'
name: Scrip
nav: Providers
network: true
overview: 'Scrip publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Assets API, Automations API, Events API, and 16 more. Tagged areas include Rewards, Loyalty, Fintech, and Platform.


  The Scrip catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Scrip''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 22 more developer resources.'
plans:
- name: Scrip Plans Pricing
  plan_count: 2
  slug: scrip-dev-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 116
  extends:
  - spectral:oas
  name: Scrip API Rules
  rule_count: 75
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 12
  slug: scrip-dev-rules
score:
  band: developing
  composite: 49.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.36
  coverage:
    artifact_dirs: 26
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 78.2
    developer_ergonomics: 45.9
    discoverability: 64.3
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Scrip Authentication
  slug: scrip-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Scrip Domain Security
  slug: scrip-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: scrip-dev-create-and-fund-program
  slug: scrip-dev-create-and-fund-program
  url: https://artifacts.apis.io/scrip-dev/skills/scrip-dev-create-and-fund-program.md
- name: scrip-dev-create-and-retrieve-participant
  slug: scrip-dev-create-and-retrieve-participant
  url: https://artifacts.apis.io/scrip-dev/skills/scrip-dev-create-and-retrieve-participant.md
- name: scrip-dev-manage-webhook-endpoint
  slug: scrip-dev-manage-webhook-endpoint
  url: https://artifacts.apis.io/scrip-dev/skills/scrip-dev-manage-webhook-endpoint.md
- name: scrip-dev-redeem-amount-and-complete
  slug: scrip-dev-redeem-amount-and-complete
  url: https://artifacts.apis.io/scrip-dev/skills/scrip-dev-redeem-amount-and-complete.md
- name: scrip-dev-reward-creation
  slug: scrip-dev-reward-creation
  url: https://artifacts.apis.io/scrip-dev/skills/scrip-dev-reward-creation.md
slug: scrip-dev
tags:
- Rewards
- Loyalty
- Fintech
- Platform
website: https://scrip.dev/
---
