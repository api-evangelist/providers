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
  url: https://ordr.net
- group: company
  title: ''
  type: About
  url: https://ordr.net/about
- group: build
  title: ''
  type: Integrations
  url: https://ordr.net/integrations
- group: company
  title: ''
  type: Blog
  url: https://ordr.net/blog
- group: operate
  title: ''
  type: Support
  url: https://ordr.net/support
- group: auth
  href: https://artifacts.apis.io/ordr/security/ordr-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ordr-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://ordr.net/trust-center
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ordr.net/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ordr.net/terms-of-service
- group: auth
  href: https://artifacts.apis.io/ordr/security/ordr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ordr-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ordr/well-known/ordr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ordr-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/ordr/terms/ordr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ordr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ordr/privacy/ordr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ordr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ordr/compliance/ordr-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ordr-compliance.yml
- group: other
  href: https://artifacts.apis.io/ordr/eligibility/ordr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ordr-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ordr/ai-preferences/ordr-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ordr-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ordr/data-license/ordr-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ordr-data-license.yml
created: '2026-07-17'
description: Ordr provides AI-powered security for connected devices, delivering a Cyber Asset Attack Surface Management (CAASM) platform that discovers, classifies, and secures IT, IoT, OT, and IoMT devices across enterprise networks. The platform combines device intelligence, risk and vulnerability management, network segmentation, and zero-trust enforcement to move organizations from visibility to action. Ordr integrates with existing security and networking infrastructure (Cisco, Palo Alto Networks, CrowdStrike, SentinelOne, Fortinet, Aruba, Juniper) and serves healthcare, manufacturing, financial services, government, and retail sectors. The company is headquartered in Santa Clara, California. This profile was surfaced as a portfolio company of Battery Ventures and enriched from Ordr's public web surface; Ordr does not publish a public developer API or developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ordr.png
layout: provider
modified: '2026-07-20'
name: Ordr
nav: Providers
network: true
overview: 'Ordr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cybersecurity, Connected Device Security, and IoT.


  Ordr''s developer surface includes engineering blog, support, and 15 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    base: 16.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.77
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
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
  previous_composite: 16.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ordr/ordr-2026-08-07T190918.png
security:
- kind: domain-security
  name: Ordr Domain Security
  slug: ordr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Ordr Trust Center
  slug: ordr-trust-center
  summary_line: SOC 2 Type 2, GDPR, CCPA
slug: ordr
tags:
- Company
- Security
- Cybersecurity
- Connected Device Security
- IoT
- OT Security
- IoMT
- Asset Intelligence
- CAASM
- Healthcare
- Network Segmentation
website: https://ordr.net
---
