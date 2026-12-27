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
  url: https://cytovale.com
- group: operate
  title: ''
  type: Support
  url: https://cytovale.com/support/contact-information/
- group: company
  title: ''
  type: Blog
  url: https://cytovale.com/about/news-and-events/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cytovale.com/privacy-statement-us/
- group: auth
  title: ''
  type: Compliance
  url: https://cytovale.com/security-compliance/
- group: auth
  href: https://artifacts.apis.io/cytovale/security/cytovale-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cytovale-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cytovale/security/cytovale-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cytovale-domain-security.yml
- group: other
  href: https://artifacts.apis.io/cytovale/privacy/cytovale-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cytovale-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cytovale/compliance/cytovale-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cytovale-compliance.yml
created: '2026-07-17'
description: 'Cytovale is a San Francisco-based medical diagnostics company that develops early-detection technology for sepsis. Its flagship product, IntelliSep, is the first and only FDA-cleared in vitro diagnostic test for sepsis: it uses microfluidics, high-speed video, and computer-vision algorithms to measure the biophysical rigidity of tens of thousands of white blood cells, detecting the immune activation that signals sepsis risk and returning a risk stratification in roughly eight minutes. The test runs on the Cytovale System medical device in emergency-department settings. Cytovale is venture-backed by Norwest Venture Partners, Sands Capital, and the Global Health Investment Corporation. The company operates as a clinical/diagnostics device maker and does not currently publish a public developer API, SDK, or API documentation surface.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cytovale.png
layout: provider
modified: '2026-07-18'
name: Cytovale
nav: Providers
network: true
overview: 'Cytovale is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Diagnostics, Medical Devices, and Sepsis.


  Cytovale''s developer surface includes support, engineering blog, and 7 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 12.1
      score: 7.6
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.51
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cytovale/cytovale-2026-07-25T211106.png
security:
- kind: domain-security
  name: Cytovale Domain Security
  slug: cytovale-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Cytovale Trust Center
  slug: cytovale-trust-center
  summary_line: SOC 2, GDPR
slug: cytovale
tags:
- Company
- Healthcare
- Diagnostics
- Medical Devices
- Sepsis
- In Vitro Diagnostics
- Clinical
website: https://cytovale.com
---
