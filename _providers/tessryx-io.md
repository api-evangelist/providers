---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/tessryx-io/plans/tessryx-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tessryx-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/tessryx-io/llms/tessryx-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tessryx-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/tessryx-io/well-known/tessryx-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tessryx-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/tessryx-io/hosts/tessryx-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tessryx-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/tessryx-io/vendors/tessryx-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tessryx-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tessryx.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tessryx.io/privacy
- group: start
  title: ''
  type: Login
  url: https://tessryx.io/login
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tessryx.com/getting-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.tessryx.com
- group: auth
  href: https://artifacts.apis.io/tessryx-io/security/tessryx-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tessryx-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tessryx.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tessryx.com
- group: commercial
  title: ''
  type: Pricing
  url: https://tessryx.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://tessryx.com/blog
coverage:
  checked: '2026-11-27'
  detail: Documentation is publicly available but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://docs.tessryx.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Tessryx provides a platform for building AI‑augmented web applications. Users can create workspaces, connect large language model agents such as Claude or ChatGPT, and design schemas that generate editors, run histories, domains, and billing dashboards. The service emphasizes rapid prototyping, collaborative development, and seamless integration of AI agents into custom sites and apps, targeting developers and teams looking to leverage generative AI in production environments.
layout: provider
modified: '2026-11-26'
name: Tessryx
nav: Providers
network: true
overview: 'Tessryx is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Platform, Development, Collaboration, and Web.


  Tessryx''s developer surface includes getting-started guide, documentation, pricing, engineering blog, and 11 more developer resources.'
plans:
- name: Tessryx Plans Pricing
  plan_count: 3
  slug: tessryx-io-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 1
  name: Tessryx Rate Limits
  slug: tessryx-io-rate-limits
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 15.1
      score: 12.1
      weight: 0.15
    base: 26.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.06
  coverage:
    artifact_dirs: 11
    catalog_earned: 45.0
    catalog_earned_first_party: 20.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 51.8
    operational_transparency: 19.0
  previous_composite: 26.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tessryx Domain Security
  slug: tessryx-io-domain-security
  summary_line: TLSv1.3
slug: tessryx-io
tags:
- Artificial Intelligence
- Platform
- Development
- Collaboration
- Web
website: https://tessryx.io/
---
