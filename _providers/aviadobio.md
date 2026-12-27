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
  href: https://artifacts.apis.io/aviadobio/hosts/aviadobio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aviadobio-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://aviadobio.com/news
- group: other
  title: ''
  type: Leadership
  url: https://aviadobio.com/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Aviadobio
- group: auth
  href: https://artifacts.apis.io/aviadobio/security/aviadobio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aviadobio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aviadobio.com
- group: docs
  title: ''
  type: Documentation
  url: https://aviadobio.com/science/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aviadobio.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://aviadobio.com/contact
- group: other
  href: https://artifacts.apis.io/aviadobio/privacy/aviadobio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aviadobio-privacy-policy.yml
coverage:
  checked: '2026-10-26'
  detail: AviadoBio provides no public developer program or API documentation.
  evidence:
  - status: 200
    url: https://aviadobio.com
  reason: no-developer-program
  state: none
created: '2026-10-25'
description: AviadoBio Ltd is a biopharmaceutical development company focused on gene therapy and innovative treatments for neurodegenerative diseases such as frontotemporal dementia, retinitis pigmentosa, Alzheimer’s, and ALS. The company aims to deliver hope by advancing scientific research, clinical trials, and patient care, with programs spanning discovery, pipeline development, and collaborations with partners and academic institutions.
image: https://aviadobio.com/wp-content/uploads/2024/05/Aviadobio-Website-Thumbnail-350x250-1.jpg
layout: provider
modified: '2026-10-25'
name: AviadoBio
nav: Providers
network: true
overview: 'AviadoBio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biopharma, Gene Therapy, Neurodegenerative, Clinical Trials, and Innovation.


  AviadoBio''s developer surface includes documentation, support, and 8 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 11.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.07
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 51.8
    operational_transparency: 4.8
  previous_composite: 10.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aviadobio/aviadobio-2026-11-03T121421.png
security:
- kind: domain-security
  name: AviadoBio Domain Security
  slug: aviadobio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aviadobio
tags:
- Biopharma
- Gene Therapy
- Neurodegenerative
- Clinical Trials
- Innovation
website: https://aviadobio.com
---
