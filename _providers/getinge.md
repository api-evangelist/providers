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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://www.getinge.com/int/security
- group: agent
  href: https://artifacts.apis.io/getinge/mcp/getinge-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getinge-mcp.yml
- group: auth
  href: https://artifacts.apis.io/getinge/well-known/getinge-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getinge-security.txt
- group: agent
  href: https://artifacts.apis.io/getinge/well-known/getinge-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getinge-well-known.yml
- group: other
  href: https://artifacts.apis.io/getinge/hosts/getinge-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getinge-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://support.getinge.com/csm
- group: auth
  href: https://artifacts.apis.io/getinge/security/getinge-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getinge-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getinge/security/getinge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getinge-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getinge.com/
coverage:
  checked: '2026-10-12'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found at discovered API host.
  evidence:
  - status: NXDOMAIN
    url: https://api.getinge.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-12'
description: Getinge is a global medical technology company that develops, manufactures and supplies products and solutions within the areas of surgery, intensive care, infection control and sterile reprocessing. The company focuses on improving patient outcomes and enhancing the efficiency of healthcare providers through innovative devices, digital health solutions, and services. Getinge operates worldwide, serving hospitals and healthcare facilities with a broad portfolio that includes surgical tables, ventilators, patient monitoring systems, and sterilization equipment.
layout: provider
mcp_servers:
- description: Remote MCP server at support.getinge.com.
  name: Getinge MCP Server
  slug: getinge-mcp-yml
modified: '2026-10-12'
name: Getinge
nav: Providers
network: true
overview: 'Getinge is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Technology, Healthcare, Devices, and Digital Health.


  Getinge''s developer surface includes support and 8 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 12.1
      score: 10.7
      weight: 0.15
    base: 7.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.18
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 58.3
    operational_transparency: 4.8
  previous_composite: 7.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getinge/getinge-2026-11-03T132720.png
security:
- kind: domain-security
  name: Getinge Domain Security
  slug: getinge-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Getinge Vulnerability Disclosure
  slug: getinge-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: getinge
tags:
- Company
- Medical Technology
- Healthcare
- Devices
- Digital Health
website: https://www.getinge.com/
---
