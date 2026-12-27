---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    mcp_server: verified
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
  score: 10.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Colaunched AI (access gated behind login).
  name: Colaunched API
  slug: colaunched-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/colaunched-ai/mcp/colaunched-ai-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/colaunched-ai-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/colaunched-ai/plans/colaunched-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/colaunched-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/colaunched-ai/llms/colaunched-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/colaunched-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/colaunched-ai/hosts/colaunched-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/colaunched-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/colaunched-ai/vendors/colaunched-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/colaunched-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.colaunched.ai/login
- group: auth
  href: https://artifacts.apis.io/colaunched-ai/security/colaunched-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/colaunched-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://colaunched.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.colaunched.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://colaunched.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://colaunched.ai/docs
- group: operate
  title: ''
  type: Support
  url: https://colaunched.ai/contact
- group: company
  title: ''
  type: Blog
  url: https://colaunched.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://colaunched.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://colaunched.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://colaunched.ai/privacy/
- group: commercial
  href: https://artifacts.apis.io/colaunched-ai/terms/colaunched-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/colaunched-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/colaunched-ai/privacy/colaunched-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/colaunched-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/colaunched-ai/eligibility/colaunched-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/colaunched-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/colaunched-ai/ai-preferences/colaunched-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/colaunched-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/colaunched-ai/data-license/colaunched-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/colaunched-ai-data-license.yml
coverage:
  checked: '2026-10-30'
  detail: API reference at https://app.colaunched.ai/api redirects to a login page, preventing access to documentation.
  evidence:
  - status: 307
    url: https://app.colaunched.ai/api
  reason: customer-only-docs
  state: gated
created: '2026-10-29'
description: Colaunched is a platform that surfaces business ideas derived from real public demand, scores them for feasibility, timing, market gap, and personal fit, and provides a ninety‑day launch plan with verified first‑revenue milestones. Users can explore ideas, receive detailed scoring, and access AI‑assisted tools such as Claude and ChatGPT to evaluate and execute concepts.
image: https://colaunched.ai/og.png
layout: provider
modified: '2026-10-29'
name: colaunched-ai
nav: Providers
network: true
overview: 'colaunched-ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Business, Startups, Idea-Generation, and Market Research.


  colaunched-ai''s developer surface includes documentation, API reference, support, engineering blog, pricing, and 16 more developer resources.'
plans:
- name: colaunched-ai Plans Pricing
  plan_count: 3
  slug: colaunched-ai-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: colaunched-ai Rate Limits
  slug: colaunched-ai-rate-limits
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 20.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.47
  coverage:
    artifact_dirs: 29
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.5
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/colaunched-ai/colaunched-ai-2026-11-03T124825.png
security:
- kind: authentication
  name: colaunched-ai Authentication
  slug: colaunched-ai-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: colaunched-ai Domain Security
  slug: colaunched-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: colaunched-ai
tags:
- Company
- Business
- Startups
- Idea-Generation
- Market Research
website: https://colaunched.ai/
---
