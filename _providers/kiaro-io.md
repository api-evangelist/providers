---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/kiaro-io/plans/kiaro-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kiaro-io-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://kiaro.io/security
- group: design
  href: https://artifacts.apis.io/kiaro-io/conformance/kiaro-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kiaro-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kiaro-io/llms/kiaro-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kiaro-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/kiaro-io/well-known/kiaro-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kiaro-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/kiaro-io/hosts/kiaro-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kiaro-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/kiaro-io/vendors/kiaro-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/kiaro-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kiaro.io/terms
- group: auth
  title: ''
  type: Security
  url: https://kiaro.io/security
- group: operate
  title: ''
  type: Roadmap
  url: https://kiaro.io/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kiaro.io/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://kiaro.io/press
- group: docs
  title: ''
  type: Documentation
  url: https://kiaro.io/docs
- group: company
  title: ''
  type: Blog
  url: https://kiaro.io/blog
- group: start
  title: ''
  type: SignUp
  url: https://kiaro.io/register?tier=solo
- group: commercial
  title: ''
  type: Pricing
  url: https://kiaro.io/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://kiaro.io/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/kiaro-io/security/kiaro-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kiaro-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kiaro-io/security/kiaro-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kiaro-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kiaro.io/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://kiaro.io/mcp
  - status: 200
    url: https://kiaro.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: Kiaro provides a unified platform for freelancers and consultants to manage time tracking, proposals, invoicing, payments, and projects. It aims to simplify freelance administration with a free tier for up to three clients, no credit card required, and offers direct support from its founder. The service emphasizes transparency, a public roadmap, and locked pricing for its paid plans.
image: https://kiaro.io/opengraph-image.png
layout: provider
modified: '2026-12-25'
name: Kiaro
nav: Providers
network: true
overview: 'Kiaro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Freelance, Software-as-a-Service, Time Tracking, Invoicing, and Payments.


  Kiaro''s developer surface includes documentation, engineering blog, signup flow, pricing, getting-started guide, and 15 more developer resources.'
plans:
- name: Kiaro Plans Pricing
  plan_count: 3
  slug: kiaro-io-plans-pricing
random_paper: 35
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 19.5
      score: 27.5
      weight: 0.15
    base: 29.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.51
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 14.3
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Kiaro Domain Security
  slug: kiaro-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Kiaro Trust Center
  slug: kiaro-io-trust-center
  summary_line: SOC 2, PCI DSS, GDPR
slug: kiaro-io
tags:
- Freelance
- Software-as-a-Service
- Time Tracking
- Invoicing
- Payments
website: https://kiaro.io/
---
