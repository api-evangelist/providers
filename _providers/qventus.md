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
  url: https://www.qventus.com/
- group: company
  title: ''
  type: Blog
  url: https://www.qventus.com/resources/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.qventus.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.qventus.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.qventus.com/privacy-policy/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.qventus.com/
- group: auth
  href: https://artifacts.apis.io/qventus/security/qventus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qventus-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/qventus/terms/qventus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/qventus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/qventus/privacy/qventus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/qventus-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/qventus/compliance/qventus-compliance.yml
  title: ''
  type: Attestations
  url: compliance/qventus-compliance.yml
- group: other
  href: https://artifacts.apis.io/qventus/eligibility/qventus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/qventus-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/qventus/ai-preferences/qventus-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/qventus-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/qventus/data-license/qventus-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/qventus-data-license.yml
created: '2026-07-17'
description: Qventus is a healthcare technology company that provides an AI-powered automation platform for hospital operations. Its "AI teammates" combine machine learning, generative AI, and behavioral science to streamline care-coordination workflows across surgical growth and operating-room utilization, perioperative and pre-admission-testing coordination, inpatient capacity and discharge planning, and care-gap and coding automation. Qventus sells to health systems and hospitals as a B2B SaaS product and does not currently publish a public developer API, developer portal, or SDKs; this profile is maintained in the API Evangelist network as a company record. It was surfaced as a portfolio company of Bessemer Venture Partners, Mayfield, Norwest Venture Partners, and Y Combinator.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/qventus.png
layout: provider
modified: '2026-07-20'
name: Qventus
nav: Providers
network: true
overview: 'Qventus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health IT, Hospital Operations, and Artificial Intelligence.


  Qventus'' developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 12.1
      score: 11.7
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.68
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 14.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/qventus/qventus-2026-09-02T152723.png
security:
- kind: domain-security
  name: Qventus Domain Security
  slug: qventus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Qventus Trust Center
  slug: qventus-trust-center
  summary_line: trust center published
slug: qventus
tags:
- Company
- Healthcare
- Health IT
- Hospital Operations
- Artificial Intelligence
- Automation
- Care Coordination
website: https://www.qventus.com/
---
