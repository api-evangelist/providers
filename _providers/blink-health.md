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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/blink-health/security/blink-health-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/blink-health-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.blinkhealth.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/blink-health/security/blink-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blink-health-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/blink-health/well-known/blink-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blink-health-well-known.yml
- group: auth
  href: https://artifacts.apis.io/blink-health/well-known/blink-health-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/blink-health-security.txt
- group: operate
  title: ''
  type: Support
  url: https://www.blinkhealth.com/faq
- group: start
  title: ''
  type: Login
  url: https://www.blinkhealth.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.blinkhealth.com/legal
- group: company
  title: ''
  type: Website
  url: https://blinkhealth.com
- group: commercial
  href: https://artifacts.apis.io/blink-health/terms/blink-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blink-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blink-health/eligibility/blink-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blink-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/blink-health/ai-preferences/blink-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/blink-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/blink-health/data-license/blink-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/blink-health-data-license.yml
created: '2026-07-17'
description: Blink Health is a healthcare technology company that operates BlinkRx, a digital pharmacy platform connecting patients, prescribers, and pharmaceutical manufacturers to simplify prescription access, fulfillment, and affordability. The platform streamlines the path from a provider writing a prescription to a patient receiving medication at a transparent price, with copay support, home delivery, and manufacturer-sponsored programs. Backed by 8vc, Blink Health runs consumer-facing prescription-savings tools and a provider/pharma-facing BlinkRx offering. No public developer API program or documentation was found during enrichment; a live undocumented API host exists at api.blinkhealth.com.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/blink-health.png
layout: provider
modified: '2026-07-18'
name: Blink Health
nav: Providers
network: true
overview: 'Blink Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Pharmacy, Prescriptions, and Digital Health.


  Blink Health''s developer surface includes support and 12 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 12.1
      score: 12.5
      weight: 0.15
    base: 12.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.4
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 12.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.5
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blink-health/blink-health-2026-07-25T203321.png
security:
- kind: domain-security
  name: Blink Health Domain Security
  slug: blink-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Blink Health Vulnerability Disclosure
  slug: blink-health-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: blink-health
tags:
- Company
- Healthcare
- Pharmacy
- Prescriptions
- Digital Health
- Medication
- Health Tech
website: https://blinkhealth.com
---
