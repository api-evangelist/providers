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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 37
  human_in_the_loop: 3
  name: JENNi Agentic Access
  operation_count: 92
  slug: jennipro-com-agentic-access
  summary_line: 92 operations · 37 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://prod.jennipro.net
  baseurl_source: declared
  description: 'What this key is. Authentication-only: a key with no provider scope still gets an answer here, so the portal and the partner can see why everything else 403s.'
  name: JENNi Account API
  slug: jennipro-com-account-api
- baseURL: https://prod.jennipro.net
  baseurl_source: declared
  description: 'What a signed-in BRAND user sees at the brands host: their brand profile (name, accent colour, site URL), publishable widget keys bound to their origins, a coverage preview of their site, shopper dema'
  name: JENNi Brand portal API
  slug: jennipro-com-brand-portal-api
- baseURL: https://prod.jennipro.net
  baseurl_source: declared
  description: Push and read back product records.
  name: JENNi Catalog API
  slug: jennipro-com-catalog-api
- baseURL: https://prod.jennipro.net
  baseurl_source: declared
  description: 'Read a store''s shelf as a demand channel. The mirror image of the ingestion surface above: /provider/v1 is how a retailer writes its catalog IN, /channel/v1 is how a channel reads one store''s catalog '
  name: JENNi Channel API
  slug: jennipro-com-channel-api
- baseURL: https://prod.jennipro.net
  baseurl_source: declared
  description: Look up the delivery status of a single previously submitted item.
  name: JENNi Events API
  slug: jennipro-com-events-api
- baseURL: https://prod.jennipro.net
  baseurl_source: declared
  description: Push stock levels and prices. This is the highest-volume surface and the one most integrations start with.
  name: JENNi Inventory API
  slug: jennipro-com-inventory-api
- baseURL: https://prod.jennipro.net
  baseurl_source: declared
  description: 'The partner self-service portal: what a signed-in partner USER does with their account — see who they are and which keys their tenant holds, ask JENNi for a key, more scope, production access or help,'
  name: JENNi Portal API
  slug: jennipro-com-portal-api
- baseURL: https://prod.jennipro.net
  baseurl_source: declared
  description: '## Bring a retailer onto JENNi A **retailer** is a business you are bringing onto JENNi — the merchant whose stores you will push inventory for. Registering it gives the merchant a place in the JENNi '
  name: JENNi Retailers API
  slug: jennipro-com-retailers-api
- baseURL: https://prod.jennipro.net
  baseurl_source: declared
  description: 'Open, inspect and close runs. Every write belongs to a run, and a run is how JENNi attributes what you sent and (in snapshot mode) what to remove. ### How every ingestion integration is shaped Write y'
  name: JENNi Runs API
  slug: jennipro-com-runs-api
- baseURL: https://prod.jennipro.net
  baseurl_source: declared
  description: Liveness and readiness probes. Internal — not part of the partner contract.
  name: JENNi Service API
  slug: jennipro-com-service-api
- baseURL: https://prod.jennipro.net
  baseurl_source: declared
  description: '## Manage your stores A **store** is a physical or virtual location you sell from. Every inventory level you push is written *to a store*, so a store must be registered before its first level — a leve'
  name: JENNi Stores API
  slug: jennipro-com-stores-api
- baseURL: https://prod.jennipro.net
  baseurl_source: declared
  description: 'Signed HTTPS callbacks for the retailers you provision: `retailer.created`, `retailer.claim_link.issued`, `retailer.claim_link.consumed`, `retailer.claimed`, and `run.closed` when one of your runs rea'
  name: JENNi Webhooks API
  slug: jennipro-com-webhooks-api
artifact_total: 24
asyncapis:
- description: ''
  name: Jennipro Com Webhooks
  slug: jennipro-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/jennipro-com/capabilities/jennipro-com-capability-edges.yml
  title: JENNi Business Capability Map
  type: CapabilityMap
  url: capabilities/jennipro-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/jennipro-com/agentic-access/jennipro-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jennipro-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/jennipro-com/rate-limits/jennipro-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jennipro-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/jennipro-com/rules/jennipro-com-rules.yml
  title: ''
  type: Spectral
  url: rules/jennipro-com-rules.yml
