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
  href: https://artifacts.apis.io/breathe-technologies/security/breathe-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/breathe-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.breathetechnologies.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.breathetechnologies.com/privacy-policy/
created: '2026-07-17'
description: Breathe Technologies, Inc. is a California-based medical device company that develops wearable and continuous ventilation systems for patients with chronic respiratory insufficiency and neuromuscular disease. Its flagship Life2000 Ventilation System is an FDA-cleared, ultra-lightweight ventilator that adapts from a stationary compressor to a wearable device, supporting both acute and chronic respiratory failure in home and institutional settings. Breathe Technologies is a Kleiner Perkins portfolio company and is now part of the Hillrom family (acquired by Baxter), with the Life2000 system distributed under Baxter respiratory care. This is a hardware medical device manufacturer with no public developer, API, or programmatic integration surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/breathe-technologies.png
layout: provider
modified: '2026-07-18'
name: Breathe Technologies
nav: Providers
network: true
overview: Breathe Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Devices, Ventilators, and Respiratory Care.
random_paper: 20
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 12.1
      score: 3.7
      weight: 0.15
    base: 5.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.42
  coverage:
    artifact_dirs: 2
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Breathe Technologies Domain Security
  slug: breathe-technologies-domain-security
  summary_line: DMARC
slug: breathe-technologies
tags:
- Company
- Healthcare
- Medical Devices
- Ventilators
- Respiratory Care
- Home Care
- Medical Hardware
website: https://www.breathetechnologies.com/
---
