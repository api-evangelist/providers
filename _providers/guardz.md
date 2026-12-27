---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    cli: na
    consent_identity: signal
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Guardz provides a unified cybersecurity platform for MSPs; API details are not publicly documented.
  name: Guardz API
  slug: guardz-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/guardz/plans/guardz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/guardz-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/guardz/llms/guardz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/guardz-llms.txt
- group: auth
  href: https://artifacts.apis.io/guardz/well-known/guardz-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/guardz-support-security.txt
- group: agent
  href: https://artifacts.apis.io/guardz/well-known/guardz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/guardz-well-known.yml
- group: other
  href: https://artifacts.apis.io/guardz/hosts/guardz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/guardz-hosts.yml
- group: other
  href: https://artifacts.apis.io/guardz/vendors/guardz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/guardz-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://guardz.com/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://support.guardz.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://guardz.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://guardz.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.guardz.com/login
- group: company
  title: ''
  type: Blog
  url: https://guardz.com/blog/
- group: auth
  href: https://artifacts.apis.io/guardz/security/guardz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/guardz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://guardz.com
coverage:
  checked: '2026-12-03'
  detail: Main site loads content via JavaScript, preventing machine-readable discovery of API contracts.
  evidence:
  - status: 200
    url: https://guardz.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: Guardz provides a unified cybersecurity platform designed for Managed Service Providers (MSPs). It integrates identity, email, endpoint, browser, and cloud security into a single data fabric, offering agentic detection, automated remediation, and 24/7 MDR. The solution aims to simplify security operations, improve visibility across client environments, and accelerate business growth for MSPs.
image: https://guardz.com/wp-content/uploads/2025/08/Website-Platform-Thumbnail-1024x576.jpg
layout: provider
modified: '2026-12-02'
name: Guardz
nav: Providers
network: true
overview: 'Guardz is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, MSP, Unified Platform, and Agentic Detection.


  Guardz''s developer surface includes support, pricing, engineering blog, and 11 more developer resources.'
plans:
- name: Guardz Plans Pricing
  plan_count: 3
  slug: guardz-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 20.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.8
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/guardz/guardz-2026-12-08T213537.png
security:
- kind: domain-security
  name: Guardz Domain Security
  slug: guardz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: guardz
tags:
- Company
- Cybersecurity
- MSP
- Unified Platform
- Agentic Detection
website: https://guardz.com
---
