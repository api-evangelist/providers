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
- group: company
  title: ''
  type: Website
  url: https://www.gohumanfirst.com/
- group: start
  title: ''
  type: Login
  url: https://app.gohumanfirst.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gohumanfirst.com/privacy-and-data-rights
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gohumanfirst.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.gohumanfirst.com/contact
- group: auth
  title: ''
  type: Compliance
  url: https://www.gohumanfirst.com/security/overview
- group: auth
  href: https://artifacts.apis.io/humanfirst/security/humanfirst-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/humanfirst-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://www.gohumanfirst.com/security/coordinated-vulnerability-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/humanfirst/security/humanfirst-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/humanfirst-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/humanfirst/security/humanfirst-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/humanfirst-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/humanfirst/llms/humanfirst-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/humanfirst-llms.txt
- group: commercial
  href: https://artifacts.apis.io/humanfirst/terms/humanfirst-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/humanfirst-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/humanfirst/compliance/humanfirst-compliance.yml
  title: ''
  type: Attestations
  url: compliance/humanfirst-compliance.yml
- group: other
  href: https://artifacts.apis.io/humanfirst/eligibility/humanfirst-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/humanfirst-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/humanfirst/ai-preferences/humanfirst-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/humanfirst-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/humanfirst/data-license/humanfirst-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/humanfirst-data-license.yml
created: '2026-07-17'
description: HumanFirst is a digital health measurement company whose Atlas platform helps clinical research and life-sciences teams evaluate, select, and operationalize sensor-based digital health technologies — wearables, connected devices, and digital biomarkers — for clinical trials and real-world evidence. Atlas curates a knowledge network of digital measures, connected devices, and the published evidence behind them so sponsors and CROs can choose fit-for-purpose measures. HumanFirst is now part of ICON plc and integrated into ICON's Digital Health Technologies (DHT) capabilities. The Atlas platform is delivered as an authenticated web application at app.gohumanfirst.com; the company does not currently publish a public developer API. This profile captures the company's public identity, security, and compliance posture for the API Evangelist network.
image: https://cdn.prod.website-files.com/62b4d0b7b1c828cbe3155f12/62b4d0b7b1c828d152155fa1_favicon-256x256.png
layout: provider
modified: '2026-07-19'
name: HumanFirst
nav: Providers
network: true
overview: 'HumanFirst is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Clinical Research, Digital Health, and Digital Biomarkers.


  HumanFirst''s developer surface includes support and 15 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 12.1
      score: 22.2
      weight: 0.15
    base: 18.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.29
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 20.3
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
screenshot: https://apis.io/screenshots/humanfirst/humanfirst-2026-07-25T221654.png
security:
- kind: domain-security
  name: HumanFirst Domain Security
  slug: humanfirst-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: HumanFirst Vulnerability Disclosure
  slug: humanfirst-vulnerability-disclosure
  summary_line: disclosure policy published
- kind: trust-center
  name: HumanFirst Trust Center
  slug: humanfirst-trust-center
  summary_line: SOC 2, GDPR, NIST CSF
slug: humanfirst
tags:
- Company
- Healthcare
- Clinical Research
- Digital Health
- Digital Biomarkers
- Wearables
- Clinical Trials
- Real-World Evidence
website: https://www.gohumanfirst.com/
---
