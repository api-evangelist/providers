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
  url: https://brightinsight.com
- group: company
  title: ''
  type: Blog
  url: https://brightinsight.com/blog
- group: operate
  title: ''
  type: Support
  url: https://brightinsight.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://brightinsight.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://brightinsight.com/standards-regulations-and-certifications
- group: auth
  title: ''
  type: TrustCenter
  url: https://brightinsight.com/standards-regulations-and-certifications
- group: design
  href: https://artifacts.apis.io/brightinsight/conformance/brightinsight-conformance.yml
  title: ''
  type: Conformance
  url: conformance/brightinsight-conformance.yml
- group: auth
  href: https://artifacts.apis.io/brightinsight/security/brightinsight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brightinsight-domain-security.yml
- group: other
  href: https://artifacts.apis.io/brightinsight/privacy/brightinsight-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brightinsight-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brightinsight/compliance/brightinsight-compliance.yml
  title: ''
  type: Attestations
  url: compliance/brightinsight-compliance.yml
created: '2026-07-17'
description: BrightInsight is a regulated digital health platform for biopharma and medtech. Its cloud-based, microservices platform captures, transmits and analyzes data from CE-marked and FDA-regulated medical devices, combination products, apps and Software as a Medical Device (SaMD) in compliance with global security, privacy and regulatory requirements. The platform integrates with 400+ medical devices across 50+ manufacturers, connects to EHRs in 500+ U.S. provider networks, and is available in 48 countries. Founded in 2017 (formerly Flex Digital Health) and based in Alviso, California, BrightInsight is used by top biopharma and medtech companies to build and launch commercial regulated digital health solutions. It is a sales-led enterprise platform with no public developer portal or public API; integration is delivered under managed engagements.
image: https://www.brightinsight.com/images/social-media-image.jpg
layout: provider
modified: '2026-07-18'
name: BrightInsight
nav: Providers
network: true
overview: 'BrightInsight is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Digital Health, Medical Technology, and Biopharma.


  BrightInsight''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 12.1
      score: 13.1
      weight: 0.15
    base: 14.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.51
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
    contract_governance: 18.2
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
  previous_composite: 14.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brightinsight/brightinsight-2026-07-25T203847.png
security:
- kind: domain-security
  name: BrightInsight Domain Security
  slug: brightinsight-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: BrightInsight Trust Center
  slug: brightinsight-trust-center
  summary_line: ISO/IEC 27001, ISO 13485, HITRUST CSF, HIPAA, GDPR, IEC 62304, IEC 82304-1, EU Medical Device Regulation (MDR), CE Mark, Medical Device Single Audit Program (MDSAP), HDS (Hebergeur de Donnees de Sante), Privacy Shield
slug: brightinsight
tags:
- Company
- Healthcare
- Digital Health
- Medical Technology
- Biopharma
- Software as a Medical Device
- Medical Devices
- Regulated
- Compliance
website: https://brightinsight.com
---
