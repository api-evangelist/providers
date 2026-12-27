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
  href: https://artifacts.apis.io/fogpharma/hosts/fogpharma-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fogpharma-hosts.yml
- group: other
  href: https://artifacts.apis.io/fogpharma/vendors/fogpharma-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fogpharma-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://parabilismed.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://parabilismed.com/privacy-policy/
- group: other
  title: ''
  type: Leadership
  url: https://parabilismed.com/leadership/helen-ho-ph-d/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/fogpharma/security/fogpharma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fogpharma-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://parabilismed.com/
- group: docs
  title: ''
  type: Documentation
  url: https://parabilismed.com/innovation/
- group: company
  title: ''
  type: Blog
  url: https://parabilismed.com/tech-blog/
coverage:
  checked: '2026-12-02'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on any discovered host.
  evidence:
  - status: 200
    url: https://parabilismed.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Parabilis Medicines is a clinical‑stage biopharmaceutical company focused on creating extraordinary medicines for patients with serious diseases. It develops ultra‑tunable peptide therapeutics, known as Helicons™, to target historically undruggable proteins, aiming to deliver transformative outcomes.
layout: provider
modified: '2026-12-01'
name: Parabilis Medicines
nav: Providers
network: true
overview: 'Parabilis Medicines is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biopharma, Peptide Therapeutics, Clinical Stage, and Innovation.


  Parabilis Medicines'' developer surface includes documentation, engineering blog, and 8 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 11.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.06
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 11.6
    discoverability: 53.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fogpharma/fogpharma-2026-12-08T210321.png
security:
- kind: domain-security
  name: Parabilis Medicines Domain Security
  slug: fogpharma-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: fogpharma
tags:
- Company
- Biopharma
- Peptide Therapeutics
- Clinical Stage
- Innovation
website: https://parabilismed.com/
---
