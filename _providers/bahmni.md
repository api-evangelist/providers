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
  href: https://artifacts.apis.io/bahmni/hosts/bahmni-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bahmni-hosts.yml
- group: other
  href: https://artifacts.apis.io/bahmni/vendors/bahmni-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bahmni-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.bahmni.org/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bahmni
- group: auth
  href: https://artifacts.apis.io/bahmni/security/bahmni-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bahmni-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bahmni.org/
- group: docs
  title: ''
  type: Documentation
  url: https://www.bahmni.org/install
- group: operate
  title: ''
  type: Support
  url: https://www.bahmni.org/contact-us
coverage:
  checked: '2026-11-15'
  detail: Bahmni provides HTML installation documentation but no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://www.bahmni.org/install
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: Bahmni™ is an open source EMR and Hospital Information System (HMIS) that integrates OpenMRS, OpenERP, DICOM/PACS, and OpenELIS to provide a modular, adaptable solution for low‑resource healthcare settings. It supports patient registration, clinical services, laboratory, inpatient management, inventory, billing, reporting, and SNOMED CT terminology, serving over 500 sites in 50+ countries with millions of patient records.
image: http://static1.squarespace.com/static/54358a40e4b0d0810faf80c2/t/56617ae0e4b0830bdc149345/1449229025679/Bahmni+image+-+for+FB.png?format=1500w
layout: provider
modified: '2026-11-15'
name: Bahmni
nav: Providers
network: true
overview: 'Bahmni is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Open Source, Electronic Health Records, Hospital Information System, and Digital Public Good.


  Bahmni''s developer surface includes documentation, support, and 6 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 8.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.88
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 14.0
    discoverability: 50.0
    operational_transparency: 4.8
  previous_composite: 6.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bahmni Domain Security
  slug: bahmni-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bahmni
tags:
- Healthcare
- Open Source
- Electronic Health Records
- Hospital Information System
- Digital Public Good
website: https://bahmni.org/
---
