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
- description: Rootz developer dashboard (no public machine‑readable API contract found)
  name: Rootz API
  slug: rootz-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/rootz-global/mcp/rootz-global-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/rootz-global-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/rootz-global/plans/rootz-global-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rootz-global-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/rootz-global/llms/rootz-global-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rootz-global-llms.txt
- group: other
  href: https://artifacts.apis.io/rootz-global/hosts/rootz-global-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rootz-global-hosts.yml
- group: other
  title: ''
  type: Leadership
  url: https://rootz.global/team
- group: docs
  title: ''
  type: Documentation
  url: https://dev.rootz.global/
- group: auth
  href: https://artifacts.apis.io/rootz-global/security/rootz-global-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rootz-global-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rootz.global/
- group: company
  title: ''
  type: Blog
  url: https://rootz.global/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rootz.global/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rootz.global/terms
- group: commercial
  href: https://artifacts.apis.io/rootz-global/terms/rootz-global-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rootz-global-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rootz-global/privacy/rootz-global-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rootz-global-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rootz-global/eligibility/rootz-global-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rootz-global-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rootz-global/ai-preferences/rootz-global-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rootz-global-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rootz-global/data-license/rootz-global-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rootz-global-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: All attempted OpenAPI endpoints (e.g., https://dashboard.rootz.global/openapi.json) returned HTML pages, not a machine‑readable spec.
  evidence:
  - status: 200
    url: https://dashboard.rootz.global/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: 'Rootz builds Measured AI: a quality system for the AI factory that consumes the output of TCG standards and confidential compute. Every AI output gets a stated quality level, a measured origin, and a signed owner — so a buyer can know which model, on which machine, under whose signed instruction, produced a given answer.'
image: https://rootz.global/assets/rootz-logo.svg
layout: provider
modified: '2026-10-29'
name: rootz-global
nav: Providers
network: true
overview: 'rootz-global is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Quality, Data Ownership, and Confidential Computing.


  rootz-global''s developer surface includes documentation, engineering blog, and 14 more developer resources.'
plans:
- name: rootz-global Plans Pricing
  plan_count: 7
  slug: rootz-global-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: rootz-global Rate Limits
  slug: rootz-global-rate-limits
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 20.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.72
  coverage:
    artifact_dirs: 29
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.7
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rootz-global/rootz-global-2026-11-03T142406.png
security:
- kind: authentication
  name: rootz-global Authentication
  slug: rootz-global-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: rootz-global Domain Security
  slug: rootz-global-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: rootz-global
tags:
- Company
- Artificial Intelligence
- Quality
- Data Ownership
- Confidential Computing
website: https://rootz.global/
---
