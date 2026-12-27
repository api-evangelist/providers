---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for ticket intake and knowledge base management.
  name: AcornReply API
  slug: acornreply-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/acornreply-com/plans/acornreply-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/acornreply-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/acornreply-com/conformance/acornreply-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/acornreply-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/acornreply-com/llms/acornreply-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/acornreply-com-llms.txt
- group: other
  href: https://artifacts.apis.io/acornreply-com/hosts/acornreply-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/acornreply-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/acornreply-com/vendors/acornreply-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/acornreply-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://acornreply.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.acornreply.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://acornreply.com/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://acornreply.com/quickstart
- group: auth
  href: https://artifacts.apis.io/acornreply-com/authentication/acornreply-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/acornreply-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/acornreply-com/security/acornreply-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acornreply-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://acornreply.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://acornreply.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://acornreply.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://acornreply.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://acornreply.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://acornreply.com/signup
- group: start
  title: ''
  type: Login
  url: https://acornreply.com/signin
- group: company
  title: ''
  type: About
  url: https://acornreply.com/about
- group: commercial
  href: https://artifacts.apis.io/acornreply-com/terms/acornreply-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/acornreply-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/acornreply-com/privacy/acornreply-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/acornreply-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/acornreply-com/eligibility/acornreply-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/acornreply-com-eligibility.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://acornreply.com/api/mcp
  - status: 200
    url: https://acornreply.com/
  reason: partner-login
  state: gated
created: '2026-10-31'
description: AcornReply provides a support inbox solution for small teams, enabling them to receive customer messages via email, live chat, or API, and reply with AI‑assisted drafts in their own voice. The platform emphasizes simplicity, no ticket numbers, and quick setup, targeting teams of under ten who want to stay hands‑on with customer support.
image: https://acornreply.com/og-image.png?v=84b9ce52
layout: provider
modified: '2026-10-31'
name: AcornReply
nav: Providers
network: true
overview: 'AcornReply is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Support, Software-as-a-Service, Small Teams, Artificial Intelligence, and Customer Service.


  AcornReply''s developer surface includes support, getting-started guide, authentication, documentation, pricing, engineering blog, signup flow, and 15 more developer resources.'
plans:
- name: AcornReply Plans Pricing
  plan_count: 3
  slug: acornreply-com-plans-pricing
random_paper: 11
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 32.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.74
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.7
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/acornreply-com/acornreply-com-2026-12-08T090920.png
security:
- kind: authentication
  name: AcornReply Authentication
  slug: acornreply-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: AcornReply Domain Security
  slug: acornreply-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: acornreply-com
tags:
- Support
- Software-as-a-Service
- Small Teams
- Artificial Intelligence
- Customer Service
website: https://acornreply.com/
---
