---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/blixt/security/blixt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blixt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blixt.tech
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blixt.tech/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blixt.tech/services-store
- group: operate
  title: ''
  type: Support
  url: mailto:info@blixt.tech
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/blixttech/
- group: other
  href: https://artifacts.apis.io/blixt/privacy/blixt-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blixt-privacy-policy.yml
created: '2026-07-17'
description: BL!XT (Blixt) is a Swedish deep-tech company building intelligent, programmable power infrastructure that turns electrical distribution from analog systems into digitally controlled, software-defined platforms. Its products include ZERO, a solid-state current-control switchgear for circuit-level protection, monitoring, and automation; X-VERTER, a software-defined voltage conversion system with integrated energy storage; and THE ZONE, an AI-driven software intelligence layer that coordinates connected distribution devices for real-time analysis, failure prediction, and load balancing. BL!XT serves data centers, industrial manufacturing, maritime vessels, grid providers, and defense. Headquartered in Kista, Sweden and backed by Union Square Ventures. As of this enrichment pass the company publishes no public API or developer surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/blixt.png
layout: provider
modified: '2026-07-18'
name: Blixt
nav: Providers
network: true
overview: 'Blixt is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Power Infrastructure, Hardware, and Electrical Distribution.


  Blixt''s developer surface includes support and 6 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 13.2
      score: 5.0
      weight: 0.15
    base: 8.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.09
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 7.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blixt/blixt-2026-07-25T203329.png
security:
- kind: domain-security
  name: Blixt Domain Security
  slug: blixt-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: blixt
tags:
- Company
- Energy
- Power Infrastructure
- Hardware
- Electrical Distribution
- Deep Tech
- Data Center
- Sweden
website: https://blixt.tech
---
