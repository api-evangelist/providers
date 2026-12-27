---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Swarmtix API provides event ticketing functionality as documented in the developer portal.
  name: Swarmtix API
  slug: swarmtix-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/swarmtix-com/plans/swarmtix-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/swarmtix-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/swarmtix-com/authentication/swarmtix-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/swarmtix-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/swarmtix-com/conformance/swarmtix-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/swarmtix-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/swarmtix-com/llms/swarmtix-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/swarmtix-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/swarmtix-com/well-known/swarmtix-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/swarmtix-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/swarmtix-com/hosts/swarmtix-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/swarmtix-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/swarmtix-com/vendors/swarmtix-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/swarmtix-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://swarmtix.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://swarmtix.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://swarmtix.com/account/login
- group: start
  title: ''
  type: GettingStarted
  url: https://swarmtix.com/docs/guides/getting-started
- group: auth
  href: https://artifacts.apis.io/swarmtix-com/security/swarmtix-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swarmtix-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://swarmtix.com/
- group: docs
  title: ''
  type: Documentation
  url: https://swarmtix.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://swarmtix.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://swarmtix.com/contact-us
coverage:
  checked: '2026-11-25'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://swarmtix.com/docs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-25'
description: Swarmtix provides an event ticketing platform that enables organizers to sell tickets for conferences, meetups, concerts, and workshops. Payments are processed at sale time directly into the organizer’s Stripe account, with a fee of $0.99 + 1.5% per paid ticket. The service offers white‑label options, custom branding, and integrations with tools like Google Calendar, HubSpot, Mailchimp, QuickBooks, and Slack.
image: https://swarmtixstorage.blob.core.windows.net/swarmtixprod/public/imgs/swarmtix-seo.png
layout: provider
modified: '2026-11-25'
name: Swarmtix
nav: Providers
network: true
overview: 'Swarmtix is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Event Ticketing, Software-as-a-Service, Payments, White Label, and Integration.


  Swarmtix''s developer surface includes authentication, getting-started guide, documentation, pricing, support, and 11 more developer resources.'
plans:
- name: Swarmtix Plans Pricing
  plan_count: 5
  slug: swarmtix-com-plans-pricing
random_paper: 19
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 19.5
      score: 19.2
      weight: 0.15
    base: 28.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.35
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Swarmtix Authentication
  slug: swarmtix-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Swarmtix Domain Security
  slug: swarmtix-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: swarmtix-com
tags:
- Event Ticketing
- Software-as-a-Service
- Payments
- White Label
- Integration
- Company
website: https://swarmtix.com/
---
