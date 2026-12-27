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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Priori Legal is a platform that enables businesses to connect with lawyers of their choosing within our network and provides tools to facilitate that interaction.
  name: Priori Legal API
  slug: priori-legal-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/priorilegal/conformance/priorilegal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/priorilegal-conformance.yml
- group: agent
  href: https://artifacts.apis.io/priorilegal/well-known/priorilegal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/priorilegal-well-known.yml
- group: other
  href: https://artifacts.apis.io/priorilegal/hosts/priorilegal-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/priorilegal-hosts.yml
- group: other
  href: https://artifacts.apis.io/priorilegal/vendors/priorilegal-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/priorilegal-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.priorilegal.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://www.priorilegal.com/contact-support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.priorilegal.com/privacy-policy-dmca-copyright-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.priorilegal.com/about-priori-legal/press/
- group: start
  title: ''
  type: Login
  url: https://app.priorilegal.com/sign-in
- group: company
  title: ''
  type: Blog
  url: https://www.priorilegal.com/blog/
- group: auth
  href: https://artifacts.apis.io/priorilegal/security/priorilegal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/priorilegal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.priorilegal.com
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.priorilegal.com/mcp
  - status: 403
    url: https://resources.priorilegal.com/mcp
  - status: 200
    url: https://www.priorilegal.com
  - status: 403
    url: https://equityzen.com/company/priorilegal
  reason: partner-login
  state: gated
created: '2026-12-19'
description: Priori Legal is a legal technology company offering a marketplace that connects in‑house legal teams with vetted outside counsel and law firms. Their platform enables flexible talent sourcing, rate‑review, RFP management, and AI‑enhanced workflow tools to streamline legal spend and improve access to specialized legal expertise. Priori serves enterprises across industries, providing software for talent marketplace, panel management, and compliance resources, and publishes extensive resources, blogs, and case studies to support modern legal operations.
layout: provider
modified: '2026-12-19'
name: Priori Legal
nav: Providers
network: true
overview: 'Priori Legal is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Tech, Marketplace, Software-as-a-Service, Artificial Intelligence, and Legal Operations.


  Priori Legal''s developer surface includes support, engineering blog, and 10 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 14.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.16
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Priori Legal Domain Security
  slug: priorilegal-domain-security
  summary_line: TLSv1.3 · DMARC
slug: priorilegal
tags:
- Legal Tech
- Marketplace
- Software-as-a-Service
- Artificial Intelligence
- Legal Operations
- Company
website: https://www.priorilegal.com
---
