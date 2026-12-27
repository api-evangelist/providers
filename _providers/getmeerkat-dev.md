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
artifact_total: 2
common:
- group: docs
  title: ''
  type: Documentation
  url: https://getmeerkat.dev/guides
- group: commercial
  href: https://artifacts.apis.io/getmeerkat-dev/plans/getmeerkat-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getmeerkat-dev-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/getmeerkat-dev/llms/getmeerkat-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getmeerkat-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/getmeerkat-dev/well-known/getmeerkat-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getmeerkat-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/getmeerkat-dev/hosts/getmeerkat-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getmeerkat-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/getmeerkat-dev/vendors/getmeerkat-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getmeerkat-dev-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://getmeerkat.dev/auth/sign-up
- group: start
  title: ''
  type: GettingStarted
  url: https://getmeerkat.dev/docs/claude
- group: auth
  href: https://artifacts.apis.io/getmeerkat-dev/security/getmeerkat-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getmeerkat-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getmeerkat.dev/
- group: commercial
  title: ''
  type: Pricing
  url: https://getmeerkat.dev/pricing
- group: operate
  title: ''
  type: Support
  url: https://getmeerkat.dev/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getmeerkat.dev/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getmeerkat.dev/terms
coverage:
  checked: '2026-11-10'
  detail: Documentation is served as a JavaScript-rendered HTML site with no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://getmeerkat.dev/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-09'
description: Meerkat provides a platform to test AI prompts on real large language models before deployment. Users can paste prompts and receive detailed feedback across models like ChatGPT, Claude, and Gemini. The service offers a gallery of example prompts, a pricing page, and documentation for integration. Founded by Lateisha Schmidt, Meerkat aims to streamline prompt engineering and reduce costly model usage.
image: https://getmeerkat.dev/opengraph-image?19ef1163cae99711
layout: provider
modified: '2026-11-09'
name: Meerkat
nav: Providers
network: true
overview: 'Meerkat is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Prompt Engineering, Platform, Startups, and Meerkat.


  Meerkat''s developer surface includes documentation, signup flow, getting-started guide, pricing, support, and 9 more developer resources.'
plans:
- name: Meerkat Plans Pricing
  plan_count: 4
  slug: getmeerkat-dev-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 23.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.09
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
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getmeerkat-dev/getmeerkat-dev-2026-12-08T212127.png
security:
- kind: domain-security
  name: Meerkat Domain Security
  slug: getmeerkat-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: getmeerkat-dev
tags:
- Artificial Intelligence
- Prompt Engineering
- Platform
- Startups
- Meerkat
website: https://getmeerkat.dev/
---
