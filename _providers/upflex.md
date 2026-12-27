---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  - sandbox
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Upflex's partner Open API for embedding global workspace search and booking (15,000+ locations) into intranets, travel portals and apps, and for programmatic access to UnifyAI demand forecasts, alloca
  name: Upflex Open API
  slug: upflex-open-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/upflex/conventions/upflex-conventions.yml
  title: ''
  type: Conventions
  url: conventions/upflex-conventions.yml
- group: start
  href: https://artifacts.apis.io/upflex/sandbox/upflex-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/upflex-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/upflex/authentication/upflex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/upflex-authentication.yml
- group: design
  href: https://artifacts.apis.io/upflex/lifecycle/upflex-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/upflex-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/upflex/conformance/upflex-conformance.yml
  title: ''
  type: Conformance
  url: conformance/upflex-conformance.yml
- group: agent
  href: https://artifacts.apis.io/upflex/llms/upflex-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/upflex-llms.txt
- group: auth
  href: https://artifacts.apis.io/upflex/well-known/upflex-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/upflex-help-security.txt
- group: agent
  href: https://artifacts.apis.io/upflex/well-known/upflex-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/upflex-well-known.yml
- group: other
  href: https://artifacts.apis.io/upflex/hosts/upflex-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/upflex-hosts.yml
- group: build
  href: https://artifacts.apis.io/upflex/integrations/upflex-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/upflex-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/upflex/vendors/upflex-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/upflex-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.upflex.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.upflex.com/en/articles/16985648-getting-started-your-upflex-launch-checklist
- group: docs
  title: ''
  type: Documentation
  url: https://help.upflex.com/
- group: auth
  href: https://artifacts.apis.io/upflex/security/upflex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upflex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.upflex.com/
- group: other
  title: ''
  type: APIOverview
  url: https://www.upflex.com/open-api
- group: company
  title: ''
  type: Blog
  url: https://www.upflex.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.upflex.com/en/
- group: operate
  title: ''
  type: Contact
  url: https://www.upflex.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.upflex.com/legal/user
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.upflex.com/legal/privacy-notice
- group: commercial
  title: ''
  type: Legal
  url: https://www.upflex.com/legal
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/upflex
coverage:
  checked: '2026-12-24'
  detail: Upflex's /open-api page describes REST reservation and UnifyAI endpoints but routes every developer to a "Partner With Upflex" form, publishes no reference, base URL or spec, and the SCIM guide on help.upflex.com says the SCIM API URL is issued privately per customer; api.upflex.com answers 404 at its root.
  evidence:
  - status: 200
    url: https://www.upflex.com/open-api
  - status: 200
    url: https://help.upflex.com/en/articles/11177109-upflex-scim-integration-guide.md
  - status: 404
    url: https://api.upflex.com/
  reason: sales-gate
  state: gated
created: '2026-12-24'
description: Upflex provides an AI‑powered platform that manages corporate real‑estate assets, desk and room booking, visitor management, and hybrid‑work scheduling for employers, corporate real‑estate leaders, workplace experience directors, and IT architects. The service also offers on‑demand coworking access to a global network of 15,000 locations and integrates via open APIs for partners such as coworking operators and CRE firms.
image: https://cdn.prod.website-files.com/685d580b082b3d4eac66d731/68f75336746a2fdd7446907f_Home.png
layout: provider
modified: '2026-12-24'
name: Upflex
nav: Providers
network: true
overview: 'Upflex is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Flexible Workspace, Co-Working, Hybrid Work, and Desk Booking.


  Upflex''s developer surface includes sandbox, authentication, getting-started guide, documentation, engineering blog, support, legal docs, and 17 more developer resources.'
plans:
- name: Upflex Plans Pricing
  plan_count: 0
  slug: upflex-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Upflex Rate Limits
  slug: upflex-rate-limits
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 25.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.19
  coverage:
    artifact_dirs: 16
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Upflex Authentication
  slug: upflex-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Upflex Domain Security
  slug: upflex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: upflex
tags:
- Company
- Flexible Workspace
- Co-Working
- Hybrid Work
- Desk Booking
- Workplace Management
- Corporate Real Estate
website: https://www.upflex.com/
---
