---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: K-Bag AB Agentic Access
  operation_count: 1
  slug: kbag-se-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: API for calculating transport prices for construction material delivery and waste pickup in Stockholm County.
  name: K-Bag Transport Calculator API
  slug: k-bag-transport-calculator-api
- baseURL: https://xahbnzmfwbkpvfemsvmk.supabase.co/functions/v1
  baseurl_source: declared
  description: The Calculate Delivery Price API from K-Bag AB — 1 operation(s) for calculate delivery price.
  name: K-Bag AB Calculate Delivery Price API
  slug: kbag-se-calculate-delivery-price-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/kbag-se/agentic-access/kbag-se-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kbag-se-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/kbag-se/rules/kbag-se-rules.yml
  title: ''
  type: Spectral
  url: rules/kbag-se-rules.yml
- group: design
  href: https://artifacts.apis.io/kbag-se/json-ld/kbag-se-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kbag-se-context.jsonld
- group: design
  href: https://artifacts.apis.io/kbag-se/vocabulary/kbag-se-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kbag-se-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kbag-se/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kbag-se/data-model/kbag-se-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kbag-se-data-model.yml
- group: design
  href: https://artifacts.apis.io/kbag-se/conformance/kbag-se-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kbag-se-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kbag-se/llms/kbag-se-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kbag-se-llms.txt
- group: other
  href: https://artifacts.apis.io/kbag-se/a2a/kbag-se-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/kbag-se-a2a.yml
- group: agent
  href: https://artifacts.apis.io/kbag-se/mcp/kbag-se-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kbag-se-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kbag-se/well-known/kbag-se-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kbag-se-well-known.yml
- group: other
  href: https://artifacts.apis.io/kbag-se/hosts/kbag-se-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kbag-se-hosts.yml
- group: other
  href: https://artifacts.apis.io/kbag-se/vendors/kbag-se-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kbag-se-vendors.yml
- group: auth
  href: https://artifacts.apis.io/kbag-se/security/kbag-se-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kbag-se-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kbag.se
- group: docs
  title: ''
  type: Documentation
  url: https://kbag.se/.well-known/openapi.yaml
- group: docs
  title: ''
  type: APIReference
  url: https://kbag.se/.well-known/openapi.yaml
- group: commercial
  title: ''
  type: Pricing
  url: https://kbag.se/sa-fungerar-priset
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kbag.se/villkor
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kbag.se/returpolicy
- group: operate
  title: ''
  type: Support
  url: https://kbag.se/kontakt
- group: start
  title: ''
  type: GettingStarted
  url: https://kbag.se/mcp
- group: company
  title: ''
  type: Blog
  url: https://kbag.se/blog
- group: start
  title: ''
  type: SignUp
  url: https://kbag.se/auth
coverage:
  checked: '2026-11-12'
  detail: OpenAPI spec is hosted on a supabase domain, not owned by K-Bag, so cannot be used.
  evidence:
  - status: 200
    url: https://kbag.se/.well-known/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: K-Bag AB provides bulk delivery of construction materials such as soil, gravel, sand, and demolition waste in 1 m³ bags across Stockholm. Customers can order bags, schedule waste pickup, and access pricing via an online portal. The service aims to reduce transport costs by 30‑70% and supports B2B clients with fast express delivery and API access for automation.
image: https://kbag.se/og-image.jpg
jsonld:
- class_count: 2
  name: Kbag Se Context
  property_count: 7
  slug: kbag-se-context
layout: provider
mcp_servers:
- description: Remote MCP server at xahbnzmfwbkpvfemsvmk.supabase.co.
  name: K-Bag AB MCP Server
  slug: kbag-se-mcp-yml
modified: '2026-11-12'
name: K-Bag AB
nav: Providers
network: true
overview: 'K-Bag AB publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Calculate Delivery Price API, and 1 more. Tagged areas include Company, Construction, Materials, Waste-Pickup, and Sweden.


  The K-Bag AB catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  K-Bag AB''s developer surface includes documentation, API reference, pricing, support, getting-started guide, engineering blog, signup flow, and 17 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: K-Bag AB API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: kbag-se-rules
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.04
  coverage:
    artifact_dirs: 21
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 57.0
    developer_ergonomics: 18.0
    discoverability: 66.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kbag-se/kbag-se-2026-12-08T222532.png
security:
- kind: domain-security
  name: K-Bag AB Domain Security
  slug: kbag-se-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: calculate-delivery-price
  slug: kbag-se-calculate-delivery-price
  url: https://artifacts.apis.io/kbag-se/skills/kbag-se-calculate-delivery-price.md
slug: kbag-se
tags:
- Company
- Construction
- Materials
- Waste-Pickup
- Sweden
website: https://kbag.se
---
