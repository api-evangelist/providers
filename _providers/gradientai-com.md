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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/gradientai-com/llms/gradientai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gradientai-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/gradientai-com/well-known/gradientai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gradientai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gradientai-com/hosts/gradientai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gradientai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gradientai-com/vendors/gradientai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gradientai-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.gradientai.com/news/
- group: auth
  href: https://artifacts.apis.io/gradientai-com/security/gradientai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gradientai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gradientai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.gradientai.com/resources/
- group: company
  title: ''
  type: Blog
  url: https://www.gradientai.com/resources/
- group: operate
  title: ''
  type: Support
  url: https://www.gradientai.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gradientai.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gradientai.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/gradientai-com/terms/gradientai-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gradientai-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gradientai-com/privacy/gradientai-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gradientai-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gradientai-com/eligibility/gradientai-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gradientai-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/gradientai-com/data-license/gradientai-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gradientai-com-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: The company's website provides no public API documentation or machine‑readable specification.
  evidence:
  - status: 200
    url: https://www.gradientai.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Gradient Health provides AI-powered decision intelligence for insurers, helping them assess risk, manage claims, and improve profitability. Their platform leverages proprietary data and machine learning to deliver real‑world outcomes, offering solutions for health, property, and casualty insurance sectors, with over 300 enterprise deployments and a 95%+ client retention rate.
image: https://www.gradientai.com/wp-content/uploads/2026/06/take-risks-woman.jpg
layout: provider
modified: '2026-10-29'
name: Gradient Health
nav: Providers
network: true
overview: 'Gradient Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Insurance, Risk Management, and Healthcare.


  Gradient Health''s developer surface includes documentation, engineering blog, support, and 13 more developer resources.'
plans:
- name: Gradient Health Plans Pricing
  plan_count: 0
  slug: gradientai-com-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Gradient Health Rate Limits
  slug: gradientai-com-rate-limits
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 16.6
      score: 12.8
      weight: 0.15
    base: 14.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.36
  coverage:
    artifact_dirs: 27
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.4
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gradientai-com/gradientai-com-2026-11-03T133007.png
security:
- kind: authentication
  name: Gradient Health Authentication
  slug: gradientai-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Gradient Health Domain Security
  slug: gradientai-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gradientai-com
tags:
- Company
- Artificial Intelligence
- Insurance
- Risk Management
- Healthcare
- Technology
website: https://gradientai.com/
---
