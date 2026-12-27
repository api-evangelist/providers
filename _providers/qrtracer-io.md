---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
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
  score: 19.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: QRtracer Agentic Access
  operation_count: 6
  slug: qrtracer-io-agentic-access
  summary_line: 6 operations · 5 acting
api_count: 1
apis:
- description: QRtracer provides a dynamic QR code generation and tracking service with endpoints for creating, managing, and analyzing QR codes.
  name: QRtracer API
  slug: qrtracer-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/qrtracer-io/agentic-access/qrtracer-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/qrtracer-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/qrtracer-io/plans/qrtracer-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qrtracer-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/qrtracer-io/rules/qrtracer-io-rules.yml
  title: ''
  type: Spectral
  url: rules/qrtracer-io-rules.yml
- group: design
  href: https://artifacts.apis.io/qrtracer-io/conformance/qrtracer-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qrtracer-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/qrtracer-io/llms/qrtracer-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qrtracer-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/qrtracer-io/mcp/qrtracer-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/qrtracer-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/qrtracer-io/well-known/qrtracer-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/qrtracer-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/qrtracer-io/hosts/qrtracer-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qrtracer-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/qrtracer-io/vendors/qrtracer-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/qrtracer-io-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/qrtracer
- group: auth
  href: https://artifacts.apis.io/qrtracer-io/security/qrtracer-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qrtracer-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qrtracer.io/
- group: docs
  title: ''
  type: Documentation
  url: https://qrtracer.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://qrtracer.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://qrtracer.io/blog
created: '2026-11-22'
description: QRtracer provides a dynamic QR code generation and tracking service that lets users create, manage, and analyze QR codes for printed materials such as menus, product packaging, and marketing campaigns. Founded by Daniel, the platform offers real‑time scan analytics, customizable QR code designs, and integrations for businesses to monitor engagement and gather insights from offline media.
layout: provider
mcp_servers:
- description: Remote MCP server at qrtracer.io.
  name: QRtracer MCP Server
  slug: qrtracer-io-mcp-yml
modified: '2026-11-22'
name: QRtracer
nav: Providers
network: true
overview: 'QRtracer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include QR Codes, Tracking, Analytics, Software-as-a-Service, and Marketing.


  The QRtracer catalog on APIs.io includes 1 Spectral governance ruleset.


  QRtracer''s developer surface includes documentation, pricing, engineering blog, and 12 more developer resources.'
plans:
- name: QRtracer Plans Pricing
  plan_count: 4
  slug: qrtracer-io-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: QRtracer API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: qrtracer-io-rules
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    base: 19.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.86
  coverage:
    artifact_dirs: 14
    catalog_earned: 51.5
    catalog_earned_first_party: 12.0
    catalog_gap: 63.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 71.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.9
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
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
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: QRtracer Domain Security
  slug: qrtracer-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: qrtracer-io
tags:
- QR Codes
- Tracking
- Analytics
- Software-as-a-Service
- Marketing
website: https://qrtracer.io/
---
