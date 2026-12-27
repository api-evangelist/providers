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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
  score: 3.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Well Prepped Life Agentic Access
  operation_count: 2
  slug: wellpreppedlife-com-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- description: Well Prepped Life Booking API
  name: Booking
  slug: booking
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/wellpreppedlife-com/agentic-access/wellpreppedlife-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wellpreppedlife-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/wellpreppedlife-com/plans/wellpreppedlife-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wellpreppedlife-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/wellpreppedlife-com/rules/wellpreppedlife-com-rules.yml
  title: ''
  type: Spectral
  url: rules/wellpreppedlife-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/wellpreppedlife-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wellpreppedlife-com/errors/wellpreppedlife-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wellpreppedlife-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wellpreppedlife-com/conformance/wellpreppedlife-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wellpreppedlife-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wellpreppedlife-com/llms/wellpreppedlife-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wellpreppedlife-com-llms.txt
- group: build
  href: https://artifacts.apis.io/wellpreppedlife-com/mcp/wellpreppedlife-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/wellpreppedlife-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/wellpreppedlife-com/mcp/wellpreppedlife-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wellpreppedlife-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/wellpreppedlife-com/hosts/wellpreppedlife-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wellpreppedlife-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/wellpreppedlife-com/vendors/wellpreppedlife-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wellpreppedlife-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://wellpreppedlife.com/guides
- group: docs
  title: ''
  type: APIReference
  url: https://wellpreppedlife.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/wellpreppedlife-com/security/wellpreppedlife-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wellpreppedlife-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wellpreppedlife.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://wellpreppedlife.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wellpreppedlife.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wellpreppedlife.com/privacy
created: '2026-11-28'
description: Well Prepped Life provides chef‑prepared, fresh meal delivery services in the San Francisco Bay Area, catering to families, seniors, and individuals with specific dietary needs. Customers choose from tiered plans—Foundation, Coordinated, and Personal Chef—each offering weekly meals, delivery, and personalized menu options. The service emphasizes organic ingredients, customizable portions, and transparent pricing, aiming to simplify healthy eating for busy households and those requiring medical‑diet planning.
image: https://wellpreppedlife.com/opengraph-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at wellpreppedlife.com.
  name: Well Prepped Life MCP Server
  slug: wellpreppedlife-com-mcp-yml
modified: '2026-11-28'
name: Well Prepped Life
nav: Providers
network: true
overview: 'Well Prepped Life is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Meal Delivery, Health, Senior Care, Bay Area, and Chef Prepared.


  The Well Prepped Life catalog on APIs.io includes 1 Spectral governance ruleset.


  Well Prepped Life''s developer surface includes documentation, API reference, pricing, and 15 more developer resources.'
plans:
- name: Well Prepped Life Plans Pricing
  plan_count: 2
  slug: wellpreppedlife-com-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Well Prepped Life API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: wellpreppedlife-com-rules
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 12.1
      score: 10.6
      weight: 0.15
    base: 23.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.21
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 0.0
    developer_ergonomics: 18.0
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.2
  provenance:
    agentic_access: derived
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Well Prepped Life Domain Security
  slug: wellpreppedlife-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: wellpreppedlife-com-booking-skill
  slug: wellpreppedlife-com-booking-skill
  url: https://artifacts.apis.io/wellpreppedlife-com/skills/wellpreppedlife-com-booking-skill.md
slug: wellpreppedlife-com
tags:
- Meal Delivery
- Health
- Senior Care
- Bay Area
- Chef Prepared
website: https://wellpreppedlife.com/
---
