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
- group: auth
  href: https://artifacts.apis.io/mabel/security/mabel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mabel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getmabel.com
- group: company
  title: ''
  type: Blog
  url: https://getmabel.com/blog
- group: operate
  title: ''
  type: Support
  url: https://getmabel.com/support
- group: start
  title: ''
  type: Login
  url: https://app.getmabel.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getmabel.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getmabel.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getmabel.com/legal/privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://app.drata.com/trust/9cba8bcd-0c38-11ee-865f-029d78a187d9
- group: auth
  title: ''
  type: Compliance
  url: https://getmabel.com/soc2-compliance
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getmabel
- group: commercial
  href: https://artifacts.apis.io/mabel/terms/mabel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mabel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mabel/privacy/mabel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mabel-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mabel/compliance/mabel-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mabel-compliance.yml
- group: other
  href: https://artifacts.apis.io/mabel/eligibility/mabel-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mabel-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mabel/ai-preferences/mabel-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mabel-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mabel/data-license/mabel-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mabel-data-license.yml
created: '2026-07-17'
description: 'Mabel is a healthcare technology company (Irvine, California; backed by 500 Global) that helps Medicare accountable care organizations (ACOs) enroll and engage beneficiaries. Its platform is a market leader in voluntary alignment, used by roughly one in three ACOs, and spans four core solutions: Voluntary Alignment (campaign execution, response processing, analytics, and compliance auditing for LEAD, ACO REACH, and GUIDE programs), Health Surveys (social determinants of health screenings, NPS, and custom surveys with CMS-formatted reporting), Beneficiary Notifications (compliance notices via email, mail, or SMS with audit-ready tracking), and Letters From Your Doctor (provider-based outreach for enrollment, surveys, and appointments). Mabel is HIPAA compliant and SOC 2 Type II certified. No public developer API or SDK surface is published at this time; this profile captures the company''s identity, compliance posture, and public web properties.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mabel.png
layout: provider
modified: '2026-07-20'
name: Mabel
nav: Providers
network: true
overview: 'Mabel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medicare, Accountable Care, and Voluntary Alignment.


  Mabel''s developer surface includes engineering blog, support, and 15 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 12.1
      score: 11.5
      weight: 0.15
    base: 20.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.91
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 19.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mabel/mabel-2026-07-25T225807.png
security:
- kind: domain-security
  name: Mabel Domain Security
  slug: mabel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Mabel Trust Center
  slug: mabel-trust-center
  summary_line: SOC 2 Type II, HIPAA
slug: mabel
tags:
- Company
- Healthcare
- Medicare
- Accountable Care
- Voluntary Alignment
- Beneficiary Engagement
- Compliance
- HIPAA
website: https://getmabel.com
---
