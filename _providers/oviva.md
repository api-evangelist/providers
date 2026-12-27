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
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/oviva/security/oviva-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/oviva-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://oviva.com/global/en/security/
- group: auth
  href: https://artifacts.apis.io/oviva/security/oviva-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oviva-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/oviva/security/oviva-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/oviva-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://oviva.com/global/en/data-protection-and-compliance/
- group: agent
  href: https://artifacts.apis.io/oviva/well-known/oviva-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oviva-well-known.yml
- group: auth
  href: https://artifacts.apis.io/oviva/well-known/oviva-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/oviva-security.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oviva.com/global/en/data-privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oviva.com/global/en/terms-and-conditions/
- group: company
  title: ''
  type: Website
  url: https://oviva.com/
- group: other
  href: https://artifacts.apis.io/oviva/compliance/oviva-compliance.yml
  title: ''
  type: Attestations
  url: compliance/oviva-compliance.yml
created: '2026-07-17'
description: Oviva is a European digital health company, founded in 2014, delivering personalized, dietitian-led care for people managing type 2 diabetes, obesity, and other diet-related conditions. It combines a mobile app for logging food, activity, and progress with human coaching from a network of 420+ dietitians, psychologists, and doctors, operating across the UK, Germany, and Switzerland and serving 900K+ people. Oviva is delivered as a regulated digital therapeutic (CE-marked, ISO 27001, NHS DTAC and CQC assessed) rather than through a public developer API; this profile captures its security, compliance, and legal surface. Backed by Partech.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/oviva.png
layout: provider
modified: '2026-07-20'
name: Oviva
nav: Providers
network: true
overview: Oviva is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Digital Health, Diabetes, and Weight Management.
random_paper: 29
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 12.1
      score: 22.2
      weight: 0.15
    base: 12.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.37
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 14.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 22.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/oviva/oviva-2026-08-07T191144.png
security:
- kind: domain-security
  name: Oviva Domain Security
  slug: oviva-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Oviva Vulnerability Disclosure
  slug: oviva-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Oviva Trust Center
  slug: oviva-trust-center
  summary_line: ISO 27001, Cyber Essentials, Cyber Essentials Plus, NHS Data Security and Protection Toolkit, NHS Digital Technology Assessment Criteria (DTAC), CQC Registered Provider, CE Marking (Medical Device Regulation)
slug: oviva
tags:
- Company
- Healthcare
- Digital Health
- Diabetes
- Weight Management
- Nutrition
- Digital Therapeutics
- Telehealth
website: https://oviva.com/
---
