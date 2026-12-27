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
  href: https://artifacts.apis.io/timberlyne-therapeutics/hosts/timberlyne-therapeutics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/timberlyne-therapeutics-hosts.yml
- group: other
  href: https://artifacts.apis.io/timberlyne-therapeutics/vendors/timberlyne-therapeutics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/timberlyne-therapeutics-vendors.yml
- group: auth
  href: https://artifacts.apis.io/timberlyne-therapeutics/security/timberlyne-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/timberlyne-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://timberfieldtx.com/
coverage:
  checked: '2026-12-25'
  detail: Timberfield Therapeutics (formerly Timberlyne Therapeutics) is a clinical-stage biopharma whose only site, timberfieldtx.com (timberlyne-tx.com 301-redirects there), is a single statement page with a mailto link and no docs, developer portal or API; pre-flight contract discovery on timberfieldtx.com, timberlyne-tx.com and their api. hosts found no OpenAPI, AsyncAPI, GraphQL or MCP surface.
  evidence:
  - status: 301
    url: https://timberlyne-tx.com/
  - status: 200
    url: https://timberfieldtx.com/
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: Timberfield Therapeutics, Inc. (formerly Timberlyne Therapeutics) is a clinical-stage biopharmaceutical company developing lumrotatug (CM313), an anti-CD38 monoclonal antibody, for the treatment of autoimmune diseases. Its website, timberfieldtx.com (the former timberlyne-tx.com domain now redirects there), currently offers only a short company statement and a contact email address, and does not publish developer documentation, a developer portal or a public API.
layout: provider
modified: '2026-12-25'
name: Timberfield Therapeutics
nav: Providers
network: true
overview: Timberfield Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Biopharmaceutical, Clinical Stage, and Autoimmune Diseases.
random_paper: 25
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.92
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Timberfield Therapeutics Domain Security
  slug: timberlyne-therapeutics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: timberlyne-therapeutics
tags:
- Company
- Biotechnology
- Biopharmaceutical
- Clinical Stage
- Autoimmune Diseases
- Monoclonal Antibodies
- Drug Development
website: https://timberfieldtx.com/
---
