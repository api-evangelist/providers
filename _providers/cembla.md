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
- group: other
  href: https://artifacts.apis.io/cembla/hosts/cembla-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cembla-hosts.yml
- group: other
  href: https://artifacts.apis.io/cembla/vendors/cembla-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cembla-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cembla/security/cembla-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cembla-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cembla.com
coverage:
  checked: '2026-12-14'
  detail: No public API documentation or machine-readable contract was found for Cembla.
  evidence:
  - status: 429
    url: https://cembla.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-13'
description: Cembla provides government workflow automation and document processing software for local, state, and federal agencies. Its platform automates intake, completeness checks, compliance reviews, and data extraction for permits, licenses, and other applications, while final decisions remain with authorized staff. The solution works standalone or alongside existing systems and can be deployed modularly without complex integration.
image: https://cembla.com/cembla_og_image.png
layout: provider
modified: '2026-12-13'
name: Cembla
nav: Providers
network: true
overview: Cembla is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Government, Workflows, Automation, and Software-as-a-Service.
random_paper: 12
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.58
      facet: regulatory
      mean: 13.3
      score: 2.8
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.25
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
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
  name: Cembla Domain Security
  slug: cembla-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cembla
tags:
- Company
- Government
- Workflows
- Automation
- Software-as-a-Service
website: https://cembla.com
---
