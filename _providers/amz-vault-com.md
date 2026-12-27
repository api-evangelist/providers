---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
  score: 20.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides programmatic access to settlement-accurate Amazon P&L and PPC data.
  name: AMZ Vault API
  slug: amz-vault-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/amz-vault-com/plans/amz-vault-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amz-vault-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/amz-vault-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/amz-vault-com/llms/amz-vault-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amz-vault-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/amz-vault-com/well-known/amz-vault-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amz-vault-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/amz-vault-com/hosts/amz-vault-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amz-vault-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/amz-vault-com/vendors/amz-vault-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amz-vault-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.amz-vault.com/security
- group: start
  title: ''
  type: Login
  url: https://www.amz-vault.com/login
- group: auth
  href: https://artifacts.apis.io/amz-vault-com/security/amz-vault-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amz-vault-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.amz-vault.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.amz-vault.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.amz-vault.com/field-guide
- group: operate
  title: ''
  type: Support
  url: https://www.amz-vault.com/help
- group: company
  title: ''
  type: Blog
  url: https://www.amz-vault.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.amz-vault.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.amz-vault.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.amz-vault.com/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://www.amz-vault.com/docs
- group: commercial
  href: https://artifacts.apis.io/amz-vault-com/terms/amz-vault-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amz-vault-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amz-vault-com/privacy/amz-vault-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amz-vault-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amz-vault-com/eligibility/amz-vault-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amz-vault-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/amz-vault-com/data-license/amz-vault-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amz-vault-com-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: Documentation is publicly available but no machine‑readable OpenAPI/GraphQL/AsyncAPI spec is published.
  evidence:
  - status: 200
    url: https://www.amz-vault.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: AMZ Vault provides settlement-accurate Amazon profit-and-loss (P&L) reporting and full-funnel PPC management, powered by a native AI connection. The platform offers fee-level drill-down P&L, campaign builder, automation with approval gates, and a flat $49 pricing with no percent-of-spend fees. Users can try the whole platform without signup, access detailed analytics, and manage Amazon advertising efficiently.
image: https://www.amz-vault.com/static/og-demo-today.jpg?v=e4b6a454
layout: provider
modified: '2026-11-01'
name: AMZ Vault
nav: Providers
network: true
overview: 'AMZ Vault is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, E-Commerce, Amazon, PPC, and Artificial Intelligence.


  AMZ Vault''s developer surface includes documentation, getting-started guide, support, engineering blog, pricing, API reference, and 16 more developer resources.'
plans:
- name: AMZ Vault Plans Pricing
  plan_count: 1
  slug: amz-vault-com-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: AMZ Vault Rate Limits
  slug: amz-vault-com-rate-limits
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 29.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.74
  coverage:
    artifact_dirs: 29
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.2
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.7
  provenance:
    conformance: unknown
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/amz-vault-com/amz-vault-com-2026-12-08T192157.png
security:
- kind: authentication
  name: AMZ Vault Authentication
  slug: amz-vault-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: AMZ Vault Domain Security
  slug: amz-vault-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: amz-vault-alexa-listing-optimizer
  slug: amz-vault-com-amz-vault-alexa-listing-optimizer
  url: https://artifacts.apis.io/amz-vault-com/skills/amz-vault-com-amz-vault-alexa-listing-optimizer.md
- name: amz-vault-alexa-ppc-optimizer
  slug: amz-vault-com-amz-vault-alexa-ppc-optimizer
  url: https://artifacts.apis.io/amz-vault-com/skills/amz-vault-com-amz-vault-alexa-ppc-optimizer.md
slug: amz-vault-com
tags:
- Finance
- E-Commerce
- Amazon
- PPC
- Artificial Intelligence
- Software-as-a-Service
website: https://www.amz-vault.com/
---
