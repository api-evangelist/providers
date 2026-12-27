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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Gembook Agentic Access
  operation_count: 12
  slug: gembook-xyz-agentic-access
  summary_line: 12 operations
api_count: 1
apis:
- baseURL: https://gembook.xyz/api
  baseurl_source: declared
  description: The assets API from Gembook — 3 operation(s) for assets.
  name: Gembook Assets API
  slug: gembook-xyz-assets-api
- baseURL: https://gembook.xyz/api
  baseurl_source: declared
  description: The market API from Gembook — 1 operation(s) for market.
  name: Gembook Market API
  slug: gembook-xyz-market-api
- baseURL: https://gembook.xyz/api
  baseurl_source: declared
  description: The meta API from Gembook — 5 operation(s) for meta.
  name: Gembook Meta API
  slug: gembook-xyz-meta-api
- baseURL: https://gembook.xyz/api
  baseurl_source: declared
  description: The sets API from Gembook — 1 operation(s) for sets.
  name: Gembook Sets API
  slug: gembook-xyz-sets-api
- baseURL: https://gembook.xyz/api
  baseurl_source: declared
  description: The webhooks API from Gembook — 2 operation(s) for webhooks.
  name: Gembook Webhooks API
  slug: gembook-xyz-webhooks-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/gembook-xyz/capabilities/gembook-xyz-capability-edges.yml
  title: Gembook Business Capability Map
  type: CapabilityMap
  url: capabilities/gembook-xyz-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gembook-xyz/agentic-access/gembook-xyz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gembook-xyz-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/gembook-xyz/rules/gembook-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/gembook-xyz-rules.yml
- group: design
  href: https://artifacts.apis.io/gembook-xyz/vocabulary/gembook-xyz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gembook-xyz-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gembook-xyz/errors/gembook-xyz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gembook-xyz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gembook-xyz/conformance/gembook-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gembook-xyz-conformance.yml
- group: other
  href: https://artifacts.apis.io/gembook-xyz/hosts/gembook-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gembook-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/gembook-xyz/vendors/gembook-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gembook-xyz-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gembook-xyz/authentication/gembook-xyz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gembook-xyz-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gembook-xyz/security/gembook-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gembook-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gembook.xyz/
created: '2026-11-09'
description: Gembook is the neutral pricing authority for PSA‑graded vintage Pokémon cards. It provides fair values derived from verified sales, live listing verdicts, and a published methodology. The platform offers a deal checker, pricing engine, and transparent audit trails for collectors and traders, helping them assess card worth and make informed purchasing decisions.
image: https://gembook.xyz/api/og/home
layout: provider
modified: '2026-11-09'
name: Gembook
nav: Providers
network: true
overview: 'Gembook publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Assets API, Market API, Meta API, and 2 more. Tagged areas include Pokemon, Pricing, Collectibles, and PSA.


  The Gembook catalog on APIs.io includes 1 Spectral governance ruleset.


  Gembook''s developer surface includes authentication and 10 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Gembook API Rules
  rule_count: 38
  severity_counts:
    error: 32
    hint: 0
    info: 5
    warn: 1
  slug: gembook-xyz-rules
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    base: 23.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.26
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 51.3
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 23.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Gembook Authentication
  slug: gembook-xyz-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Gembook Domain Security
  slug: gembook-xyz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gembook-xyz
tags:
- Pokemon
- Pricing
- Collectibles
- PSA
website: https://gembook.xyz/
---
