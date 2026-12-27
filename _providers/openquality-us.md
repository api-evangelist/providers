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
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Open Quality provides an open corpus of healthcare quality measures via its API.
  name: Open Quality API
  slug: open-quality-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Security
  url: https://github.com/FHIR-IQ/openquality/blob/main/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/openquality-us/mcp/openquality-us-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/openquality-us-mcp.yml
- group: auth
  href: https://artifacts.apis.io/openquality-us/well-known/openquality-us-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/openquality-us-security.txt
- group: agent
  href: https://artifacts.apis.io/openquality-us/well-known/openquality-us-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openquality-us-well-known.yml
- group: other
  href: https://artifacts.apis.io/openquality-us/hosts/openquality-us-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openquality-us-hosts.yml
- group: other
  href: https://artifacts.apis.io/openquality-us/vendors/openquality-us-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openquality-us-vendors.yml
- group: auth
  href: https://artifacts.apis.io/openquality-us/security/openquality-us-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/openquality-us-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/openquality-us/security/openquality-us-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openquality-us-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openquality.us/
- group: docs
  title: ''
  type: Documentation
  url: https://openquality.us/mcp-setup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FHIR-IQ/openquality
coverage:
  checked: '2026-11-20'
  detail: The provider's site offers documentation but no machine‑readable API contract was found.
  evidence:
  - status: 200
    url: https://openquality.us/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Open Quality provides an open corpus of healthcare quality measures, offering a shared repository of CQL, SQL, and SQL‑on‑FHIR implementations. It enables organizations to avoid reinventing measurement logic by reusing verified packages, value sets, and provenance‑tracked specifications. The platform includes a CLI, MCP server, and extensive documentation to support developers in integrating quality measures into their systems.
image: https://openquality.us/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at openquality.us.
  name: Open Quality MCP Server
  slug: openquality-us-mcp-yml
modified: '2026-11-19'
name: Open Quality
nav: Providers
network: true
overview: 'Open Quality is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Quality Measures, Open Source, and FHIR.


  Open Quality''s developer surface includes documentation and 10 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 12.1
      score: 12.5
      weight: 0.15
    base: 10.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.78
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 9.3
    discoverability: 70.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Open Quality Domain Security
  slug: openquality-us-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Open Quality Vulnerability Disclosure
  slug: openquality-us-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: openquality-us
tags:
- Company
- Healthcare
- Quality Measures
- Open Source
- FHIR
website: https://openquality.us/
---
