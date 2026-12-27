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
  href: https://artifacts.apis.io/trisk-bio/security/trisk-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trisk-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.triskbio.com
created: '2026-07-17'
description: Trisk Bio is a preclinical AAV (adeno-associated virus) manufacturing partner / CDMO that develops bespoke, scalable processes for AAV gene therapies to enable affordable preclinical manufacturing. It supplies research-grade and non-human primate (NHP) study-grade vectors across capsid serotypes and transgenes, offering custom process development, high-throughput optimisation of a single transgene against multiple capsids, and purification and supply of partials as reference material. Backed by Matrix Partners, Trisk Bio is a healthtech / biomanufacturing company; at the time of this enrichment pass it publishes a marketing website but no public API, developer portal, or documentation surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trisk-bio.png
layout: provider
modified: '2026-07-21'
name: Trisk Bio
nav: Providers
network: true
overview: Trisk Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Biotechnology, Gene Therapy, and AAV Manufacturing.
random_paper: 36
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.0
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
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 4.0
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
screenshot: https://apis.io/screenshots/trisk-bio/trisk-bio-2026-09-02T164304.png
security:
- kind: domain-security
  name: Trisk Bio Domain Security
  slug: trisk-bio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trisk-bio
tags:
- Company
- Health Tech
- Biotechnology
- Gene Therapy
- AAV Manufacturing
- Biomanufacturing
- CDMO
- Preclinical
- Life Sciences
website: https://www.triskbio.com
---
