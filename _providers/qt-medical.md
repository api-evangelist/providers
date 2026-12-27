---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.qtmedical.com/en
- group: operate
  title: ''
  type: Support
  url: https://www.qtmedical.com/en/contact
- group: docs
  title: ''
  type: Documentation
  url: https://www.qtmedical.com/en/downloads
- group: company
  title: ''
  type: Blog
  url: https://www.qtmedical.com/en/page-categories/blog
- group: start
  title: ''
  type: Login
  url: https://dashboard.qtmedical.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.qtmedical.com/en/term
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.qtmedical.com/en/privacy
- group: auth
  href: https://artifacts.apis.io/qt-medical/conformance/qt-medical-conformance.yml
  title: ''
  type: Compliance
  url: conformance/qt-medical-conformance.yml
- group: design
  href: https://artifacts.apis.io/qt-medical/conformance/qt-medical-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qt-medical-conformance.yml
- group: agent
  href: https://artifacts.apis.io/qt-medical/llms/qt-medical-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qt-medical-llms.txt
- group: commercial
  href: https://artifacts.apis.io/qt-medical/plans/qt-medical-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qt-medical-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/qt-medical/rate-limits/qt-medical-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/qt-medical-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/qt-medical/security/qt-medical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qt-medical-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/qt-medical/terms/qt-medical-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/qt-medical-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/qt-medical/privacy/qt-medical-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/qt-medical-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/qt-medical/eligibility/qt-medical-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/qt-medical-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/qt-medical/ai-preferences/qt-medical-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/qt-medical-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/qt-medical/data-license/qt-medical-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/qt-medical-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: QT Medical advertises "API available for EMR integration*** (Extra fee)" on its own PCA 500 page and an ADK for telehealth partners on its telehealth applications page, but ships no developer portal, no API reference and no machine-readable contract — both are obtained only by contacting sales@qtmedical.com, and the documented default EMR path is a manually uploaded PDF report.
  evidence:
  - status: 200
    url: https://qtmedical.com/en-gb/PCA_500
  - status: 200
    url: https://www.qtmedical.com/en/applications/others
  - status: 404
    url: https://dashboard.qtmedical.com/openapi.json
  - status: 404
    url: https://www.qtmedical.com/.well-known/agent-card.json
  - status: 404
    url: https://www.qtmedical.com/llms.txt
  reason: sales-gate
  state: gated
created: '2026-08-26'
description: QT Medical, Inc. is a Diamond Bar, California medical device company building the PCA 500, an FDA-cleared, hospital-quality wireless 12-lead electrocardiogram (ECG) recorder for professional and personal use, paired with the patented QHeart prepositioned electrode sensor, QT ECG mobile and Windows applications, and a HIPAA- and GDPR-compliant cloud (the QTM Dashboard) where recorded ECGs are stored, reviewed and shared. The PCA 500 carries 510(k) clearances for adult, pediatric and acute-care use and additional clearances from CE, Japan PMDA, Australia TGA and Health Canada. QT Medical advertises an API for EMR integration and an ADK for telehealth partners embedding ECG capture in their own mobile applications, but publishes no developer portal, no API reference and no machine-readable contract; both are obtained through its sales team.
image: https://www.qtmedical.com/frontend/images/logo.png
layout: provider
modified: '2026-08-26'
name: QT Medical
nav: Providers
network: true
overview: 'QT Medical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Medical Devices, and ECG.


  QT Medical''s developer surface includes support, documentation, engineering blog, and 15 more developer resources.'
plans:
- name: QT Medical Plans Pricing
  plan_count: 0
  slug: qt-medical-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: QT Medical Rate Limits
  slug: qt-medical-rate-limits
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 12.1
      score: 16.1
      weight: 0.15
    base: 20.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.36
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 21.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    - jurisdiction: US
      standard: hitech
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/qt-medical/qt-medical-2026-09-02T152546.png
security:
- kind: domain-security
  name: QT Medical Domain Security
  slug: qt-medical-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: qt-medical
tags:
- Company
- Health
- Healthcare
- Medical Devices
- ECG
- Cardiology
- Remote Patient Monitoring
- Telehealth
- HIPAA
- Digital Health
website: https://www.qtmedical.com/en
---
