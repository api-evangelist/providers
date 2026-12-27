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
  url: http://www.contraline.com
- group: company
  title: ''
  type: Blog
  url: https://www.contraline.com/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.contraline.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.contraline.com/contact
- group: auth
  href: https://artifacts.apis.io/contraline/security/contraline-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/contraline-domain-security.yml
- group: other
  href: https://artifacts.apis.io/contraline/privacy/contraline-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/contraline-privacy-policy.yml
created: '2026-07-17'
description: Contraline is a clinical-stage biotechnology company developing non-hormonal, long-acting, reversible contraceptive options for men and couples. Its lead product, ADAM, is an investigational implant designed to provide long-lasting reversible contraception, and NES/T is a daily topical gel intended to pause sperm production. Backed by GV (Google Ventures), Contraline runs clinical trials and participant programs from its Charlottesville, Virginia base. Its products are investigational and have not been approved by the FDA. The company operates a marketing and clinical-trial website with no public developer program or API; this API Evangelist profile captures its web presence, privacy posture, and domain security for the network catalog.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/contraline.png
layout: provider
modified: '2026-07-18'
name: Contraline
nav: Providers
network: true
overview: 'Contraline is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Biotechnology, Contraception, and Reproductive Health.


  Contraline''s developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 8.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.69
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
  previous_composite: 7.7
  provenance: null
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
screenshot: https://apis.io/screenshots/contraline/contraline-2026-07-25T210339.png
security:
- kind: domain-security
  name: Contraline Domain Security
  slug: contraline-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: contraline
tags:
- Company
- Life Sciences
- Biotechnology
- Contraception
- Reproductive Health
- Medical Devices
- Clinical Trials
website: http://www.contraline.com
---
