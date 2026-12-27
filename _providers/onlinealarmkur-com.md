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
    agent_skills: verified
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
    mcp_server: false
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
  score: 3.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides date calculation operations via the MCP endpoint.
  name: Date Calculator MCP API
  slug: date-calculator-mcp-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/onlinealarmkur-com/hosts/onlinealarmkur-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/onlinealarmkur-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/onlinealarmkur-com/vendors/onlinealarmkur-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/onlinealarmkur-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/onlinealarmkur
- group: auth
  href: https://artifacts.apis.io/onlinealarmkur-com/security/onlinealarmkur-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onlinealarmkur-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://onlinealarmkur.com/date/en/
- group: docs
  title: ''
  type: Documentation
  url: https://mcp.onlinealarmkur.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/onlinealarmkur/date-calculator-mcp
coverage:
  checked: '2026-11-04'
  detail: Documentation is public but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found after probing common spec endpoints.
  evidence:
  - status: 404
    url: https://onlinealarmkur.com/openapi.json
  - status: 404
    url: https://mcp.onlinealarmkur.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-04'
description: Date Calculator MCP provides a simple online tool and API for calculating the number of days between two dates, as well as adding or subtracting days, weeks, months, and years. It offers a clear interface for date arithmetic, supporting both human-friendly web usage and programmatic integration via its MCP endpoint. The service is hosted at onlinealarmkur.com and includes documentation at mcp.onlinealarmkur.com, enabling developers to incorporate date calculations into applications without handling complex calendar logic.
image: https://onlinealarmkur.com/assets/icons/android-chrome-512x512.png
layout: provider
modified: '2026-11-04'
name: Date Calculator MCP
nav: Providers
network: true
overview: 'Date Calculator MCP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Date, Calculator, MCP, Tool, and Utility.


  Date Calculator MCP''s developer surface includes documentation and 6 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 9.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.89
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 15.6
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Date Calculator MCP Domain Security
  slug: onlinealarmkur-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: onlinealarmkur-com
tags:
- Date
- Calculator
- MCP
- Tool
- Utility
website: https://onlinealarmkur.com/date/en/
---
