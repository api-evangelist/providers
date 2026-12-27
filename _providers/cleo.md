---
access_model:
  confidence: high
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/cleo/rate-limits/cleo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cleo-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/cleo/security/cleo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cleo-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cleo-ai
- group: company
  title: ''
  type: Website
  url: https://web.meetcleo.com/
- group: company
  title: ''
  type: Blog
  url: https://web.meetcleo.com/blog
- group: operate
  title: ''
  type: Help Center
  url: https://web.meetcleo.com/faqs/en/
- group: operate
  title: ''
  type: Support
  url: https://web.meetcleo.com/faqs/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://web.meetcleo.com/page/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://web.meetcleo.com/page/term-conditions
- group: commercial
  title: ''
  type: Pricing
  url: https://web.meetcleo.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/meetcleo
- group: agent
  href: https://artifacts.apis.io/cleo/well-known/cleo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cleo-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cleo/authentication/cleo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cleo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cleo/scopes/cleo-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cleo-scopes.yml
- group: design
  href: https://artifacts.apis.io/cleo/conformance/cleo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cleo-conformance.yml
- group: build
  href: https://artifacts.apis.io/cleo/packages/cleo-packages.yml
  title: ''
  type: Packages
  url: packages/cleo-packages.yml
- group: design
  href: https://artifacts.apis.io/cleo/lifecycle/cleo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cleo-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/cleo/plans/cleo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cleo-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/cleo/llms/cleo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cleo-llms.txt
- group: other
  href: https://artifacts.apis.io/cleo/privacy/cleo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cleo-privacy-policy.yml
created: '2025-03-01'
description: Cleo is an AI-powered personal finance assistant delivered through a chat interface in iOS and Android apps. The platform helps consumers budget, track spending across linked bank accounts, set savings goals, and access features such as Cleo Wallet (savings), Cleo Cover (cash advance), and Cleo Builder (credit-building). Cleo connects to user bank accounts using Plaid for read-only transaction access and does not currently publish a public, third-party developer API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cleo.png
layout: provider
modified: '2026-09-05'
name: Cleo
nav: Providers
network: true
overview: 'Cleo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Banking, Budgeting, Cash Advance, and Consumer Finance.


  Cleo''s developer surface includes engineering blog, support, pricing, authentication, and 16 more developer resources.'
plans:
- name: Cleo Plans Pricing
  plan_count: 3
  slug: cleo-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Cleo Rate Limits
  slug: cleo-rate-limits
scopes:
- name: Cleo Scopes
  scope_count: 3
  slug: cleo-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.41
      facet: regulatory
      mean: 20.4
      score: 23.1
      weight: 0.15
    base: 23.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.53
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 23.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 23.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cleo/cleo-2026-08-07T180001.png
security:
- kind: authentication
  name: Cleo Authentication
  slug: cleo-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Cleo Domain Security
  slug: cleo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cleo
tags:
- Artificial Intelligence
- Banking
- Budgeting
- Cash Advance
- Consumer Finance
- Financial Assistant
- Personal Finance
website: https://web.meetcleo.com/
---
