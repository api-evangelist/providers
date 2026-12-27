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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/envelope/plans/envelope-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/envelope-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/envelope/hosts/envelope-hosts.yml
  title: ''
  type: Hosts
  url: hosts/envelope-hosts.yml
- group: other
  href: https://artifacts.apis.io/envelope/vendors/envelope-vendors.yml
  title: ''
  type: Vendors
  url: vendors/envelope-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developers.trello.com/
- group: auth
  href: https://artifacts.apis.io/envelope/security/envelope-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/envelope-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://envelopebudgeting.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://envelopebudgeting.com/user-guide
- group: company
  title: ''
  type: Blog
  url: https://envelopebudgeting.com/articles
- group: operate
  title: ''
  type: Roadmap
  url: https://trello.com/b/0qGWU8nW/envelope-roadmap
- group: operate
  title: ''
  type: StatusPage
  url: https://status.envelopebudgeting.com/
- group: start
  title: ''
  type: Login
  url: https://app.envelopebudgeting.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://envelopebudgeting.com/disclosures/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://envelopebudgeting.com/disclosures/privacy-policy
created: '2026-12-15'
description: Envelope (Envelope Money Inc., a Y Combinator Summer 2023 company) is a consumer budgeting app with a checking account and debit card built in, so people can plan their money with digital cash envelopes, control spending with per-envelope cards and spending controls, and budget from one place. Banking services are provided by partner FDIC-member banks, and the product is delivered through iOS, Android and web apps. No public developer API or documentation was found on its site.
image: https://framerusercontent.com/images/eK7Uasz74SXQSBzoh700f54V8xM.png
layout: provider
modified: '2026-12-15'
name: Envelope
nav: Providers
network: true
overview: 'Envelope is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Budgeting, Personal Finance, Banking, and Fintech.


  Envelope''s developer surface includes documentation, engineering blog, and 11 more developer resources.'
plans:
- name: Envelope Plans Pricing
  plan_count: 2
  slug: envelope-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 20.4
      score: 9.4
      weight: 0.15
    base: 19.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.84
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.8
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Envelope Domain Security
  slug: envelope-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: envelope
tags:
- Company
- Budgeting
- Personal Finance
- Banking
- Fintech
- Debit Cards
- Consumer
website: https://envelopebudgeting.com/
---
