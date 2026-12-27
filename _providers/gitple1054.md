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
  href: https://artifacts.apis.io/gitple1054/plans/gitple1054-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gitple1054-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/gitple1054/hosts/gitple1054-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gitple1054-hosts.yml
- group: build
  href: https://artifacts.apis.io/gitple1054/packages/gitple1054-packages.yml
  title: ''
  type: SDKs
  url: packages/gitple1054-packages.yml
- group: build
  href: https://artifacts.apis.io/gitple1054/packages/gitple1054-packages.yml
  title: ''
  type: Packages
  url: packages/gitple1054-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gitple
- group: auth
  href: https://artifacts.apis.io/gitple1054/security/gitple1054-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gitple1054-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gitple.io
- group: docs
  title: ''
  type: Documentation
  url: https://gitple.io/ko
- group: docs
  title: ''
  type: APIReference
  url: https://gitple.io/ko
- group: start
  title: ''
  type: GettingStarted
  url: https://gitple.io/ko/use-case
- group: commercial
  title: ''
  type: Pricing
  url: https://gitple.io/ko/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gitple.io/ko/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gitple.io/ko/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://gitple.io/ko/blog-news
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gitple.io
coverage:
  checked: '2026-12-02'
  detail: Provider's documentation site https://gitple.io/ko returns HTML but no machine‑readable OpenAPI, GraphQL or other contract.
  evidence:
  - status: 200
    url: https://gitple.io/ko
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Gitple provides an omni‑channel customer contact solution featuring AI‑driven chatbots, live chat, and messaging integration. Their platform enables businesses to automate support, capture leads, and deliver seamless customer experiences across web, mobile, and social channels. The service emphasizes quick setup, scalability, and compliance with security standards such as ISMS‑P, offering features like encrypted data storage, IP whitelisting, and detailed audit logs.
image: https://gitple.io/wp-content/uploads/2020/02/general-썸네일.png
layout: provider
modified: '2026-12-02'
name: Gitple
nav: Providers
network: true
overview: 'Gitple is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Customer Service, Chatbots, Omnichannel, and Artificial Intelligence.


  Gitple''s developer surface includes documentation, API reference, getting-started guide, pricing, engineering blog, and 10 more developer resources.'
plans:
- name: Gitple Plans Pricing
  plan_count: 3
  slug: gitple1054-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 17.9
      score: 6.9
      weight: 0.15
    base: 16.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.64
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gitple1054/gitple1054-2026-12-08T212423.png
security:
- kind: domain-security
  name: Gitple Domain Security
  slug: gitple1054-domain-security
  summary_line: TLSv1.3
slug: gitple1054
tags:
- Company
- Customer Service
- Chatbots
- Omnichannel
- Artificial Intelligence
website: https://gitple.io
---
