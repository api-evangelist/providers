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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.counselhealth.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.counselhealth.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.counselhealth.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/counsel-health
- group: company
  title: ''
  type: Blog
  url: https://www.counselhealth.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.counselhealth.com/
- group: operate
  title: ''
  type: Support
  url: mailto:support@counselhealth.com
- group: start
  title: ''
  type: SignUp
  url: https://app.counselhealth.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.counselhealth.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.counselhealth.com/privacy-policy
- group: design
  href: https://artifacts.apis.io/counsel-health/lifecycle/counsel-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/counsel-health-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/counsel-health/well-known/counsel-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/counsel-health-well-known.yml
- group: auth
  href: https://artifacts.apis.io/counsel-health/well-known/counsel-health-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/counsel-health-security.txt
- group: auth
  href: https://artifacts.apis.io/counsel-health/security/counsel-health-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/counsel-health-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://api.counselhealth.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/counsel-health/security/counsel-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/counsel-health-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/counsel-health/terms/counsel-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/counsel-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/counsel-health/privacy/counsel-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/counsel-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/counsel-health/eligibility/counsel-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/counsel-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/counsel-health/ai-preferences/counsel-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/counsel-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/counsel-health/data-license/counsel-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/counsel-health-data-license.yml
created: '2026-07-17'
description: Counsel Health is a telemedicine company multiplying the world's healthcare capacity by pairing an AI medical assistant with board-certified physicians delivered through chat. Individuals get free AI medical guidance and can connect with a licensed doctor for a flat $29 per consultation, seven days a week, for urgent care, primary care support, medication refills, lab testing, and health-record management. Counsel also ships an embedded product — a WebView / iFrame surface plus a server-side Counsel API — that partners integrate into their own applications, documented at docs.counselhealth.com with example apps published on GitHub. Backed by GV (Google Ventures).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/counsel-health.png
layout: provider
modified: '2026-07-18'
name: Counsel Health
nav: Providers
network: true
overview: 'Counsel Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Healthcare, Telehealth, and Primary Care.


  Counsel Health''s developer surface includes documentation, engineering blog, support, signup flow, and 17 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 12.1
      score: 16.6
      weight: 0.15
    base: 20.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.99
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 28.6
  previous_composite: 21.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/counsel-health/counsel-health-2026-07-25T210505.png
security:
- kind: domain-security
  name: Counsel Health Domain Security
  slug: counsel-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Counsel Health Vulnerability Disclosure
  slug: counsel-health-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: counsel-health
tags:
- Company
- Life Sciences
- Healthcare
- Telehealth
- Primary Care
- Artificial Intelligence
- Embedded API
- Digital Health
website: https://www.counselhealth.com
---
