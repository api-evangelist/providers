---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.5
  scored_at: '2026-12-26'
api_count: 1
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/homemaster-co/plans/homemaster-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/homemaster-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/homemaster-co/rules/homemaster-co-rules.yml
  title: ''
  type: Spectral
  url: rules/homemaster-co-rules.yml
- group: design
  href: https://artifacts.apis.io/homemaster-co/json-ld/homemaster-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/homemaster-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/homemaster-co/vocabulary/homemaster-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/homemaster-co-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/homemaster-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/homemaster-co/data-model/homemaster-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/homemaster-co-data-model.yml
- group: design
  href: https://artifacts.apis.io/homemaster-co/conventions/homemaster-co-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/homemaster-co-conventions.yml
- group: design
  href: https://artifacts.apis.io/homemaster-co/conventions/homemaster-co-conventions.yml
  title: ''
  type: Conventions
  url: conventions/homemaster-co-conventions.yml
- group: design
  href: https://artifacts.apis.io/homemaster-co/errors/homemaster-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/homemaster-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/homemaster-co/conformance/homemaster-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/homemaster-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/homemaster-co/llms/homemaster-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/homemaster-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/homemaster-co/mcp/homemaster-co-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/homemaster-co-mcp.yml
- group: other
  href: https://artifacts.apis.io/homemaster-co/hosts/homemaster-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/homemaster-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/homemaster-co/vendors/homemaster-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/homemaster-co-vendors.yml
- group: auth
  href: https://artifacts.apis.io/homemaster-co/security/homemaster-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/homemaster-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://homemaster.co/
- group: docs
  title: ''
  type: Documentation
  url: https://homemaster.co/mcp/docs
- group: docs
  title: ''
  type: APIReference
  url: https://homemaster.co/api/v1/
- group: company
  title: ''
  type: Blog
  url: https://homemaster.co/blog
- group: operate
  title: ''
  type: Support
  url: https://homemaster.co/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://homemaster.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://homemaster.co/privacy
coverage:
  checked: '2026-11-11'
  detail: Provider's website serves HTML pages for OpenAPI endpoints but no machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://homemaster.co/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: HomeMaster provides on-demand home cleaning, air conditioning servicing, and family care services in Singapore via a WhatsApp assistant. Customers can book services at direct provider rates, with GST included and no weekend surcharge, backed by a legally registered company Homemaster Technologies Pte Ltd.
image: https://homemaster.co/images/website/social-home-hero.png
jsonld:
- class_count: 18
  name: Homemaster Co Context
  property_count: 97
  slug: homemaster-co-context
layout: provider
mcp_servers:
- description: Remote MCP server at homemaster.co.
  name: HomeMaster MCP Server
  slug: homemaster-co-mcp-yml
modified: '2026-11-11'
name: HomeMaster
nav: Providers
network: true
overview: 'HomeMaster publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Home Services, Singapore, Cleaning, Air Conditioning, and WhatsApp.


  The HomeMaster catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HomeMaster''s developer surface includes documentation, API reference, engineering blog, support, and 18 more developer resources.'
plans:
- name: HomeMaster Plans Pricing
  plan_count: 6
  slug: homemaster-co-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: HomeMaster API Rules
  rule_count: 61
  severity_counts:
    error: 57
    hint: 0
    info: 3
    warn: 1
  slug: homemaster-co-rules
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 23.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.64
  coverage:
    artifact_dirs: 22
    catalog_earned: 55.8
    catalog_earned_first_party: 12.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 17.5
    developer_ergonomics: 16.9
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.6
  provenance:
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/homemaster-co/homemaster-co-2026-12-08T214905.png
security:
- kind: domain-security
  name: HomeMaster Domain Security
  slug: homemaster-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: homemaster-co-booking-request-workflow
  slug: homemaster-co-booking-request-workflow
  url: https://artifacts.apis.io/homemaster-co/skills/homemaster-co-booking-request-workflow.md
- name: homemaster-co-bookings-create-and-check
  slug: homemaster-co-bookings-create-and-check
  url: https://artifacts.apis.io/homemaster-co/skills/homemaster-co-bookings-create-and-check.md
slug: homemaster-co
tags:
- Home Services
- Singapore
- Cleaning
- Air Conditioning
- WhatsApp
website: https://homemaster.co/
---
