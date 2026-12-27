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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/obto-co/plans/obto-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/obto-co-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/obto-co/security/obto-co-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/obto-co-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/obto-co/llms/obto-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/obto-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/obto-co/well-known/obto-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/obto-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/obto-co/hosts/obto-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/obto-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/obto-co/vendors/obto-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/obto-co-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.obto.co/
- group: start
  title: ''
  type: SignUp
  url: https://www.obto.co/site/ob/signup
- group: auth
  href: https://artifacts.apis.io/obto-co/security/obto-co-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/obto-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/obto-co/security/obto-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/obto-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.obto.co/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.obto.co/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.obto.co/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.obto.co/site/ob/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://www.obto.co/site/ob/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.obto.co/site/ob/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.obto.co/site/ob/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.obto.co/site/ob/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.obto.co/site/ob/contact
coverage:
  checked: '2026-11-19'
  detail: GraphQL endpoint https://app.obto.co/graphql returns 401 Unauthorized, blocking contract discovery.
  evidence:
  - status: 401
    url: https://app.obto.co/graphql
  reason: auth-required
  state: gated
created: '2026-11-19'
description: OBTO provides a Glass Box AI Platform that enables developers to build, deploy, and verify full‑stack applications with transparent observability. By offering an open‑source democratic architecture for agentic AI, OBTO eliminates black‑box vendor lock‑in, providing exportable code, flat‑rate pricing, and integration with major LLMs like Claude, GPT, and Codex. The platform emphasizes radical observability, code export to GitHub, and a single price per application, empowering teams to own their intelligence and avoid subscription‑driven constraints.
image: https://www.obto.co/ms/filereader.bto?n=murzk9ho53bdb0be_www_og-cards_og-home-2026-10.png
layout: provider
modified: '2026-11-19'
name: OBTO
nav: Providers
network: true
overview: 'OBTO is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Platform, Open Source, Observability, and Developer Tools.


  OBTO''s developer surface includes signup flow, documentation, getting-started guide, pricing, engineering blog, support, and 13 more developer resources.'
plans:
- name: OBTO Plans Pricing
  plan_count: 5
  slug: obto-co-plans-pricing
random_paper: 11
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 15.1
      score: 25.5
      weight: 0.15
    base: 28.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.97
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OBTO Domain Security
  slug: obto-co-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: OBTO Vulnerability Disclosure
  slug: obto-co-vulnerability-disclosure
  summary_line: no policy recorded
slug: obto-co
tags:
- Artificial Intelligence
- Platform
- Open Source
- Observability
- Developer Tools
- Company
website: https://www.obto.co/
---
