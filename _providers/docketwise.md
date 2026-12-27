---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
  href: https://artifacts.apis.io/docketwise/plans/docketwise-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/docketwise-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/docketwise/llms/docketwise-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/docketwise-llms.txt
- group: auth
  href: https://artifacts.apis.io/docketwise/well-known/docketwise-supportcenter-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/docketwise-supportcenter-security.txt
- group: auth
  href: https://artifacts.apis.io/docketwise/well-known/docketwise-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/docketwise-support-security.txt
- group: agent
  href: https://artifacts.apis.io/docketwise/well-known/docketwise-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/docketwise-well-known.yml
- group: other
  href: https://artifacts.apis.io/docketwise/hosts/docketwise-hosts.yml
  title: ''
  type: Hosts
  url: hosts/docketwise-hosts.yml
- group: other
  href: https://artifacts.apis.io/docketwise/vendors/docketwise-vendors.yml
  title: ''
  type: Vendors
  url: vendors/docketwise-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.docketwise.com/en/
- group: auth
  title: ''
  type: Security
  url: https://www.docketwise.com/security/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.docketwise.com/events/onboarding/
- group: auth
  href: https://artifacts.apis.io/docketwise/security/docketwise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/docketwise-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://docketwise.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.docketwise.com/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://www.docketwise.com/developers/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.docketwise.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.docketwise.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.docketwise.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.docketwise.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/docketwise/terms/docketwise-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/docketwise-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/docketwise/eligibility/docketwise-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/docketwise-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/docketwise/ai-preferences/docketwise-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/docketwise-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/docketwise/data-license/docketwise-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/docketwise-data-license.yml
coverage:
  checked: '2026-10-28'
  detail: The developer portal provides only HTML pages without any OpenAPI, AsyncAPI, GraphQL, or other machine‑readable specifications.
  evidence:
  - status: 200
    url: https://www.docketwise.com/developers/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: Docketwise provides cloud-based immigration law practice management software, enabling attorneys to manage cases, clients, and documents efficiently. The platform offers tools for client intake, case tracking, document generation, and collaboration, helping firms streamline immigration workflows and improve client experiences.
image: https://media.ffycdn.net/us/affinipay/x1pDVJrynUxDwgKoUWHj.webp
layout: provider
modified: '2026-10-28'
name: Docketwise
nav: Providers
network: true
overview: 'Docketwise is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Immigration, Law, Software-as-a-Service, and Software.


  Docketwise''s developer surface includes support, getting-started guide, documentation, pricing, engineering blog, and 17 more developer resources.'
plans:
- name: Docketwise Plans Pricing
  plan_count: 3
  slug: docketwise-plans-pricing
random_paper: 34
score:
  band: thin
  composite: 27.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 27.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.64
  coverage:
    artifact_dirs: 15
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/docketwise/docketwise-2026-11-03T130839.png
security:
- kind: domain-security
  name: Docketwise Domain Security
  slug: docketwise-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: docketwise
tags:
- Company
- Immigration
- Law
- Software-as-a-Service
- Software
- Management
website: https://docketwise.com/
---
