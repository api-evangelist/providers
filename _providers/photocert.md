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
  type: Website
  url: https://photocert.co.uk/
- group: company
  title: ''
  type: About
  url: https://photocert.co.uk/about-us-photocert/
- group: company
  title: ''
  type: Blog
  url: https://photocert.co.uk/media/
- group: operate
  title: ''
  type: Support
  url: https://photocert.co.uk/media/media-contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://photocert.co.uk/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://uk.linkedin.com/company/photocert
- group: auth
  href: https://artifacts.apis.io/photocert/security/photocert-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/photocert-domain-security.yml
- group: other
  href: https://artifacts.apis.io/photocert/privacy/photocert-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/photocert-privacy-policy.yml
created: '2026-07-17'
description: Photocert is a London-based visual AI company (a Techstars portfolio company) that authenticates photos and videos at the point of capture to prevent fraud, waste, and abuse across insurance and enterprise visual-inspection workflows. Its platform detects AI-generated images and deepfakes at scale, certifies media with claimed 99.99% accuracy, and automates motor, content, and property (water-leak) insurance claims. Photocert markets REST APIs and SDKs plus a white-label claim/onboarding platform and a camera API component for image certification, though no public developer documentation, OpenAPI, or self-service portal is published — integration is arranged via sales/demo. This profile was added to the API Evangelist network from the Techstars portfolio and enriched with the honest public surface.
image: https://photocert.co.uk/wp-content/uploads/2025/10/Photocert-Heart-Home-1.gif
layout: provider
modified: '2026-07-20'
name: Photocert
nav: Providers
network: true
overview: 'Photocert is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Visual AI, Image Certification, Fraud Prevention, and Insurance.


  Photocert''s developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.91
      facet: regulatory
      mean: 16.6
      score: 3.9
      weight: 0.15
    base: 8.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.88
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 6.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/photocert/photocert-2026-09-02T151159.png
security:
- kind: domain-security
  name: Photocert Domain Security
  slug: photocert-domain-security
  summary_line: TLSv1.3 · DMARC
slug: photocert
tags:
- Company
- Visual AI
- Image Certification
- Fraud Prevention
- Insurance
- Insurtech
- Deepfake Detection
- Media Authentication
- Computer Vision
website: https://photocert.co.uk/
---
