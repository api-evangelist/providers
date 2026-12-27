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
    agent_skills: false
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
  score: 9.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/referralflooring-com/security/referralflooring-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/referralflooring-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/referralflooring-com/llms/referralflooring-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/referralflooring-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/referralflooring-com/mcp/referralflooring-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/referralflooring-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/referralflooring-com/well-known/referralflooring-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/referralflooring-com-security.txt
- group: auth
  href: https://artifacts.apis.io/referralflooring-com/well-known/referralflooring-com-referralflooring-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/referralflooring-com-referralflooring-security.txt
- group: agent
  href: https://artifacts.apis.io/referralflooring-com/well-known/referralflooring-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/referralflooring-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/referralflooring-com/hosts/referralflooring-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/referralflooring-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/referralflooring-com/vendors/referralflooring-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/referralflooring-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.referralflooring.com/privacy
- group: auth
  href: https://artifacts.apis.io/referralflooring-com/security/referralflooring-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/referralflooring-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/referralflooring-com/security/referralflooring-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/referralflooring-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://referralflooring.com/
coverage:
  checked: '2026-11-23'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found on the API host.
  evidence:
  - status: error
    url: https://api.referralflooring.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Referral Flooring is a Burlington, Ontario based flooring contractor offering installation, repair and refinishing of hardwood, engineered wood, laminate, vinyl plank and carpet across Burlington, Hamilton, Waterdown, Dundas and surrounding areas. With over 20 years of experience, the business provides free in‑home estimates, a one‑year warranty, WSIB coverage and liability insurance. The company emphasizes personalized service, bringing sample flooring to the customer’s home for selection, and handles disposal of old flooring on the same day.
image: https://www.referralflooring.com/assets/og-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.referralflooring.com.
  name: Referral Flooring MCP Server
  slug: referralflooring-com-mcp-yml
modified: '2026-11-22'
name: Referral Flooring
nav: Providers
network: true
overview: Referral Flooring is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Flooring, Contractor, Home Improvement, Burlington, and Ontario.
random_paper: 39
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    base: 9.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.05
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 68.3
    operational_transparency: 9.5
  previous_composite: 10.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Referral Flooring Domain Security
  slug: referralflooring-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Referral Flooring Vulnerability Disclosure
  slug: referralflooring-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: referralflooring-com
tags:
- Flooring
- Contractor
- Home Improvement
- Burlington
- Ontario
website: https://referralflooring.com/
---
