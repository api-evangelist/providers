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
  url: https://www.rupahealth.com/
- group: operate
  title: ''
  type: Support
  url: https://help.rupahealth.com/en/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.rupahealth.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.rupahealth.com/magazine
- group: commercial
  title: ''
  type: Pricing
  url: https://fullscript.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rupahealth.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rupahealth.com/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.rupahealth.com/security
- group: auth
  href: https://artifacts.apis.io/rupa-health/security/rupa-health-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rupa-health-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rupa-health/security/rupa-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rupa-health-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/rupa-health/terms/rupa-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rupa-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rupa-health/privacy/rupa-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rupa-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rupa-health/eligibility/rupa-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rupa-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rupa-health/ai-preferences/rupa-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rupa-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rupa-health/data-license/rupa-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rupa-health-data-license.yml
created: '2026-07-17'
description: Rupa Health (now a Fullscript company) is a healthcare platform that lets functional and root-cause medicine practitioners order, track, and receive results from specialty and functional lab tests across hundreds of lab companies through a single unified dashboard. It provides a lab test catalog, patient result portals, practitioner ordering and billing, phlebotomy coordination, and educational resources (Rupa University, the Root Cause Medicine podcast, and a lab reference guide). Rupa integrates with a range of EHR/EMR systems used by independent practitioners but does not publish a public developer API or developer portal at this time. Backed by Bessemer Venture Partners and Union Square Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rupa-health.png
layout: provider
modified: '2026-07-21'
name: Rupa Health
nav: Providers
network: true
overview: 'Rupa Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Lab Testing, Functional Medicine, and Diagnostics.


  Rupa Health''s developer surface includes support, engineering blog, pricing, and 12 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 12.1
      score: 17.6
      weight: 0.15
    base: 15.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.36
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 16.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rupa-health/rupa-health-2026-09-02T154216.png
security:
- kind: domain-security
  name: Rupa Health Domain Security
  slug: rupa-health-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Rupa Health Vulnerability Disclosure
  slug: rupa-health-vulnerability-disclosure
  summary_line: contact published
slug: rupa-health
tags:
- Company
- Healthcare
- Lab Testing
- Functional Medicine
- Diagnostics
- Health
- Practitioner Tools
website: https://www.rupahealth.com/
---
