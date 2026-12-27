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
api_count: 1
apis:
- description: API documentation not publicly available; no machine‑readable contract discovered.
  name: Clear Gene API
  slug: clear-gene-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/clear-gene/hosts/clear-gene-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clear-gene-hosts.yml
- group: other
  href: https://artifacts.apis.io/clear-gene/vendors/clear-gene-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clear-gene-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cleargene.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ClearGene
- group: auth
  href: https://artifacts.apis.io/clear-gene/security/clear-gene-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clear-gene-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cleargene.com
coverage:
  checked: '2026-12-14'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the API host.
  evidence:
  - status: 0
    url: https://api.cleargene.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Clear Gene, Inc. develops RNA‑based diagnostic solutions that combine genomics and machine learning to detect residual solid tumors and monitor disease. Their platform supports applications from cancer residual disease detection to COVID‑19 testing, leveraging advanced sequencing and AI analytics to deliver rapid, accurate results for both liquid and solid tumor patients.
layout: provider
modified: '2026-12-14'
name: Clear Gene
nav: Providers
network: true
overview: Clear Gene is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Diagnostics, Genomics, Artificial Intelligence, and Healthcare.
random_paper: 19
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 12.1
      score: 4.9
      weight: 0.15
    base: 7.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.6
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 4.8
  previous_composite: 6.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Clear Gene Domain Security
  slug: clear-gene-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: clear-gene
tags:
- Company
- Diagnostics
- Genomics
- Artificial Intelligence
- Healthcare
website: https://cleargene.com
---
