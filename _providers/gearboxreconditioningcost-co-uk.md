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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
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
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 9.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/gearboxreconditioningcost-co-uk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://gearboxreconditioningcost.co.uk/terms
- group: agent
  href: https://artifacts.apis.io/gearboxreconditioningcost-co-uk/llms/gearboxreconditioningcost-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gearboxreconditioningcost-co-uk-llms.txt
- group: build
  href: https://artifacts.apis.io/gearboxreconditioningcost-co-uk/mcp/gearboxreconditioningcost-co-uk-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/gearboxreconditioningcost-co-uk-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/gearboxreconditioningcost-co-uk/mcp/gearboxreconditioningcost-co-uk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gearboxreconditioningcost-co-uk-mcp.yml
- group: auth
  href: https://artifacts.apis.io/gearboxreconditioningcost-co-uk/well-known/gearboxreconditioningcost-co-uk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gearboxreconditioningcost-co-uk-security.txt
- group: agent
  href: https://artifacts.apis.io/gearboxreconditioningcost-co-uk/well-known/gearboxreconditioningcost-co-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gearboxreconditioningcost-co-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/gearboxreconditioningcost-co-uk/hosts/gearboxreconditioningcost-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gearboxreconditioningcost-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/gearboxreconditioningcost-co-uk/vendors/gearboxreconditioningcost-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gearboxreconditioningcost-co-uk-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gearboxreconditioningcost.co.uk/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gearboxreconditioningcost.co.uk/privacy/
- group: auth
  href: https://artifacts.apis.io/gearboxreconditioningcost-co-uk/security/gearboxreconditioningcost-co-uk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gearboxreconditioningcost-co-uk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gearboxreconditioningcost-co-uk/security/gearboxreconditioningcost-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gearboxreconditioningcost-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gearboxreconditioningcost.co.uk/
created: '2026-11-09'
description: Gearbox Reconditioning Cost provides up-to-date UK gearbox reconditioning price information for 2026, offering typical cost ranges for manual, automatic and dual‑clutch gearboxes, including fitted and used unit prices. The site aggregates data from UK specialists, presenting quotes, labour rates and FAQs to help consumers understand pricing variations and make informed decisions about gearbox repairs and replacements.
image: https://gearboxreconditioningcost.co.uk/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at gearboxreconditioningcost.co.uk.
  name: Gearbox Reconditioning Cost MCP Server
  slug: gearboxreconditioningcost-co-uk-mcp-yml
modified: '2026-11-09'
name: Gearbox Reconditioning Cost
nav: Providers
network: true
overview: Gearbox Reconditioning Cost is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Pricing, United Kingdom, Gearbox, and Reconditioning.
random_paper: 9
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 15.1
      score: 22.7
      weight: 0.15
    base: 11.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.95
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 1.7
    discoverability: 68.3
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 12.9
  provenance:
    conformance: unknown
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gearboxreconditioningcost-co-uk/gearboxreconditioningcost-co-uk-2026-12-08T211509.png
security:
- kind: domain-security
  name: Gearbox Reconditioning Cost Domain Security
  slug: gearboxreconditioningcost-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Gearbox Reconditioning Cost Vulnerability Disclosure
  slug: gearboxreconditioningcost-co-uk-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: gearboxreconditioningcost-co-uk-enquiry
  slug: gearboxreconditioningcost-co-uk-enquiry
  url: https://artifacts.apis.io/gearboxreconditioningcost-co-uk/skills/gearboxreconditioningcost-co-uk-enquiry.md
slug: gearboxreconditioningcost-co-uk
tags:
- Automotive
- Pricing
- United Kingdom
- Gearbox
- Reconditioning
website: https://gearboxreconditioningcost.co.uk/
---
