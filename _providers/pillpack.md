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
- group: company
  title: ''
  type: Blog
  url: https://www.pillpack.com/press
- group: other
  title: Amazon
  type: ParentCompany
  url: https://apis.io/providers/amazon/
- group: auth
  href: https://artifacts.apis.io/pillpack/security/pillpack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pillpack-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pillpack.com
created: '2026-07-17'
description: PillPack is a full-service mail-order pharmacy that sorts each customer's medications by date and time, packages them into clearly labeled dose packets, and delivers them monthly with automatic refill management. The service coordinates directly with prescribing doctors and insurance providers, charges no service fee (customers pay only for their medications), and holds URAC Mail Service Pharmacy accreditation with NCPDP E-Scribe capabilities out of Manchester, NH. Founded in 2013 and acquired by Amazon in 2018, PillPack is now operated by the same team of licensed pharmacists behind Amazon Pharmacy, which the site increasingly directs customers toward for same-day delivery and additional savings. PillPack is a consumer-facing pharmacy service with no public developer or API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pillpack.png
layout: provider
modified: '2026-10-06'
name: PillPack
nav: Providers
network: true
overview: 'PillPack is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Pharmacy, Healthcare, and Health.


  PillPack''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.74
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.7
  provenance: null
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
screenshot: https://apis.io/screenshots/pillpack/pillpack-2026-09-02T151249.png
security:
- kind: domain-security
  name: PillPack Domain Security
  slug: pillpack-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pillpack
tags:
- Company
- Consumer
- Pharmacy
- Healthcare
- Health
- Medication
- Mail Order
- Amazon
website: https://www.pillpack.com
---
