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
- description: API for Billhop platform
  name: Billhop API
  slug: billhop-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/billhop/vendors/billhop-vendors.yml
  title: ''
  type: Vendors
  url: vendors/billhop-vendors.yml
- group: agent
  href: https://artifacts.apis.io/billhop/llms/billhop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/billhop-llms.txt
- group: other
  href: https://artifacts.apis.io/billhop/hosts/billhop-hosts.yml
  title: ''
  type: Hosts
  url: hosts/billhop-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.billhop.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Billhop
- group: auth
  href: https://artifacts.apis.io/billhop/security/billhop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/billhop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://billhop.com/
- group: operate
  title: ''
  type: Support
  url: https://billhop.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://billhop.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://billhop.com/working-capital-solution
- group: start
  title: ''
  type: SignUp
  url: https://billhop.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://billhop.com/legal-information
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://billhop.com/legal-information/privacy-policy
coverage:
  checked: '2026-10-15'
  detail: Docs site renders via JavaScript and provides no machine‑readable spec.
  evidence:
  - status: 200
    url: https://docs.billhop.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-15'
description: Billhop provides a platform to supercharge corporate card programs, enabling businesses to pay suppliers with credit cards, extend payment terms, and improve cash flow. The solution offers working capital optimization, tail‑spend management, international payments, and automated reconciliation, all SOC 2 Type II compliant. Billhop was recently acquired by Ramp, expanding its reach in the European market.
image: https://billhop.com/api/og?slug=home
layout: provider
modified: '2026-10-15'
name: Billhop
nav: Providers
network: true
overview: 'Billhop is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Payments, Working Capital, Supplier Management, and Corporate Cards.


  Billhop''s developer surface includes documentation, support, engineering blog, pricing, signup flow, and 8 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 19.5
      score: 10.8
      weight: 0.15
    base: 17.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.25
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 16.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/billhop/billhop-2026-11-03T121724.png
security:
- kind: domain-security
  name: Billhop Domain Security
  slug: billhop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: billhop
tags:
- Fintech
- Payments
- Working Capital
- Supplier Management
- Corporate Cards
website: https://billhop.com/
---
