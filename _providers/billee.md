---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
- group: commercial
  title: ''
  type: Pricing
  url: https://billee.ai/vacant-cost-recovery
- group: commercial
  href: https://artifacts.apis.io/billee/plans/billee-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/billee-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://billee.ai/articles
- group: agent
  href: https://artifacts.apis.io/billee/llms/billee-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/billee-llms.txt
- group: other
  href: https://artifacts.apis.io/billee/hosts/billee-hosts.yml
  title: ''
  type: Hosts
  url: hosts/billee-hosts.yml
- group: other
  href: https://artifacts.apis.io/billee/vendors/billee-vendors.yml
  title: ''
  type: Vendors
  url: vendors/billee-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.billee.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.billee.ai/privacy
- group: auth
  href: https://artifacts.apis.io/billee/security/billee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/billee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://billee.ai/
- group: commercial
  href: https://artifacts.apis.io/billee/terms/billee-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/billee-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/billee/privacy/billee-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/billee-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/billee/eligibility/billee-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/billee-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/billee/ai-preferences/billee-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/billee-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/billee/data-license/billee-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/billee-data-license.yml
coverage:
  checked: '2026-09-28'
  detail: OpenAPI spec endpoints on api.billee.ai return 404, and no documentation host provides a machine‑readable contract.
  evidence:
  - status: 404
    url: https://api.billee.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-28'
description: Billee is a full-service utility management platform for multifamily owners and operators. It combines white‑glove service with AI‑powered automation to handle billing, vacant cost recovery, vendor management, meter monitoring, ESG reporting, and more, delivering accurate utility billing, cost reduction, and operational efficiency across property portfolios.
image: https://cdn.prod.website-files.com/69439062b357b63debfb5fcf/6965e9da07c5e6dd797871c1_Billee-OG_2026.jpg
layout: provider
modified: '2026-10-06'
name: Billee
nav: Providers
network: true
overview: 'Billee is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Utility, Billing, Artificial Intelligence, and Multifamily.


  Billee''s developer surface includes pricing, engineering blog, and 13 more developer resources.'
plans:
- name: Billee Plans Pricing
  plan_count: 0
  slug: billee-plans-pricing
random_paper: 21
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 13.2
      score: 7.6
      weight: 0.15
    base: 14.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.24
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 7.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/billee/billee-2026-10-11T102202.png
security:
- kind: domain-security
  name: Billee Domain Security
  slug: billee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: billee
tags:
- Company
- Utility
- Billing
- Artificial Intelligence
- Multifamily
website: https://billee.ai/
---
