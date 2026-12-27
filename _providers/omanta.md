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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/omanta/hosts/omanta-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/omanta-hosts.yml
- group: other
  href: https://artifacts.apis.io/omanta/vendors/omanta-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/omanta-vendors.yml
- group: auth
  href: https://artifacts.apis.io/omanta/security/omanta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/omanta-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://omanta.com/
coverage:
  checked: '2026-12-23'
  detail: Omanta is a patient-facing precision-oncology research service whose site is three static pages (approach, for clinicians, leadership) with mailto contacts only, no developer docs, llms.txt, SDK or API host (api.omanta.com does not resolve).
  evidence:
  - status: 200
    url: https://omanta.com/
  - status: 200
    url: https://omanta.com/clinicians.html
  - status: 404
    url: https://omanta.com/llms.txt
  - status: 404
    url: https://omanta.com/sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: Omanta is a Y Combinator-backed research lab that assembles a dedicated PhD-level scientific team around a single complex patient case, most often cancer. It collects records, imaging, pathology and molecular data, coordinates additional diagnostic testing such as whole-genome, RNA and spatial sequencing, cross-references the case against its internal dataset, and works alongside the patient's physicians to turn the biology into therapeutic direction. It is a clinical research service and publishes no public API, SDK or developer program.
layout: provider
modified: '2026-12-23'
name: Omanta
nav: Providers
network: true
overview: Omanta is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Oncology, Genomics, and Precision Medicine.
random_paper: 0
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.78
  coverage:
    artifact_dirs: 5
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
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Omanta Domain Security
  slug: omanta-domain-security
  summary_line: TLSv1.3 · DMARC
slug: omanta
tags:
- Company
- Healthcare
- Oncology
- Genomics
- Precision Medicine
- Life Sciences
website: https://omanta.com/
---
