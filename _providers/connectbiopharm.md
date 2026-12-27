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
    consent_identity: signal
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
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/connectbiopharm/security/connectbiopharm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/connectbiopharm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.connectbiopharma.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.connectbiopharma.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.connectbiopharma.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.connectbiopharma.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.connectbiopharma.com/news-media
- group: commercial
  href: https://artifacts.apis.io/connectbiopharm/terms/connectbiopharm-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/connectbiopharm-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/connectbiopharm/privacy/connectbiopharm-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/connectbiopharm-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/connectbiopharm/eligibility/connectbiopharm-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/connectbiopharm-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/connectbiopharm/data-license/connectbiopharm-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/connectbiopharm-data-license.yml
created: '2026-07-17'
description: Connect Biopharma is a clinical-stage biopharmaceutical company headquartered in San Diego, California, dedicated to transforming care for patients with inflammatory diseases such as asthma and COPD. Its lead drug candidate, rademikibart (CBP-201), is an antibody targeting IL-4Ra in Phase 2 clinical development for acute asthma and COPD exacerbations. Surfaced as a portfolio company of the venture firm Qiming and added to the API Evangelist network, the company operates in the pharmaceutical and biotechnology sector and publishes no public developer portal, API, or technical documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/connectbiopharm.png
layout: provider
modified: '2026-07-18'
name: Connect Biopharma
nav: Providers
network: true
overview: 'Connect Biopharma is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biopharmaceutical, Pharmaceuticals, Biotechnology, and Clinical Stage.


  Connect Biopharma''s developer surface includes support, engineering blog, and 8 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 12.1
      score: 9.6
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.53
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/connectbiopharm/connectbiopharm-2026-07-25T210301.png
security:
- kind: domain-security
  name: Connect Biopharma Domain Security
  slug: connectbiopharm-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: connectbiopharm
tags:
- Company
- Biopharmaceutical
- Pharmaceuticals
- Biotechnology
- Clinical Stage
- Inflammatory Diseases
- Respiratory
- Asthma
- COPD
website: https://www.connectbiopharma.com
---
