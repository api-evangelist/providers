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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/unblurimg-net/plans/unblurimg-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unblurimg-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/unblurimg-net/conformance/unblurimg-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unblurimg-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/unblurimg-net/llms/unblurimg-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unblurimg-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/unblurimg-net/well-known/unblurimg-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unblurimg-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/unblurimg-net/hosts/unblurimg-net-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/unblurimg-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/unblurimg-net/vendors/unblurimg-net-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/unblurimg-net-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unblurimg.net/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://unblurimg.net/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unblurimg.net/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://unblurimg.net/pricing
- group: start
  title: ''
  type: Login
  url: https://unblurimg.net/sign-in
- group: company
  title: ''
  type: Blog
  url: https://unblurimg.net/blog
- group: auth
  href: https://artifacts.apis.io/unblurimg-net/security/unblurimg-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unblurimg-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unblurimg.net
- group: docs
  title: ''
  type: Documentation
  url: https://unblurimg.net/llms.txt
coverage:
  checked: '2026-12-23'
  detail: The provider's site returns 404 for /openapi.json and other spec URLs, and only HTML documentation is available.
  evidence:
  - status: 404
    url: https://unblurimg.net/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Unblur Image provides an online AI-powered service that sharpens blurry photos. Users upload a blurry image, receive a short blur report that identifies the cause—such as camera shake, missed focus, or motion—and the platform applies AI techniques to enhance the image, preserving framing and supporting PNG or JPG formats. The service offers a clear pricing model, a blog with usage tips, and documentation for developers via llms.txt. It aims to make photo restoration simple and accessible for anyone needing quick image improvement.
image: https://unblurimg.net/og.jpg
layout: provider
modified: '2026-12-23'
name: Unblur Image
nav: Providers
network: true
overview: 'Unblur Image is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Online Tool and Credit.


  Unblur Image''s developer surface includes support, pricing, engineering blog, documentation, and 11 more developer resources.'
plans:
- name: Unblur Image Plans Pricing
  plan_count: 3
  slug: unblurimg-net-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 22.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.29
  coverage:
    artifact_dirs: 10
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Unblur Image Domain Security
  slug: unblurimg-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: unblurimg-net
tags:
- Online Tool
- Credit
website: https://unblurimg.net
---
