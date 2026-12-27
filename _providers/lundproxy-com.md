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
  href: https://artifacts.apis.io/lundproxy-com/plans/lundproxy-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lundproxy-com-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/lundproxy-com/hosts/lundproxy-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lundproxy-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lundproxy-com/vendors/lundproxy-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lundproxy-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lundproxy.com/terms-conditions.html
- group: operate
  title: ''
  type: StatusPage
  url: https://www.lundproxy.com/status/
- group: start
  title: ''
  type: SignUp
  url: https://www.lundproxy.com/app/register.html?source=developer-trials&next=%2Fapp%2F%23overview
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lundproxy.com/privacy-policy.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lundproxy
- group: auth
  href: https://artifacts.apis.io/lundproxy-com/security/lundproxy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lundproxy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lundproxy.com
- group: operate
  title: ''
  type: Support
  url: https://www.lundproxy.com/contact.html
- group: docs
  title: ''
  type: Documentation
  url: https://www.lundproxy.com/ai-youtube-api.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lundproxy.com/pricing.html
coverage:
  checked: '2026-12-20'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or gRPC/WSDL contracts were found.
  evidence:
  - status: 200
    url: https://www.lundproxy.com/ru/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-19'
description: LundProxy provides unlimited residential and rotating proxy services for web scraping, AI data collection, and high‑bandwidth data transfers. Their platform offers managed APIs to retrieve public YouTube metadata, captions, and comments in batch, with webhook notifications for job completion. The service includes flexible pricing plans, global coverage, and dedicated support for developers integrating proxy infrastructure into their workflows.
image: https://www.lundproxy.com/assets/og-lundproxy-v2.png
layout: provider
modified: '2026-12-19'
name: LundProxy
nav: Providers
network: true
overview: 'LundProxy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Proxy, Web Scraping, Ai Data, YouTube API, and Residential.


  LundProxy''s developer surface includes signup flow, support, documentation, pricing, and 9 more developer resources.'
plans:
- name: LundProxy Plans Pricing
  plan_count: 9
  slug: lundproxy-com-plans-pricing
random_paper: 17
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 22.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.44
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
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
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
  name: LundProxy Domain Security
  slug: lundproxy-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lundproxy-com
tags:
- Proxy
- Web Scraping
- Ai Data
- YouTube API
- Residential
website: https://www.lundproxy.com
---
