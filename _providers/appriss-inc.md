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
  href: https://artifacts.apis.io/appriss-inc/security/appriss-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appriss-inc-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/appriss-inc/security/appriss-inc-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/appriss-inc-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trustportal.apprissretail.com/
- group: company
  title: ''
  type: Website
  url: https://apprissretail.com/
- group: company
  title: ''
  type: Blog
  url: https://apprissretail.com/resources/
- group: operate
  title: ''
  type: Support
  url: https://apprissretail.com/talk-with-us/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/appriss
- group: commercial
  title: ''
  type: TermsOfService
  url: https://apprissretail.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://apprissretail.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://apprissretail.com/the-takeback/
- group: commercial
  href: https://artifacts.apis.io/appriss-inc/terms/appriss-inc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/appriss-inc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/appriss-inc/privacy/appriss-inc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/appriss-inc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/appriss-inc/eligibility/appriss-inc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/appriss-inc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/appriss-inc/ai-preferences/appriss-inc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/appriss-inc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/appriss-inc/data-license/appriss-inc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/appriss-inc-data-license.yml
created: '2026-07-17'
description: 'Appriss Inc. was a Louisville, Kentucky data and analytics holding company whose business units were broken up in 2021: Appriss Insights was sold to Equifax in a $1.825 billion deal, and Appriss Health was rebranded as the independent company Bamboo Health. The surviving Appriss Retail business (apprissretail.com) is an AI-powered retail loss-prevention platform that helps retailers combat total retail loss across in-store and online channels through returns-fraud prevention, shrink and exception analytics, and case and audit management. Its products include Appriss Engage (returns and claims management), Appriss Secure (shrink and exception analytics), Appriss Incident (case and audit management), and the Sidekick AI collaborator. Appriss Retail publishes no public developer API program — its APIS Online portal is an authenticated Asset Protection Information System (customer login), not a developer API surface.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/appriss-inc.png
layout: provider
modified: '2026-07-18'
name: Appriss
nav: Providers
network: true
overview: 'Appriss is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, Loss Prevention, Returns Management, and Fraud Prevention.


  Appriss'' developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 15.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.83
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 15.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/appriss-inc/appriss-inc-2026-07-25T200834.png
security:
- kind: domain-security
  name: Appriss Domain Security
  slug: appriss-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Appriss Trust Center
  slug: appriss-inc-trust-center
  summary_line: ISO/IEC 27001, GDPR, CCPA, PIPEDA
slug: appriss-inc
tags:
- Company
- Retail
- Loss Prevention
- Returns Management
- Fraud Prevention
- Analytics
- Retail Technology
website: https://apprissretail.com/
---
