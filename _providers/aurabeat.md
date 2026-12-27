---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The agent-facing commerce surface of the Aurabeat online store, implementing the Universal Commerce Protocol (dev.ucp.shopping) over MCP on Shopify. Tools cover catalog search and lookup, product deta
  name: Aurabeat Commerce MCP API
  slug: aurabeat-commerce-mcp-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/aurabeat/conventions/aurabeat-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/aurabeat-conventions.yml
- group: design
  href: https://artifacts.apis.io/aurabeat/conventions/aurabeat-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aurabeat-conventions.yml
- group: auth
  href: https://artifacts.apis.io/aurabeat/authentication/aurabeat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aurabeat-authentication.yml
- group: design
  href: https://artifacts.apis.io/aurabeat/conformance/aurabeat-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aurabeat-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aurabeat/llms/aurabeat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aurabeat-llms.txt
- group: agent
  href: https://artifacts.apis.io/aurabeat/well-known/aurabeat-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aurabeat-well-known.yml
- group: other
  href: https://artifacts.apis.io/aurabeat/hosts/aurabeat-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aurabeat-hosts.yml
- group: build
  href: https://artifacts.apis.io/aurabeat/integrations/aurabeat-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/aurabeat-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aurabeat/vendors/aurabeat-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aurabeat-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aurabeat/security/aurabeat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aurabeat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aurabeattech.com/
- group: operate
  title: ''
  type: Support
  url: https://aurabeattech.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://devices.aurabeattech.com/blogs/media-and-press
- group: commercial
  title: ''
  type: TermsOfService
  url: https://devices.aurabeattech.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://devices.aurabeattech.com/policies/privacy-policy
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@AurabeatTechnology
created: '2026-12-09'
description: Aurabeat Technology Limited is a Hong Kong air-treatment and building energy company backed by Y Combinator. It makes the EcoSonic plug-and-play HVAC retrofit that cuts air-handling-unit fan energy, and the Aurabeat AG+ line of silver-ion antiviral air purifiers and filters sold through its Shopify-hosted online store. That store exposes an agent-facing commerce surface implementing the Universal Commerce Protocol over MCP for catalog search, carts, checkout and orders.
layout: provider
mcp_servers:
- description: Remote MCP server at devices.aurabeattech.com; 14 tools listed.
  name: Aurabeat Model Context Protocol servers
  slug: aurabeat-model-context-protocol-servers
modified: '2026-12-09'
name: Aurabeat
nav: Providers
network: true
overview: 'Aurabeat is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Air Purification, HVAC, Energy Efficiency, and Hardware.


  Aurabeat''s developer surface includes authentication, support, engineering blog, YouTube channel, and 12 more developer resources.'
plans:
- name: Aurabeat Plans Pricing
  plan_count: 0
  slug: aurabeat-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Aurabeat Rate Limits
  slug: aurabeat-rate-limits
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.39
      facet: regulatory
      mean: 13.2
      score: 15.8
      weight: 0.15
    base: 18.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.72
  coverage:
    artifact_dirs: 15
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 71.7
    operational_transparency: 0.0
  previous_composite: 18.7
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 15.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Aurabeat Authentication
  slug: aurabeat-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Aurabeat Domain Security
  slug: aurabeat-domain-security
  summary_line: TLSv1.3 · HSTS
slug: aurabeat
tags:
- Company
- Air Purification
- HVAC
- Energy Efficiency
- Hardware
- Commerce
- Agentic Commerce
- MCP
website: https://aurabeattech.com/
---
