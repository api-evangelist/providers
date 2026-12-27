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
- group: other
  href: https://artifacts.apis.io/mbiomics/hosts/mbiomics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mbiomics-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mbiomics.com/privacy
- group: auth
  href: https://artifacts.apis.io/mbiomics/security/mbiomics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mbiomics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mbiomics.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.mbiomics.com
  reason: no-developer-program
  state: none
created: '2026-12-15'
description: Mbiomics GmbH designs and develops complex Live Biotherapeutic Products (LBPs) leveraging the gut microbiome to create therapeutic solutions for severe and chronic diseases. Their platform combines proprietary precision analytics, patient insights, and advanced microbial consortia engineering to restore healthy microbial ecosystems, aiming to address disease heterogeneity and improve patient outcomes across multiple indications.
image: https://framerusercontent.com/images/aT3XCxvJoiwZ3Jg8roKe2n1LVVs.png
layout: provider
modified: '2026-12-15'
name: Mbiomics
nav: Providers
network: true
overview: Mbiomics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Microbiome, Therapeutics, Live Biotherapeutic Products, and Health Tech.
random_paper: 11
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 12.1
      score: 6.3
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.65
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mbiomics Domain Security
  slug: mbiomics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mbiomics
tags:
- Biotechnology
- Microbiome
- Therapeutics
- Live Biotherapeutic Products
- Health Tech
website: https://www.mbiomics.com
---
