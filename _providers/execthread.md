---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://execthread.com/press
- group: auth
  href: https://artifacts.apis.io/execthread/security/execthread-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/execthread-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.execthread.com/
- group: start
  title: ''
  type: Login
  url: https://www.execthread.com/login
- group: operate
  title: ''
  type: Support
  url: https://www.execthread.com/member-faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.execthread.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.execthread.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/execthread/terms/execthread-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/execthread-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/execthread/privacy/execthread-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/execthread-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/execthread/eligibility/execthread-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/execthread-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/execthread/ai-preferences/execthread-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/execthread-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/execthread/data-license/execthread-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/execthread-data-license.yml
created: '2026-07-17'
description: ExecThread is a selective, invitation-based network where successful executives discreetly share confidential, recruiter-led job opportunities with one another that are not posted on public job boards. The membership platform matches vetted senior professionals with unadvertised executive-level roles, offers executive branding services and resume review, and runs a points-based referral economy for members who contribute opportunities. Founded as a private career marketplace, it has been recognized on the Inc. 5000 and by the Financial Times. It is catalogued in the API Evangelist network as a portfolio company of Canaan Partners; it exposes no public API or developer surface as of this profile.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/execthread.png
layout: provider
modified: '2026-10-06'
name: Execthread
nav: Providers
network: true
overview: 'Execthread is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Executive Search, Job, Recruiting, and Careers.


  Execthread''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 18.8
      score: 9.6
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.36
  coverage:
    artifact_dirs: 10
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
  previous_composite: 13.4
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/execthread/execthread-2026-07-25T213851.png
security:
- kind: domain-security
  name: Execthread Domain Security
  slug: execthread-domain-security
  summary_line: TLSv1.3 · DMARC
slug: execthread
tags:
- Company
- Executive Search
- Job
- Recruiting
- Careers
- Talent
- Networking
- Human Resources
website: https://www.execthread.com/
---
