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
  url: https://hiddenlevel.com
- group: company
  title: ''
  type: About
  url: https://hiddenlevel.com/about
- group: operate
  title: ''
  type: Support
  url: https://hiddenlevel.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://hiddenlevel.com/thought-leadership
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hiddenlevel.com/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://hiddenlevel.com/security-trust
- group: auth
  title: ''
  type: Compliance
  url: https://hiddenlevel.com/security-trust
- group: auth
  href: https://artifacts.apis.io/hidden-level/security/hidden-level-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hidden-level-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hidden-level/security/hidden-level-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hidden-level-trust-center.yml
- group: other
  href: https://artifacts.apis.io/hidden-level/privacy/hidden-level-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hidden-level-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hidden-level/compliance/hidden-level-compliance.yml
  title: ''
  type: Attestations
  url: compliance/hidden-level-compliance.yml
created: '2026-07-17'
description: Hidden Level is a U.S.-based defense and aerospace technology company that turns radio-frequency (RF) activity into trusted airspace intelligence. Its passive RF sensing platform detects and tracks unmanned aerial systems (drones) and other activity across air, ground, sea, and space domains without requiring emitters or heavy on-site infrastructure. Hidden Level packages this as hardware sensor platforms, software platforms, and data platforms serving defense and military, critical infrastructure protection, homeland security, and public safety customers. The company hosts its platform on AWS with least-privilege access, MFA, and TLS 1.3 API communications, aligns corporate controls to NIST SP 800-171, and emphasizes U.S. design and manufacturing. Backed by Costanoa Ventures. This API Evangelist profile tracks Hidden Level's public web and security surface; the company does not currently publish a public developer portal, API reference, or SDKs.
image: https://cdn.prod.website-files.com/66fb792788c588b422dd6257/672d06af98766a4adb275d2c_Hidden-Level-Home.png
layout: provider
modified: '2026-07-19'
name: Hidden Level
nav: Providers
network: true
overview: 'Hidden Level is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defense, Aerospace, Airspace Awareness, and Counter-UAS.


  Hidden Level''s developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.67
  coverage:
    artifact_dirs: 7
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
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hidden-level/hidden-level-2026-07-25T221144.png
security:
- kind: domain-security
  name: Hidden Level Domain Security
  slug: hidden-level-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Hidden Level Trust Center
  slug: hidden-level-trust-center
  summary_line: FIPS 140, FIPS 186-5, NIST SP 800-171, TLS 1.3
slug: hidden-level
tags:
- Company
- Defense
- Aerospace
- Airspace Awareness
- Counter-UAS
- Drone Detection
- RF Sensing
- Critical Infrastructure
- Public Safety
- Security
website: https://hiddenlevel.com
---
