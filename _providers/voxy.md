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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/voxy/hosts/voxy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/voxy-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://voxy.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://voxy.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.voxy.com/go/login
- group: company
  title: ''
  type: Blog
  url: https://voxy.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/voxy
- group: auth
  href: https://artifacts.apis.io/voxy/security/voxy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voxy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://voxy.com/
- group: commercial
  href: https://artifacts.apis.io/voxy/terms/voxy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/voxy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/voxy/privacy/voxy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/voxy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/voxy/eligibility/voxy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/voxy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/voxy/ai-preferences/voxy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/voxy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/voxy/data-license/voxy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/voxy-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://voxy.com/
  reason: no-developer-program
  state: none
created: '2026-10-24'
description: Voxy provides AI‑personalized corporate English training for global teams, offering live tutors 24/7, measurable ROI, and a platform that adapts to each learner’s needs. Founded to help businesses communicate confidently in English, Voxy combines language science with technology to deliver scalable, data‑driven language education for enterprises worldwide.
image: https://voxy.com/wp-content/uploads/2024/05/Voxy-Language-Training-for-Business-2.webp
layout: provider
modified: '2026-10-24'
name: Voxy
nav: Providers
network: true
overview: 'Voxy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Language Learning, Artificial Intelligence, Corporate Training, and Education.


  Voxy''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.57
      facet: regulatory
      mean: 18.4
      score: 7.9
      weight: 0.15
    base: 14.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.85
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/voxy/voxy-2026-11-03T145935.png
security:
- kind: domain-security
  name: Voxy Domain Security
  slug: voxy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: voxy
tags:
- Company
- Language Learning
- Artificial Intelligence
- Corporate Training
- Education
website: https://voxy.com/
---
