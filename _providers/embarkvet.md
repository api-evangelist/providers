---
access_model:
  confidence: low
  gated: private
  gated_source:
  - tag:No Public API
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/embarkvet/security/embarkvet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/embarkvet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://embarkvet.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/embark-vet
- group: other
  title: ''
  type: Store
  url: https://shop.embarkvet.com/
- group: operate
  title: ''
  type: Support
  url: https://help.embarkvet.com/hc/en-us
- group: company
  title: ''
  type: Partnerships
  url: https://help.embarkvet.com/hc/en-us/sections/10867850136731-Partner-With-Us
- group: company
  title: ''
  type: Blog
  url: https://embarkvet.com/feed/
- group: company
  title: ''
  type: Blog
  url: https://embarkvet.com/resources/
created: '2026-07-03'
description: Embark Veterinary is a canine genomics and biotechnology company that sells at-home dog DNA test kits for breed identification, ancestry, and genetic health screening. Using a cheek-swab sample and a proprietary genotyping platform that analyzes over 200,000 genetic markers, Embark reports 400+ breeds, 270+ genetic health conditions, allergy risk, coat and trait predictions, a relative finder, and a breeder dashboard with a Pair Predictor tool. Embark is a direct-to-consumer service delivered through its website, mobile apps, and a research partner program (Cornell University, NIH, Morris Animal Foundation). As of this review it does not publish a documented public or partner developer API; results are consumed through Embark's own web/app dashboards, and customers can download their dog's raw genetic data file for personal use and sharing.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/embarkvet.png
layout: provider
modified: '2026-07-03'
name: Embark Veterinary
nav: Providers
network: true
overview: 'Embark Veterinary is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Canine Genomics, Dog DNA Test, Breed Identification, Genetic Health, and Direct to Consumer.


  Embark Veterinary''s developer surface includes support, engineering blog, and 6 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.4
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 5.4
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
screenshot: https://apis.io/screenshots/embarkvet/embarkvet-2026-07-25T213225.png
security:
- kind: domain-security
  name: Embark Veterinary Domain Security
  slug: embarkvet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: embarkvet
tags:
- Canine Genomics
- Dog DNA Test
- Breed Identification
- Genetic Health
- Direct to Consumer
- Pet Tech
website: https://embarkvet.com/
---
