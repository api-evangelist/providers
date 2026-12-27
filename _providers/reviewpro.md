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
- description: ReviewPro provides a reputation management platform for hotels, offering tools to monitor and respond to guest reviews.
  name: ReviewPro Reputation API
  slug: reviewpro-reputation-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/reviewpro/conformance/reviewpro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reviewpro-conformance.yml
- group: other
  href: https://artifacts.apis.io/reviewpro/hosts/reviewpro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reviewpro-hosts.yml
- group: other
  href: https://artifacts.apis.io/reviewpro/vendors/reviewpro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reviewpro-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shijigroup.com/legal/legal-notice
- group: operate
  title: ''
  type: Support
  url: https://www.shijigroup.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shijigroup.com/legal/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.shijigroup.com/login
- group: auth
  href: https://artifacts.apis.io/reviewpro/security/reviewpro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reviewpro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shijigroup.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.shijigroup.com/reviewpro-reputation
- group: start
  title: ''
  type: GettingStarted
  url: https://www.shijigroup.com/reviewpro-reputation/features
coverage:
  checked: '2026-11-17'
  detail: The provider's documentation page does not expose any machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://www.shijigroup.com/reviewpro-reputation
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: ReviewPro is a Shiji Group product that helps hotels manage their online reputation and guest satisfaction. The platform provides tools for monitoring reviews, responding to guest feedback, and gaining insights to improve service quality. It includes training, webinars, and a 24/7 support center, targeting hospitality operators seeking to enhance their brand perception and drive loyalty.
image: https://cdn.prod.website-files.com/66b375ec7b45c39ab5ac7c6d/6790c6ccc0284e052513924a_shiji.jpg
layout: provider
modified: '2026-11-16'
name: ReviewPro
nav: Providers
network: true
overview: 'ReviewPro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hospitality, Reputation Management, Software-as-a-Service, and Reviews.


  ReviewPro''s developer surface includes support, documentation, getting-started guide, and 8 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 15.1
      score: 16.5
      weight: 0.15
    base: 18.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.76
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 18.8
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ReviewPro Domain Security
  slug: reviewpro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: reviewpro
tags:
- Company
- Hospitality
- Reputation Management
- Software-as-a-Service
- Reviews
website: https://shijigroup.com/
---
