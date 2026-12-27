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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: documented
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
asyncapis:
- description: ''
  name: Ambassly Com Webhooks
  slug: ambassly-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/ambassly-com/plans/ambassly-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ambassly-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ambassly-com/asyncapi/ambassly-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ambassly-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/ambassly-com/conventions/ambassly-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ambassly-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/ambassly-com/conventions/ambassly-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ambassly-com-conventions.yml
- group: agent
  href: https://artifacts.apis.io/ambassly-com/llms/ambassly-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ambassly-com-llms.txt
- group: other
  href: https://artifacts.apis.io/ambassly-com/hosts/ambassly-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ambassly-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ambassly-com/vendors/ambassly-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ambassly-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://ambassly.com/docs/webhook-setup
- group: auth
  href: https://artifacts.apis.io/ambassly-com/security/ambassly-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ambassly-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ambassly.com/
- group: docs
  title: ''
  type: Documentation
  url: https://ambassly.com/docs
- group: company
  title: ''
  type: Blog
  url: https://ambassly.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://ambassly.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://ambassly.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ambassly.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ambassly.com/privacy
- group: commercial
  href: https://artifacts.apis.io/ambassly-com/terms/ambassly-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ambassly-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ambassly-com/privacy/ambassly-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ambassly-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ambassly-com/eligibility/ambassly-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ambassly-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ambassly-com/data-license/ambassly-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ambassly-com-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://ambassly.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: Ambassly provides affiliate management software for SaaS and developer tools, enabling creators to track referrals, commissions, and payouts with a full audit trail. The platform offers per‑content links, customizable commission structures, and no revenue caps, helping businesses grow through trusted affiliate programs.
image: https://ambassly.com/og.png
layout: provider
modified: '2026-11-01'
name: Ambassly
nav: Providers
network: true
overview: 'Ambassly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Affiliates, Software-as-a-Service, Marketing, Software, and Platform.


  The Ambassly catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Ambassly''s developer surface includes getting-started guide, documentation, engineering blog, pricing, signup flow, and 15 more developer resources.'
plans:
- name: Ambassly Plans Pricing
  plan_count: 3
  slug: ambassly-com-plans-pricing
random_paper: 24
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 35.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.78
  coverage:
    artifact_dirs: 18
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.8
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
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ambassly-com/ambassly-com-2026-12-08T192103.png
security:
- kind: domain-security
  name: Ambassly Domain Security
  slug: ambassly-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ambassly-com
tags:
- Affiliates
- Software-as-a-Service
- Marketing
- Software
- Platform
website: https://ambassly.com/
---
