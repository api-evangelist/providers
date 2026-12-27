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
  href: https://artifacts.apis.io/edgewood-oncology/hosts/edgewood-oncology-hosts.yml
  title: ''
  type: Hosts
  url: hosts/edgewood-oncology-hosts.yml
- group: other
  href: https://artifacts.apis.io/edgewood-oncology/vendors/edgewood-oncology-vendors.yml
  title: ''
  type: Vendors
  url: vendors/edgewood-oncology-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.edgewoodoncology.com/news
- group: auth
  href: https://artifacts.apis.io/edgewood-oncology/security/edgewood-oncology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edgewood-oncology-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.edgewoodoncology.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.edgewoodoncology.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.edgewoodoncology.com/terms-of-service
coverage:
  checked: '2026-12-02'
  detail: No machine‑readable API specification (OpenAPI/AsyncAPI/GraphQL) was found on the provider's site.
  evidence:
  - status: 200
    url: https://www.edgewoodoncology.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: Edgewood Oncology is a clinical‑stage biotechnology company focused on developing novel small‑molecule, multi‑kinase inhibitors such as BTX‑A51 to treat hematologic malignancies and genetically‑defined solid tumours. The firm aims to address high‑unmet‑need cancer patients by targeting master regulators of cancer, advancing its pipeline through pre‑clinical and early‑phase clinical studies, and publishing research updates and news on its website.
image: http://static1.squarespace.com/static/65e51847f064df09c164904e/t/65fcca5b90889d3bf8320009/1711065691378/EO+Social+Share+Image.jpg?format=1500w
layout: provider
modified: '2026-11-30'
name: Edgewood Oncology
nav: Providers
network: true
overview: Edgewood Oncology is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Oncology, Small Molecule, and Clinical Stage.
random_paper: 5
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 8.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.62
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Edgewood Oncology Domain Security
  slug: edgewood-oncology-domain-security
  summary_line: TLSv1.3 · HSTS
slug: edgewood-oncology
tags:
- Company
- Biotechnology
- Oncology
- Small Molecule
- Clinical Stage
website: https://www.edgewoodoncology.com/
---
