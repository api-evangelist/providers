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
  href: https://artifacts.apis.io/returnlogic/plans/returnlogic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/returnlogic-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/returnlogic/hosts/returnlogic-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/returnlogic-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.returnlogic.com/terms/
- group: start
  title: ''
  type: SignUp
  url: https://www.returnlogic.com/register-referral/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.returnlogic.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.returnlogic.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.returnlogic.com/company/press
- group: docs
  title: ''
  type: Documentation
  url: https://api.returnlogic.com/v1/docs
- group: company
  title: ''
  type: Blog
  url: https://www.returnlogic.com/blog/
- group: auth
  href: https://artifacts.apis.io/returnlogic/security/returnlogic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/returnlogic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.returnlogic.com
coverage:
  checked: '2026-12-20'
  detail: Provider docs are a JavaScript‑rendered SPA with no machine‑readable OpenAPI spec discovered.
  evidence:
  - status: 200
    url: https://www.returnlogic.com/integrations/api/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-20'
description: ReturnLogic provides returns management software for e‑commerce brands, offering automation, analytics, and white‑label solutions to streamline returns, refunds, exchanges, warranty handling, and customer experience. Their platform integrates with Shopify, BigCommerce and other storefronts, delivering tools such as a free return policy template, cost‑of‑returns calculator, and advanced reporting to help merchants reduce return rates and increase profitability.
image: https://www.returnlogic.com/wp-content/uploads/2023/09/Group-93@2x-1.png
layout: provider
modified: '2026-12-20'
name: Returnlogic
nav: Providers
network: true
overview: 'Returnlogic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Returns, E-Commerce, Automation, Analytics, and Integration.


  Returnlogic''s developer surface includes signup flow, pricing, documentation, engineering blog, and 7 more developer resources.'
plans:
- name: Returnlogic Plans Pricing
  plan_count: 3
  slug: returnlogic-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 19.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.67
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Returnlogic Domain Security
  slug: returnlogic-domain-security
  summary_line: TLSv1.3 · DMARC
slug: returnlogic
tags:
- Returns
- E-Commerce
- Automation
- Analytics
- Integration
website: https://www.returnlogic.com
---
