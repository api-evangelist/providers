---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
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
  score: 2.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/xund/hosts/xund-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xund-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://xund.ai/press
- group: other
  title: ''
  type: Leadership
  url: https://xund.ai/sites/default/files/styles/600x400/public/bilder/ueber_uns/team/bogi.png?itok=rwe-kP05
- group: auth
  href: https://artifacts.apis.io/xund/security/xund-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xund-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xund.ai/
- group: company
  title: ''
  type: Blog
  url: https://xund.ai/news-insights
- group: operate
  title: ''
  type: Support
  url: https://xund.ai/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xund.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xund.ai/terms-of-use
- group: commercial
  href: https://artifacts.apis.io/xund/terms/xund-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/xund-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/xund/privacy/xund-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/xund-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/xund/eligibility/xund-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/xund-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/xund/ai-preferences/xund-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/xund-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/xund/data-license/xund-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/xund-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: No API documentation or machine‑readable specification was found on the provider's website or API host.
  evidence:
  - status: 404
    url: https://xund.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Xund provides AI-powered health assessment tools that help users identify chronic disease risks early, offering personalized recommendations and seamless connections to preventive services. Their platform includes products such as Health Check, Symptom Check, and Illness Check, enabling healthcare providers to deliver real value to patients through data-driven insights and risk profiling.
image: https://xund.ai/themes/custom/images/meta_image.png
layout: provider
modified: '2026-10-29'
name: Xund
nav: Providers
network: true
overview: 'Xund is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Artificial Intelligence, Healthcare, Diagnostics, and Risk Assessment.


  Xund''s developer surface includes engineering blog, support, and 12 more developer resources.'
plans:
- name: Xund Plans Pricing
  plan_count: 0
  slug: xund-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: Xund Rate Limits
  slug: xund-rate-limits
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 12.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.24
  coverage:
    artifact_dirs: 28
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
    developer_ergonomics: 7.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.2
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/xund/xund-2026-11-03T150313.png
security:
- kind: authentication
  name: Xund Authentication
  slug: xund-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Xund Domain Security
  slug: xund-domain-security
  summary_line: TLSv1.3 · DMARC
slug: xund
tags:
- Health
- Artificial Intelligence
- Healthcare
- Diagnostics
- Risk Assessment
website: https://xund.ai/
---
