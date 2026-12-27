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
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.entradatx.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.entradatx.com/privacy-notice
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EntradaTX
- group: other
  href: https://artifacts.apis.io/entrada-therapeutics/hosts/entrada-therapeutics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/entrada-therapeutics-hosts.yml
- group: other
  href: https://artifacts.apis.io/entrada-therapeutics/vendors/entrada-therapeutics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/entrada-therapeutics-vendors.yml
- group: auth
  href: https://artifacts.apis.io/entrada-therapeutics/security/entrada-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/entrada-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://entradatx.com
coverage:
  checked: '2026-12-22'
  detail: the company's homepage returns a JavaScript shell with no machine‑readable API documentation behind it
  evidence:
  - status: 200
    url: https://entradatx.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-01'
description: Entrada Therapeutics develops intracellular therapeutics using its proprietary EEV™ platform to engage disease‑causing targets that are considered inaccessible or undruggable. The company is creating treatments for rare and neuromuscular diseases such as Duchenne muscular dystrophy and myotonic dystrophy type 1, advancing candidates from discovery through clinical studies for patients and their families.
image: https://images.entradatx.com/production/images/phallika-in-lab.jpg?w=1200&h=630&q=82&fit=crop&dm=1710942705&s=c524799f84e381d313ed65703d6c252f
layout: provider
modified: '2026-12-01'
name: Entrada Therapeutics
nav: Providers
network: true
overview: Entrada Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Therapeutics, Clinical Trials, and Oncology.
random_paper: 37
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 8.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.2
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.2
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.0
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
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Entrada Therapeutics Domain Security
  slug: entrada-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: entrada-therapeutics
tags:
- Company
- Biotechnology
- Therapeutics
- Clinical Trials
- Oncology
website: https://entradatx.com
---
