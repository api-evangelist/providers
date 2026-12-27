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
- description: Ostendio provides a security, risk, and compliance management platform. No public machine‑readable API contract was found.
  name: Ostendio API
  slug: ostendio-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/ostendio/plans/ostendio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ostendio-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/ostendio/hosts/ostendio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ostendio-hosts.yml
- group: other
  href: https://artifacts.apis.io/ostendio/vendors/ostendio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ostendio-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.ostendio.com/register-for-on-demand-demos
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ostendio.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ostendio.com/onboarding-video-product-tour
- group: auth
  href: https://artifacts.apis.io/ostendio/security/ostendio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ostendio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ostendio.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ostendio.com/resource-page
- group: docs
  title: ''
  type: APIReference
  url: https://knowledge.ostendio.com/knowledge
- group: company
  title: ''
  type: Blog
  url: https://www.ostendio.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ostendio.com/privacy-policy?hsLang=en
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ostendio.com/terms-of-use
coverage:
  checked: '2026-12-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was discoverable on any host despite public documentation pages.
  evidence:
  - status: 0
    url: https://api.ostendio.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: Ostendio provides an integrated security, risk, and compliance management platform for managed service providers and enterprises. The solution helps organizations build, operate, and showcase customized security programs across hundreds of frameworks, offering tools for evidence collection, task automation, and client reporting. Ostendio’s platform includes multi‑tenant GRC, advisory, audit, and vCISO capabilities, supporting compliance standards such as SOC 2, HITRUST, ISO 27001, HIPAA, NIST, CMMC, FedRAMP, GDPR, and PCI DSS.
image: https://www.ostendio.com/hubfs/Ostendio.%20Everyone%20Secure..png
layout: provider
modified: '2026-12-18'
name: Ostendio
nav: Providers
network: true
overview: 'Ostendio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Compliance, GRC, Managed Service, and Enterprise.


  Ostendio''s developer surface includes signup flow, pricing, getting-started guide, documentation, API reference, engineering blog, and 7 more developer resources.'
plans:
- name: Ostendio Plans Pricing
  plan_count: 3
  slug: ostendio-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 23.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.75
  coverage:
    artifact_dirs: 8
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.2
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ostendio Domain Security
  slug: ostendio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ostendio
tags:
- Security
- Compliance
- GRC
- Managed Service
- Enterprise
website: https://www.ostendio.com/
---
