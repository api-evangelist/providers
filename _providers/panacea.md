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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/panacea/security/panacea-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/panacea-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://withpanacea.com
- group: operate
  title: ''
  type: Support
  url: https://cal.com/haris-panacea/call
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/panacea-bio/
created: '2026-07-17'
description: Panacea is an AI-native FDA regulatory services firm (Y Combinator Spring 2026, operating as withpanacea.com) that pairs experienced ex-FDA regulatory consultants with a proprietary AI platform to accelerate medical device and pharmaceutical companies through FDA approval. Panacea supports the full range of U.S. regulatory pathways - 510(k), De Novo, PMA, IDE, IND, NDA, BLA, ODD, Pre-Subs, and BDD - handling regulatory strategy, pre-FDA meetings, and submission authoring through to clearance and approval. The company differentiates on milestone-based, outcome-aligned pricing rather than hourly billing, claiming results roughly 60% faster than traditional firms while keeping 100% expert oversight. Panacea is a professional services / consulting company; it does not currently publish a public API, developer portal, SDKs, or machine-readable API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/panacea.png
layout: provider
modified: '2026-07-20'
name: Panacea
nav: Providers
network: true
overview: 'Panacea is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Regulatory, FDA, Healthcare, and Life Sciences.


  Panacea''s developer surface includes support and 3 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 12.1
      score: 0.8
      weight: 0.15
    base: 5.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.07
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 4.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/panacea/panacea-2026-08-07T191328.png
security:
- kind: domain-security
  name: Panacea Domain Security
  slug: panacea-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: panacea
tags:
- Company
- Regulatory
- FDA
- Healthcare
- Life Sciences
- Medical Devices
- Pharmaceuticals
- Consulting
- Artificial Intelligence
website: https://withpanacea.com
---
