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
- group: auth
  href: https://artifacts.apis.io/brighter/security/brighter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brighter-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://brighter.com
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Brighter
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/brighter
created: '2026-07-17'
description: Brighter is a Santa Monica, California digital health technology company founded in 2010 by internet entrepreneur Jake Winebaum that built a consumer-driven dental benefits platform connecting dentists, patients, and dental insurers. Brighter licensed digital engagement solutions to insurance carriers, including online and mobile provider directories, patient reviews, and its proprietary Brighter Schedule online appointment scheduling feature, along with the Brighter PRO self-insured dental plan launched in 2014. Its platform powered member-engagement tools for major dental insurers including Cigna, Delta Dental, and Aetna. Backed by roughly $49M from General Catalyst, Mayfield, Benchmark, DAG Ventures, and Tenaya Capital, Brighter was acquired by Cigna in December 2017 and its technology folded into Cigna's digital health offerings. The brand persists as a Cigna dental provider experience.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/brighter.png
layout: provider
modified: '2026-07-18'
name: Brighter
nav: Providers
network: true
overview: Brighter is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Dental, Health Insurance, and Digital Health.
random_paper: 15
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.89
      facet: regulatory
      mean: 16.6
      score: 4.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.93
  coverage:
    artifact_dirs: 3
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
  previous_composite: 2.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 4.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brighter/brighter-2026-07-25T203834.png
security:
- kind: domain-security
  name: Brighter Domain Security
  slug: brighter-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brighter
tags:
- Company
- Healthcare
- Dental
- Health Insurance
- Digital Health
- Benefits
- Appointment Scheduling
- Provider Directory
website: https://brighter.com
---
