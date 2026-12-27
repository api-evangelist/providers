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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.paradigmhealth.ai/
- group: company
  title: ''
  type: About
  url: https://www.paradigmhealth.ai/about
- group: start
  title: ''
  type: Login
  url: https://app.paradigm.inc/
- group: operate
  title: ''
  type: Support
  url: https://www.paradigmhealth.ai/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.paradigmhealth.ai/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://www.paradigmhealth.ai/security-privacy-program-overview
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.paradigmhealth.ai/security-privacy-program-overview
- group: auth
  href: https://artifacts.apis.io/paradigm-health/security/paradigm-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paradigm-health-domain-security.yml
- group: other
  href: https://artifacts.apis.io/paradigm-health/privacy/paradigm-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/paradigm-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/paradigm-health/compliance/paradigm-health-compliance.yml
  title: ''
  type: Attestations
  url: compliance/paradigm-health-compliance.yml
created: '2026-07-17'
description: Paradigm Health is an AI-native clinical trial platform connecting biopharma sponsors with a research-ready provider network spanning roughly 2,100 care locations across the United States. Founded in 2021 and headquartered in Columbus, Ohio, the company operates infrastructure implemented at healthcare provider organizations to make clinical research part of routine care. Its Study Conduct platform captures data directly from electronic health records and other structured and unstructured sources, algorithmically evaluates FDA-defined data points in real time, and transmits the critical safety and efficacy signals needed for regulatory determinations to trial sponsors and the FDA. Paradigm serves both trial sponsors (protocol optimization, feasibility and site selection, patient identification and enrollment, data collection and delivery, post-approval evidence) and research sites. The company acquired Flatiron Health's Clinical Research business, announced a research collaboration
  with the U.S. FDA, and is backed by ARCH Venture Partners, General Catalyst, and GV. Paradigm currently exposes no public API, developer portal, or SDK; this profile captures its identity, legal, and published security/compliance surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/paradigm-health.png
layout: provider
modified: '2026-07-20'
name: Paradigm Health
nav: Providers
network: true
overview: 'Paradigm Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Clinical Trials, Healthcare, Life Sciences, and Clinical Research.


  Paradigm Health''s developer surface includes support and 9 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 12.1
      score: 8.9
      weight: 0.15
    base: 13.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.36
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/paradigm-health/paradigm-health-2026-08-07T191359.png
security:
- kind: domain-security
  name: Paradigm Health Domain Security
  slug: paradigm-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Paradigm Health Trust Center
  slug: paradigm-health-trust-center
  summary_line: SOC 2 Type 2, HIPAA
slug: paradigm-health
tags:
- Company
- Clinical Trials
- Healthcare
- Life Sciences
- Clinical Research
- Health Data
- Artificial Intelligence
website: https://www.paradigmhealth.ai/
---
