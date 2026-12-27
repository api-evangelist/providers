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
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: HireNimbus Agentic Access
  operation_count: 4
  slug: hirenimbus-com-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- description: Public API for HireNimbus services
  name: HireNimbus API
  slug: hirenimbus-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/hirenimbus-com/agentic-access/hirenimbus-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hirenimbus-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/hirenimbus-com/rules/hirenimbus-com-rules.yml
  title: ''
  type: Spectral
  url: rules/hirenimbus-com-rules.yml
- group: design
  href: https://artifacts.apis.io/hirenimbus-com/errors/hirenimbus-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hirenimbus-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hirenimbus-com/conformance/hirenimbus-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hirenimbus-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hirenimbus-com/llms/hirenimbus-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hirenimbus-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/hirenimbus-com/mcp/hirenimbus-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hirenimbus-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hirenimbus-com/well-known/hirenimbus-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hirenimbus-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hirenimbus-com/hosts/hirenimbus-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hirenimbus-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hirenimbus-com/vendors/hirenimbus-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hirenimbus-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hirenimbus-com/security/hirenimbus-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hirenimbus-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hirenimbus.com/
- group: docs
  title: ''
  type: Documentation
  url: https://hirenimbus.com/docs/api/
- group: docs
  title: ''
  type: APIReference
  url: https://hirenimbus.com/openapi.json
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hirenimbus.com/privacy-policy-document
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hirenimbus.com/terms-and-conditions-document.html
- group: commercial
  title: ''
  type: Pricing
  url: https://hirenimbus.com/pro/pricing.html
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://hirenimbus.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://hirenimbus.com/.well-known/skills/index.json
created: '2026-11-11'
description: HireNimbus is a marketplace platform that connects consumers with vetted local professionals such as plumbers, electricians, HVAC technicians, and handymen. The service offers free booking, quality‑checked experts, and transparent pricing, aiming to simplify home‑service hiring for homeowners across the United States.
image: https://hirenimbus.com/thumbnails/thumbnail_NG_website.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.hirenimbus.com requiring OAuth.
  name: HireNimbus MCP Server
  slug: hirenimbus-com-mcp-yml
modified: '2026-11-11'
name: HireNimbus
nav: Providers
network: true
overview: 'HireNimbus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Marketplace, Home Services, Professionals, Booking, and United States.


  The HireNimbus catalog on APIs.io includes 1 Spectral governance ruleset.


  HireNimbus'' developer surface includes documentation, API reference, pricing, and 15 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 60
  extends:
  - spectral:oas
  name: HireNimbus API Rules
  rule_count: 19
  severity_counts:
    error: 17
    hint: 0
    info: 1
    warn: 1
  slug: hirenimbus-com-rules
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 19.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.84
  coverage:
    artifact_dirs: 14
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 19.8
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hirenimbus-com/hirenimbus-com-2026-12-08T214744.png
security:
- kind: domain-security
  name: HireNimbus Domain Security
  slug: hirenimbus-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hirenimbus-com
tags:
- Marketplace
- Home Services
- Professionals
- Booking
- United States
website: https://hirenimbus.com/
---
