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
api_count: 1
apis:
- description: Lead411 API provides access to lead enrichment data. Documentation is listed but no public machine‑readable contract was found.
  name: Lead411 API
  slug: lead411-api
artifact_total: 3
common:
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lead411.com/privacy-policy/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lead411.com/
- group: commercial
  href: https://artifacts.apis.io/lead411-com/plans/lead411-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lead411-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/lead411-com/llms/lead411-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lead411-com-llms.txt
- group: other
  href: https://artifacts.apis.io/lead411-com/hosts/lead411-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lead411-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lead411-com/vendors/lead411-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lead411-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: http://web.lead411.com/login
- group: auth
  href: https://artifacts.apis.io/lead411-com/security/lead411-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lead411-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lead411.com/
- group: operate
  title: ''
  type: Support
  url: https://www.lead411.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.lead411.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lead411.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lead411.com/terms/
coverage:
  checked: '2026-11-15'
  detail: No public OpenAPI, AsyncAPI, GraphQL, or other contract was discovered despite documentation pages.
  evidence:
  - status: 404
    url: https://api.lead411.com/openapi.json
  - status: 404
    url: https://api.lead411.com/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: Lead411 provides a B2B leads database and sales intelligence platform for outbound teams. It offers verified email addresses, direct phone numbers, buyer intent data, and an API for lead enrichment. The service includes unlimited search plans, CRM integrations, and industry‑specific data across sectors such as finance, healthcare, and technology. Lead411 aims to help sales, marketing, and RevOps professionals accelerate revenue growth with real‑time verified contact data and growth intent signals.
image: https://www.lead411.com/wp-content/uploads/2025/04/Advanced-Search-on-Lead411-Platform.png
layout: provider
modified: '2026-11-15'
name: Lead411
nav: Providers
network: true
overview: 'Lead411 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include B2B, Sales, Marketing, Data, and Lead Enrichment.


  Lead411''s developer surface includes documentation, support, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Lead411 Plans Pricing
  plan_count: 5
  slug: lead411-com-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 22.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.88
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 20.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lead411-com/lead411-com-2026-12-08T224120.png
security:
- kind: domain-security
  name: Lead411 Domain Security
  slug: lead411-com-domain-security
  summary_line: TLSv1.3
slug: lead411-com
tags:
- B2B
- Sales
- Marketing
- Data
- Lead Enrichment
website: https://www.lead411.com/
---
