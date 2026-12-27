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
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/distro/vendors/distro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/distro-vendors.yml
- group: agent
  href: https://artifacts.apis.io/distro/llms/distro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/distro-llms.txt
- group: other
  href: https://artifacts.apis.io/distro/hosts/distro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/distro-hosts.yml
- group: build
  href: https://artifacts.apis.io/distro/integrations/distro-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/distro-integration-edges.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.github.com/en/github-cli/github-cli/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.distro.app/
- group: auth
  href: https://artifacts.apis.io/distro/security/distro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/distro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://distro.app
- group: company
  title: ''
  type: Blog
  url: https://distro.app/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://distro.app/implementation-and-pricing
- group: start
  title: ''
  type: Login
  url: https://platform.distro.app/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://distro.app/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://distro.app/privacy-policy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://distro.app/llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/distro-ai-app
created: '2026-12-15'
description: Distro is an AI sales platform built for wholesale distributors and manufacturers' representatives. Its AI agents handle quote automation and order entry, configure-price-quote (CPQ), plan and spec takeoffs, rep- and customer-facing product and order-status questions, and accounts payable invoice matching. Distro sits on top of the ERP a distributor already runs (such as Prophet 21, Eclipse and Infor) as the sales layer, serving HVAC, PHCP/PVF, electrical and industrial MRO distribution. The company is backed by Y Combinator. No public developer API is documented; its docs host (docs.distro.app) and support portal (support.distro.app) require sign-in.
image: https://framerusercontent.com/assets/cLol9ZNcKZn1ypJL25WydVNE.png
layout: provider
modified: '2026-12-15'
name: Distro
nav: Providers
network: true
overview: 'Distro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Sales Automation, Wholesale Distribution, and CPQ.


  Distro''s developer surface includes getting-started guide, documentation, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: Distro Plans Pricing
  plan_count: 0
  slug: distro-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Distro Rate Limits
  slug: distro-rate-limits
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 15.1
      score: 10.8
      weight: 0.15
    base: 17.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.8
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
  facets:
    access_clarity: 36.2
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
  previous_composite: 16.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Distro Domain Security
  slug: distro-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: distro
tags:
- Company
- Artificial Intelligence
- Sales Automation
- Wholesale Distribution
- CPQ
- Quoting
- Order Entry
- Accounts Payable
website: https://distro.app
---
