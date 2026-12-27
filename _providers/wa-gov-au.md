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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/wa-gov-au/well-known/wa-gov-au-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wa-gov-au-status-security.txt
- group: agent
  href: https://artifacts.apis.io/wa-gov-au/well-known/wa-gov-au-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wa-gov-au-well-known.yml
- group: other
  href: https://artifacts.apis.io/wa-gov-au/hosts/wa-gov-au-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wa-gov-au-hosts.yml
- group: other
  href: https://artifacts.apis.io/wa-gov-au/vendors/wa-gov-au-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wa-gov-au-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.data.wa.gov.au/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://data.wa.gov.au/privacy
- group: start
  title: ''
  type: Login
  url: https://catalogue.data.wa.gov.au/user/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/datawagovau
- group: company
  title: ''
  type: Blog
  url: https://data.wa.gov.au/blog
- group: auth
  href: https://artifacts.apis.io/wa-gov-au/security/wa-gov-au-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wa-gov-au-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wamex.dmp.wa.gov.au/Wamex
coverage:
  checked: '2026-11-09'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL files were found on any discovered host; attempts returned HTML 404 pages.
  evidence:
  - status: 200
    url: https://catalogue.data.wa.gov.au/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: The Department of Local Government, Industry Regulation and Safety (formerly Department of Energy, Mines, Industry Regulation and Safety) is a Western Australian government agency responsible for local government oversight, industry regulation, safety standards, and related services. It provides online systems for licensing, permits, compliance, and public services across Western Australia, supporting businesses, communities, and regulatory frameworks.
layout: provider
modified: '2026-11-09'
name: Department of Local Government, Industry Regulation and Safety
nav: Providers
network: true
overview: 'Department of Local Government, Industry Regulation and Safety is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Government, Western Australia, Regulations, Safety, and Licensing.


  Department of Local Government, Industry Regulation and Safety''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 13.3
      score: 8.9
      weight: 0.15
    base: 8.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.52
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Department of Local Government, Industry Regulation and Safety Domain Security
  slug: wa-gov-au-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: wa-gov-au
tags:
- Government
- Western Australia
- Regulations
- Safety
- Licensing
- Company
website: https://wamex.dmp.wa.gov.au/Wamex
---