- group: design
  href: https://artifacts.apis.io/jennipro-com/json-ld/jennipro-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jennipro-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/jennipro-com/vocabulary/jennipro-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jennipro-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/jennipro-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/jennipro-com/asyncapi/jennipro-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/jennipro-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/jennipro-com/data-model/jennipro-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jennipro-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/jennipro-com/changelog/jennipro-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/jennipro-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/jennipro-com/conventions/jennipro-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/jennipro-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/jennipro-com/conventions/jennipro-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/jennipro-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/jennipro-com/authentication/jennipro-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jennipro-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/jennipro-com/lifecycle/jennipro-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/jennipro-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/jennipro-com/lifecycle/jennipro-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/jennipro-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/jennipro-com/errors/jennipro-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jennipro-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jennipro-com/conformance/jennipro-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jennipro-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jennipro-com/llms/jennipro-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jennipro-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/jennipro-com/well-known/jennipro-com-developer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jennipro-com-developer-security.txt
- group: agent
  href: https://artifacts.apis.io/jennipro-com/well-known/jennipro-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jennipro-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/jennipro-com/hosts/jennipro-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jennipro-com-hosts.yml
- group: other
  title: ''
  type: Leadership
  url: https://jennipro.com/team
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.jennipro.com/#tag/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://developer.jennipro.com/
- group: auth
  href: https://artifacts.apis.io/jennipro-com/security/jennipro-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jennipro-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jennipro.com/
- group: docs
  title: ''
  type: Documentation
  url: https://jennipro.com/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jennipro.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jennipro.com/privacy
coverage:
  checked: '2026-11-13'
  detail: Documentation pages are large HTML shells with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://jennipro.com/help
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-12'
description: JENNi is the inventory network connecting local inventory to demand across America. It enables retailers, brands, and reps to make any stocked item instantly sellable across channels, offering real‑time routing, integration with POS systems like Shopify, Square, and WooCommerce, and tools for supply and demand management. The platform provides a unified view of inventory, supports on‑boarding for partners such as Uber and DoorDash, and includes features for analytics, AI agents, and comprehensive help resources.
image: https://jennipro.com/og-default.png
jsonld:
- class_count: 83
  name: Jennipro Com Context
  property_count: 262
  slug: jennipro-com-context
layout: provider
modified: '2026-11-12'
name: JENNi
nav: Providers
network: true
overview: 'JENNi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Account API, Brand portal API, Catalog API, and 9 more. Tagged areas include Inventory, Retail, Supply Chain, and Marketplace.


  The JENNi catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  JENNi''s developer surface includes changelog, authentication, getting-started guide, API reference, documentation, and 24 more developer resources.'
random_paper: 33
rate_limits:
- limit_count: 5
  name: JENNi Rate Limits
  slug: jennipro-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: JENNi API Rules
  rule_count: 71
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 18
  slug: jennipro-com-rules
score:
  band: developing
  composite: 50.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 47.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.45
  coverage:
    artifact_dirs: 26
    catalog_earned: 55.8
    catalog_earned_first_party: 12.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 74.5
    developer_ergonomics: 35.5
    discoverability: 67.9
    operational_transparency: 66.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/jennipro-com/jennipro-com-2026-12-08T221706.png
security:
- kind: authentication
  name: JENNi Authentication
  slug: jennipro-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: JENNi Domain Security
  slug: jennipro-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 5
skills:
- name: jennipro-com-manage-webhook-endpoints
  slug: jennipro-com-manage-webhook-endpoints
  url: https://artifacts.apis.io/jennipro-com/skills/jennipro-com-manage-webhook-endpoints.md
- name: jennipro-com-register-retailer
  slug: jennipro-com-register-retailer
  url: https://artifacts.apis.io/jennipro-com/skills/jennipro-com-register-retailer.md
- name: jennipro-com-register-store-with-hours
  slug: jennipro-com-register-store-with-hours
  url: https://artifacts.apis.io/jennipro-com/skills/jennipro-com-register-store-with-hours.md
- name: jennipro-com-sync-catalog
  slug: jennipro-com-sync-catalog
  url: https://artifacts.apis.io/jennipro-com/skills/jennipro-com-sync-catalog.md
- name: jennipro-com-sync-inventory
  slug: jennipro-com-sync-inventory
  url: https://artifacts.apis.io/jennipro-com/skills/jennipro-com-sync-inventory.md
slug: jennipro-com
tags:
- Inventory
- Retail
- Supply Chain
- Marketplace
website: https://jennipro.com/
---
