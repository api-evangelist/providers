---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
  href: https://artifacts.apis.io/davosalestax-com/plans/davosalestax-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/davosalestax-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/davosalestax-com/llms/davosalestax-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/davosalestax-com-llms.txt
- group: other
  href: https://artifacts.apis.io/davosalestax-com/hosts/davosalestax-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/davosalestax-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/davosalestax-com/vendors/davosalestax-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/davosalestax-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.davosalestax.com/privacy-policy-davo-technologies/
- group: auth
  href: https://artifacts.apis.io/davosalestax-com/security/davosalestax-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/davosalestax-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.davosalestax.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.davosalestax.com/resources/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.davosalestax.com/pricing-benefits-davo-automated-sales-tax/
- group: operate
  title: ''
  type: Support
  url: https://www.davosalestax.com/support/
- group: start
  title: ''
  type: Portal
  url: https://portal.davosalestax.com
coverage:
  checked: '2026-11-16'
  detail: Provider only offers HTML integration pages without a machine‑readable OpenAPI, GraphQL, AsyncAPI or other contract.
  evidence:
  - status: 200
    url: https://www.davosalestax.com/integrations/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: DAVO by Avalara provides automated sales tax solutions for small businesses, handling tax calculation, filing, and payment. The platform integrates with POS systems and offers a free trial, then a subscription of $57.99 per month. It aims to simplify tax compliance, ensuring taxes are set aside daily and filed on time.
image: https://www.davosalestax.com/wp-content/uploads/2024/09/pos-system.png
layout: provider
modified: '2026-11-16'
name: DAVO Sales Tax
nav: Providers
network: true
overview: 'DAVO Sales Tax is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sales Tax, Automation, Small Business, and Avalara.


  DAVO Sales Tax''s developer surface includes documentation, pricing, support, developer portal, and 7 more developer resources.'
plans:
- name: DAVO Sales Tax Plans Pricing
  plan_count: 2
  slug: davosalestax-com-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 17.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.79
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DAVO Sales Tax Domain Security
  slug: davosalestax-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: davosalestax-com
tags:
- Company
- Sales Tax
- Automation
- Small Business
- Avalara
- Integration
website: https://www.davosalestax.com/
---
