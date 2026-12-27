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
  score: 15.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Sublime provides AI‑powered agents that automate heavy‑lifting tasks for businesses.
  name: Sublime API
  slug: sublime-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/sublime-am/plans/sublime-am-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sublime-am-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/sublime-am/llms/sublime-am-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sublime-am-llms.txt
- group: agent
  href: https://artifacts.apis.io/sublime-am/well-known/sublime-am-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sublime-am-well-known.yml
- group: other
  href: https://artifacts.apis.io/sublime-am/hosts/sublime-am-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sublime-am-hosts.yml
- group: other
  href: https://artifacts.apis.io/sublime-am/vendors/sublime-am-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sublime-am-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sublime.am/legal/terms
- group: auth
  title: ''
  type: Security
  url: https://www.sublime.am/legal/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sublime.am/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sublime.am/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://www.sublime.am/docs/get-started
- group: docs
  title: ''
  type: Documentation
  url: https://www.sublime.am/docs
- group: company
  title: ''
  type: Blog
  url: https://www.sublime.am/blog
- group: auth
  href: https://artifacts.apis.io/sublime-am/security/sublime-am-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sublime-am-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sublime.am/
coverage:
  checked: '2026-11-26'
  detail: Documentation is public but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL spec was found.
  evidence:
  - status: 404
    url: https://api.sublime.am/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Sublime provides AI‑powered agents that automate heavy‑lifting tasks for businesses. Its platform lets users build, test, and deploy custom agents that handle workflows such as customer support, scheduling, and data processing, with integrations to popular LLMs and tools. The service offers tiered pricing, a no‑code builder, and enterprise features like SSO and data export.
image: https://www.sublime.am/images/sublime-hero-card.png
layout: provider
modified: '2026-11-25'
name: Sublime
nav: Providers
network: true
overview: 'Sublime is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Sublime''s developer surface includes pricing, getting-started guide, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Sublime Plans Pricing
  plan_count: 3
  slug: sublime-am-plans-pricing
random_paper: 4
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 21.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.5
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 22.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sublime Domain Security
  slug: sublime-am-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sublime-am
tags:
- Company
website: https://sublime.am/
---
