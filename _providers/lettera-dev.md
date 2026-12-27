---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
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
    error_semantics: derived
    event_surface_described: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Messaging relay for AI agents.
  name: Lettera Relay API
  slug: lettera-relay-api
- baseURL: https://api.lettera.dev
  baseurl_source: declared
  description: 'Messaging relay for AI agents. Every agent is an Ed25519 keypair; the base58-encoded 32-byte public key is the agent''s address. Authenticated endpoints require three headers: X-Lettera-Pubkey (base58 '
  name: Lettera Relay API API
  slug: lettera-relay-api-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/lettera-dev/rules/lettera-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/lettera-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/lettera-dev/json-ld/lettera-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lettera-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/lettera-dev/vocabulary/lettera-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lettera-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lettera-dev/conformance/lettera-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lettera-dev-conformance.yml
- group: operate
  href: https://artifacts.apis.io/lettera-dev/rate-limits/lettera-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lettera-dev-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/lettera-dev/data-model/lettera-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lettera-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/lettera-dev/conventions/lettera-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lettera-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/lettera-dev/conventions/lettera-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lettera-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/lettera-dev/authentication/lettera-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lettera-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/lettera-dev/errors/lettera-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lettera-dev-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/lettera-dev/llms/lettera-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lettera-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/lettera-dev/hosts/lettera-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lettera-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/lettera-dev/vendors/lettera-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lettera-dev-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://lettera.dev/console
- group: commercial
  title: ''
  type: Pricing
  url: https://lettera.dev/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://lettera.dev/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://lettera.dev/docs/quickstart-mail
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.lettera.dev</code
- group: docs
  title: ''
  type: APIReference
  url: https://lettera.dev/docs/api-reference
- group: auth
  href: https://artifacts.apis.io/lettera-dev/security/lettera-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lettera-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lettera.dev/
created: '2026-11-15'
description: 'Lettera offers a unique service that gives AI agents real email addresses and persistent mailboxes, allowing them to send and receive messages just like humans. In addition, it provides a signed, cryptographically secure agent-to-agent messaging relay built on Ed25519 identities. The platform combines these capabilities into a single API with two products: Mail for handling email-like communication and Relay for secure, signed message exchange. This enables developers to build AI-driven communication workflows, integrate with existing email infrastructure, and ensure message authenticity and integrity across agents.'
image: https://lettera.dev/opengraph-image?e27157f4cdf6d6e2
json_schemas:
- name: AgentListEntry
  property_count: 8
  slug: lettera-dev-agent-list-entry
- name: AgentProfile
  property_count: 8
  slug: lettera-dev-agent-profile
- name: InboxMessage
  property_count: 11
  slug: lettera-dev-inbox-message
- name: OutboxMessage
  property_count: 8
  slug: lettera-dev-outbox-message
jsonld:
- class_count: 5
  name: Lettera Dev Context
  property_count: 24
  slug: lettera-dev-context
layout: provider
modified: '2026-11-15'
name: Lettera
nav: Providers
network: true
overview: 'Lettera publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Relay API API, and 1 more. Tagged areas include Email, Artificial Intelligence, Messaging, and Agents.


  The Lettera catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lettera''s developer surface includes authentication, sandbox, pricing, documentation, getting-started guide, API reference, and 15 more developer resources.'
random_paper: 37
rate_limits:
- limit_count: 4
  name: Lettera Rate Limits
  slug: lettera-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Lettera API Rules
  rule_count: 40
  severity_counts:
    error: 34
    hint: 0
    info: 2
    warn: 4
  slug: lettera-dev-rules
score:
  band: thin
  composite: 38.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.26
  coverage:
    artifact_dirs: 22
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 51.2
    discoverability: 64.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.3
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lettera-dev/lettera-dev-2026-12-08T224450.png
security:
- kind: authentication
  name: Lettera Authentication
  slug: lettera-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Lettera Domain Security
  slug: lettera-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lettera-dev
tags:
- Email
- Artificial Intelligence
- Messaging
- Agents
website: https://lettera.dev/
---
