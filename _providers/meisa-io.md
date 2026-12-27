---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
asyncapis:
- description: ''
  name: Meisa Io Webhooks
  slug: meisa-io-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/meisa-io/plans/meisa-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/meisa-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/meisa-io/asyncapi/meisa-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/meisa-io-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/meisa-io/authentication/meisa-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/meisa-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/meisa-io/llms/meisa-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meisa-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/meisa-io/well-known/meisa-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/meisa-io-security.txt
- group: auth
  href: https://artifacts.apis.io/meisa-io/well-known/meisa-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/meisa-io-app-security.txt
- group: agent
  href: https://artifacts.apis.io/meisa-io/well-known/meisa-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/meisa-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/meisa-io/hosts/meisa-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/meisa-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/meisa-io/vendors/meisa-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/meisa-io-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.meisa.io
- group: auth
  title: ''
  type: Security
  url: https://meisa.io/security
- group: start
  title: ''
  type: Login
  url: https://meisa.io/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://meisa.io/settings/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://meisa.io/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://meisa.io/docs/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://meisa.io/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/meisa-io/security/meisa-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/meisa-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/meisa-io/security/meisa-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meisa-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://meisa.io/
- group: docs
  title: ''
  type: Documentation
  url: https://meisa.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://meisa.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://meisa.io/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://meisa.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://meisa.io/terms
created: '2026-11-18'
description: Meisa provides an email stack for SaaS founders, offering onboarding, lifecycle, and product newsletter emails that can be sent via the founder's own Amazon SES or email provider. The service enables personalized, automated email sequences for trial activation, win‑back, product updates, and more, helping SaaS companies engage users at critical moments while keeping sending costs low.
image: https://meisa.io/og-share.png
layout: provider
modified: '2026-11-18'
name: Meisa
nav: Providers
network: true
overview: 'Meisa is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Email, Software-as-a-Service, Onboarding, Lifecycle, and Newsletters.


  The Meisa catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Meisa''s developer surface includes authentication, support, changelog, API reference, getting-started guide, documentation, pricing, and 17 more developer resources.'
plans:
- name: Meisa Plans Pricing
  plan_count: 3
  slug: meisa-io-plans-pricing
random_paper: 28
score:
  band: developing
  composite: 45.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 15.1
      score: 25.2
      weight: 0.15
    base: 43.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.41
  coverage:
    artifact_dirs: 15
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 55.8
    discoverability: 66.1
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/meisa-io/meisa-io-2026-12-08T230659.png
security:
- kind: authentication
  name: Meisa Authentication
  slug: meisa-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Meisa Domain Security
  slug: meisa-io-domain-security
  summary_line: TLSv1.2 · DMARC
- kind: vulnerability-disclosure
  name: Meisa Vulnerability Disclosure
  slug: meisa-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: meisa-io
tags:
- Email
- Software-as-a-Service
- Onboarding
- Lifecycle
- Newsletters
website: https://meisa.io/
---
