---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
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
  score: 31.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Signal Band Agentic Access
  operation_count: 16
  slug: signalband-net-agentic-access
  summary_line: 16 operations · 6 acting
api_count: 2
apis:
- baseURL: https://signalband.net
  baseurl_source: declared
  description: The Account API from Signal Band — 2 operation(s) for account.
  name: Signal Band Account API
  slug: signalband-net-account-api
- baseURL: https://signalband.net
  baseurl_source: declared
  description: The Checkout API from Signal Band — 2 operation(s) for checkout.
  name: Signal Band Checkout API
  slug: signalband-net-checkout-api
- baseURL: https://signalband.net
  baseurl_source: declared
  description: The Engines API from Signal Band — 11 operation(s) for engines.
  name: Signal Band Engines API
  slug: signalband-net-engines-api
- baseURL: https://signalband.net
  baseurl_source: declared
  description: The Offers API from Signal Band — 1 operation(s) for offers.
  name: Signal Band Offers API
  slug: signalband-net-offers-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/signalband-net/agentic-access/signalband-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/signalband-net-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/signalband-net/plans/signalband-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/signalband-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/signalband-net/rules/signalband-net-rules.yml
  title: ''
  type: Spectral
  url: rules/signalband-net-rules.yml
- group: design
  href: https://artifacts.apis.io/signalband-net/json-ld/signalband-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/signalband-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/signalband-net/vocabulary/signalband-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/signalband-net-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/signalband-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/signalband-net/data-model/signalband-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/signalband-net-data-model.yml
- group: design
  href: https://artifacts.apis.io/signalband-net/errors/signalband-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/signalband-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/signalband-net/conformance/signalband-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/signalband-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/signalband-net/llms/signalband-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/signalband-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/signalband-net/mcp/signalband-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/signalband-net-mcp.yml
- group: other
  href: https://artifacts.apis.io/signalband-net/hosts/signalband-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/signalband-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/signalband-net/vendors/signalband-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/signalband-net-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://signalband.net/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://signalband.net/developers
- group: auth
  href: https://artifacts.apis.io/signalband-net/authentication/signalband-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/signalband-net-authentication.yml
- group: auth
  href: https://artifacts.apis.io/signalband-net/security/signalband-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signalband-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://signalband.net/
- group: docs
  title: ''
  type: Documentation
  url: https://signalband.net/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://signalband.net/openapi.json
- group: operate
  title: ''
  type: Support
  url: https://signalband.net/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://signalband.net/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://signalband.net/licence
created: '2026-11-24'
description: Signal Band provides decision intelligence tools for businesses, offering dashboards and REST APIs that help organizations assess cyber risk, identity programs, portfolio governance, and technology debt. Based in Sydney, Australia, the company delivers data‑driven insights through paid engines and free soundcheck tools, targeting startups and enterprise teams.
json_schemas:
- name: RunResult
  property_count: 4
  slug: signalband-net-run-result
jsonld:
- class_count: 2
  name: Signalband Net Context
  property_count: 5
  slug: signalband-net-context
layout: provider
mcp_servers:
- description: Remote MCP server at signalband.net.
  name: Signal Band MCP Server
  slug: signalband-net-mcp-yml
modified: '2026-11-24'
name: Signal Band
nav: Providers
network: true
overview: 'Signal Band publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Checkout API, Engines API, and 1 more. Tagged areas include Decision Intelligence, Software-as-a-Service, Cybersecurity, Data Analytics, and Australia.


  The Signal Band catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Signal Band''s developer surface includes pricing, authentication, documentation, API reference, support, and 18 more developer resources.'
plans:
- name: Signal Band Plans Pricing
  plan_count: 3
  slug: signalband-net-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Signal Band API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: signalband-net-rules
score:
  band: developing
  composite: 45.2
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
    base: 45.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.25
  coverage:
    artifact_dirs: 21
    catalog_earned: 63.2
    catalog_earned_first_party: 12.0
    catalog_gap: 51.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 66.0
    developer_ergonomics: 43.6
    discoverability: 71.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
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
  name: Signal Band Authentication
  slug: signalband-net-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Signal Band Domain Security
  slug: signalband-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: signalband-net-run-agent-soundcheck
  slug: signalband-net-run-agent-soundcheck
  url: https://artifacts.apis.io/signalband-net/skills/signalband-net-run-agent-soundcheck.md
slug: signalband-net
tags:
- Decision Intelligence
- Software-as-a-Service
- Cybersecurity
- Data Analytics
- Australia
website: https://signalband.net/
---
