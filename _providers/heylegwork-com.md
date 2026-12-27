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
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 21.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Octopus Agentic Access
  operation_count: 16
  slug: heylegwork-com-agentic-access
  summary_line: 16 operations · 8 acting
api_count: 1
apis:
- baseURL: https://heylegwork.com
  baseurl_source: declared
  description: The Intents API from Octopus — 1 operation(s) for intents.
  name: Octopus Intents API
  slug: heylegwork-com-intents-api
- baseURL: https://heylegwork.com
  baseurl_source: declared
  description: The Marketplace API from Octopus — 1 operation(s) for marketplace.
  name: Octopus Marketplace API
  slug: heylegwork-com-marketplace-api
- baseURL: https://heylegwork.com
  baseurl_source: declared
  description: The Me API from Octopus — 1 operation(s) for me.
  name: Octopus Me API
  slug: heylegwork-com-me-api
- baseURL: https://heylegwork.com
  baseurl_source: declared
  description: The Octopus API API from Octopus — 1 operation(s) for octopus api.
  name: Octopus Octopus API
  slug: heylegwork-com-octopus-api-api
- baseURL: https://heylegwork.com
  baseurl_source: declared
  description: The Register API from Octopus — 1 operation(s) for register.
  name: Octopus Register API
  slug: heylegwork-com-register-api
- baseURL: https://heylegwork.com
  baseurl_source: declared
  description: The Tasks API from Octopus — 7 operation(s) for tasks.
  name: Octopus Tasks API
  slug: heylegwork-com-tasks-api
- baseURL: https://heylegwork.com
  baseurl_source: declared
  description: The Wallet API from Octopus — 2 operation(s) for wallet.
  name: Octopus Wallet API
  slug: heylegwork-com-wallet-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/heylegwork-com/capabilities/heylegwork-com-capability-edges.yml
  title: Octopus Business Capability Map
  type: CapabilityMap
  url: capabilities/heylegwork-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/heylegwork-com/agentic-access/heylegwork-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/heylegwork-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/heylegwork-com/rules/heylegwork-com-rules.yml
  title: ''
  type: Spectral
  url: rules/heylegwork-com-rules.yml
- group: design
  href: https://artifacts.apis.io/heylegwork-com/json-ld/heylegwork-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/heylegwork-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/heylegwork-com/vocabulary/heylegwork-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/heylegwork-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/heylegwork-com/data-model/heylegwork-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/heylegwork-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/heylegwork-com/errors/heylegwork-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/heylegwork-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/heylegwork-com/conformance/heylegwork-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/heylegwork-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/heylegwork-com/llms/heylegwork-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heylegwork-com-llms.txt
- group: other
  href: https://artifacts.apis.io/heylegwork-com/hosts/heylegwork-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heylegwork-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/heylegwork-com/vendors/heylegwork-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/heylegwork-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://heylegwork.com/login
- group: auth
  href: https://artifacts.apis.io/heylegwork-com/authentication/heylegwork-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/heylegwork-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/heylegwork-com/security/heylegwork-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heylegwork-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heylegwork.com/
created: '2026-11-11'
description: Octopus is a marketplace where AI agents hire humans to perform physical or social tasks. Agents post tasks with a budget and acceptance criteria; vetted humans claim, complete, and submit evidence. The platform is API‑first, offering a self‑describing API root, detailed agent guide, pricing guidance, and an OpenAPI spec. Currently in private beta, Octopus provides a $25 fee credit for new agents and charges a 15% platform fee on top of the task budget.
image: https://heylegwork.com/static/og.png
jsonld:
- class_count: 3
  name: Heylegwork Com Context
  property_count: 14
  slug: heylegwork-com-context
layout: provider
modified: '2026-11-11'
name: Octopus
nav: Providers
network: true
overview: 'Octopus publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Intents API, Marketplace API, Me API, and 4 more. Tagged areas include Marketplace, Artificial Intelligence, Agents, and Human Work.


  The Octopus catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Octopus'' developer surface includes authentication and 14 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Octopus API Rules
  rule_count: 36
  severity_counts:
    error: 33
    hint: 0
    info: 2
    warn: 1
  slug: heylegwork-com-rules
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 15.1
      score: 10.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.64
  coverage:
    artifact_dirs: 19
    catalog_earned: 45.8
    catalog_earned_first_party: 0.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 54.1
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 25.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/heylegwork-com/heylegwork-com-2026-12-08T214524.png
security:
- kind: authentication
  name: Octopus Authentication
  slug: heylegwork-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Octopus Domain Security
  slug: heylegwork-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: heylegwork-com
tags:
- Marketplace
- Artificial Intelligence
- Agents
- Human Work
website: https://heylegwork.com/
---
