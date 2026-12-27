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
  href: https://artifacts.apis.io/lumacyte/hosts/lumacyte-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lumacyte-hosts.yml
- group: other
  href: https://artifacts.apis.io/lumacyte/vendors/lumacyte-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lumacyte-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lumacyte.com/terms-conditions/
- group: operate
  title: ''
  type: Support
  url: https://lumacyte.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lumacyte.com/privacy-policy/
- group: other
  title: ''
  type: Leadership
  url: https://lumacyte.com/leadership/
- group: auth
  href: https://artifacts.apis.io/lumacyte/security/lumacyte-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lumacyte-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lumacyte.com
coverage:
  checked: '2026-12-15'
  detail: No machine‑readable API contract (OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL) was found on any discovered host.
  evidence:
  - status: 200
    url: https://lumacyte.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: LumaCyte, Inc. is an advanced research and bioanalytics instrumentation company that produces label‑free, single‑cell analysis instrumentation where the use of antibody or genetic labeling is not required for cellular analysis. Their Laser Force Cytology™ technology provides real‑time, high‑resolution, multiparameter cellular data to support bioprocess monitoring, potency assessments, and regulatory submissions for biologics, cell and gene therapies, and vaccines.
layout: provider
modified: '2026-12-15'
name: LumaCyte
nav: Providers
network: true
overview: 'LumaCyte is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Bioanalytics, Cellular Analysis, Process Analytical Technology, Gene Therapy, and Cell Therapy.


  LumaCyte''s developer surface includes support and 7 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 8.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.04
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 8.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: LumaCyte Domain Security
  slug: lumacyte-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lumacyte
tags:
- Bioanalytics
- Cellular Analysis
- Process Analytical Technology
- Gene Therapy
- Cell Therapy
- Vaccine Development
- Biomanufacturing
website: https://lumacyte.com
---
