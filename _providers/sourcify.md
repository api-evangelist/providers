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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/sourcify/llms/sourcify-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sourcify-llms.txt
- group: other
  href: https://artifacts.apis.io/sourcify/hosts/sourcify-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sourcify-hosts.yml
- group: other
  href: https://artifacts.apis.io/sourcify/vendors/sourcify-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sourcify-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sourcify/security/sourcify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sourcify-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sourcify.com/
- group: company
  title: ''
  type: Blog
  url: https://sourcify.com/blog/
- group: start
  title: ''
  type: Login
  url: https://app.sourcify.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.sourcify.com/supplier/sign-up
- group: operate
  title: ''
  type: Support
  url: https://sourcify.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sourcify.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sourcify.com/terms/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.sourcify.com/llms.txt
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://sourcify.com/privacy-policy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://sourcify.com/privacy-policy/
coverage:
  checked: '2026-12-23'
  detail: Sourcify sells human-run managed manufacturing and sourcing services; its own site, llms.txt and Partner Network page route every offer to a discovery call, and neither sourcify.com nor its legacy supplier app at app.sourcify.com publishes API docs, a contract, an MCP server or an agent card.
  evidence:
  - status: 200
    url: https://sourcify.com/
  - status: 200
    url: https://www.sourcify.com/llms.txt
  - status: 200
    url: https://sourcify.com/partners/
  - status: 200
    url: https://app.sourcify.com/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Sourcify (Sourcify Incorporated, part of Izba Group, Davidson, North Carolina) is a relationship-based sourcing and manufacturing partner for ecommerce and consumer brands. Its core offer is Managed Manufacturing -- factory relationships, production and quality oversight, logistics and multi-factory coordination with local teams on the ground -- with Product Manufacturing, Fractional Sourcing, Factory Diversification and Sourcing Studies as entry points. It is a services business and publishes no public API or developer program.
image: https://sourcify.com/images/sourcify-blue.png
layout: provider
modified: '2026-12-23'
name: Sourcify
nav: Providers
network: true
overview: 'Sourcify is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, Sourcing, Supply Chain, and E-Commerce.


  Sourcify''s developer surface includes engineering blog, signup flow, support, and 11 more developer resources.'
plans:
- name: Sourcify Plans Pricing
  plan_count: 0
  slug: sourcify-plans-pricing
random_paper: 4
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.77
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sourcify Domain Security
  slug: sourcify-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sourcify
tags:
- Company
- Manufacturing
- Sourcing
- Supply Chain
- E-Commerce
- Consumer Products
website: https://www.sourcify.com/
---
