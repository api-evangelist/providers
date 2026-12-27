---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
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
    mcp_server: documented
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
  score: 10.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/topicals/llms/topicals-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/topicals-llms.txt
- group: agent
  href: https://artifacts.apis.io/topicals/well-known/topicals-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/topicals-well-known.yml
- group: other
  href: https://artifacts.apis.io/topicals/hosts/topicals-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/topicals-hosts.yml
- group: other
  href: https://artifacts.apis.io/topicals/vendors/topicals-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/topicals-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.lever.co/
- group: auth
  href: https://artifacts.apis.io/topicals/security/topicals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/topicals-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mytopicals.com
- group: operate
  title: ''
  type: Support
  url: https://mytopicals.com/pages/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://mytopicals.com/pages/faq
- group: company
  title: ''
  type: About
  url: https://mytopicals.com/pages/about
- group: start
  title: ''
  type: Login
  url: https://mytopicals.com/account
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mytopicals.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mytopicals.com/policies/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://jobs.lever.co/topicalsrx
created: '2026-12-23'
description: Topicals is a skincare brand selling science-backed, shade-inclusive products for chronic skin conditions such as dark spots, hyperpigmentation and acne, and it also does mental health advocacy. It sells direct to consumers through its Shopify-powered store at mytopicals.com, where it offers subscriptions, rewards and a store locator. It does not publish a public developer API.
image: https://mytopicals.com/favicon.png
layout: provider
modified: '2026-12-24'
name: Topicals
nav: Providers
network: true
overview: 'Topicals is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Skincare, Beauty, Consumer Goods, and E-Commerce.


  Topicals'' developer surface includes documentation, support, and 12 more developer resources.'
plans:
- name: Topicals Plans Pricing
  plan_count: 0
  slug: topicals-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Topicals Rate Limits
  slug: topicals-rate-limits
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 14.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.53
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Topicals Domain Security
  slug: topicals-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: topicals
tags:
- Company
- Skincare
- Beauty
- Consumer Goods
- E-Commerce
- Direct to Consumer
- Health
website: https://mytopicals.com
---
