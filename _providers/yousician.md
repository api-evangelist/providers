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
  href: https://artifacts.apis.io/yousician/security/yousician-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/yousician-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/yousician/well-known/yousician-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/yousician-security.txt
- group: agent
  href: https://artifacts.apis.io/yousician/well-known/yousician-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yousician-well-known.yml
- group: other
  href: https://artifacts.apis.io/yousician/hosts/yousician-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yousician-hosts.yml
- group: other
  href: https://artifacts.apis.io/yousician/vendors/yousician-vendors.yml
  title: ''
  type: Vendors
  url: vendors/yousician-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://yousician.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://yousician.com/privacy-notice
- group: company
  title: ''
  type: Newsroom
  url: https://yousician.com/press
- group: company
  title: ''
  type: Blog
  url: https://yousician.com/blog
- group: auth
  href: https://artifacts.apis.io/yousician/security/yousician-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/yousician-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/yousician/security/yousician-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yousician-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yousician.com
- group: commercial
  href: https://artifacts.apis.io/yousician/terms/yousician-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/yousician-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/yousician/privacy/yousician-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/yousician-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/yousician/eligibility/yousician-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/yousician-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/yousician/ai-preferences/yousician-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/yousician-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/yousician/data-license/yousician-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/yousician-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://account.yousician.com/mcp
  - status: 200
    url: https://yousician.com
  reason: no-developer-program
  state: none
created: '2026-10-24'
description: Yousician is a fun, interactive music learning platform that helps users of all ages learn guitar, piano, ukulele, bass, and singing through a gamified experience with thousands of popular songs, personalized lessons, real-time feedback, and progress tracking, making music education engaging and accessible.
image: https://assets.yousician.com/app/uploads/2020/10/29174702/cropped-seo-image2-1.jpg
layout: provider
modified: '2026-10-24'
name: Yousician
nav: Providers
network: true
overview: 'Yousician is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Music, Education, Learning, Gaming, and Platform.


  Yousician''s developer surface includes engineering blog and 16 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.69
      facet: regulatory
      mean: 18.4
      score: 23.0
      weight: 0.15
    base: 14.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.84
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 60.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Yousician Domain Security
  slug: yousician-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Yousician Vulnerability Disclosure
  slug: yousician-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: yousician
tags:
- Music
- Education
- Learning
- Gaming
- Platform
- Company
website: https://yousician.com
---
