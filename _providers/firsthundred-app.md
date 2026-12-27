---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
  href: https://artifacts.apis.io/firsthundred-app/plans/firsthundred-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/firsthundred-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/firsthundred-app/conventions/firsthundred-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/firsthundred-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/firsthundred-app/authentication/firsthundred-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/firsthundred-app-authentication.yml
- group: agent
  href: https://artifacts.apis.io/firsthundred-app/llms/firsthundred-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/firsthundred-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/firsthundred-app/well-known/firsthundred-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/firsthundred-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/firsthundred-app/hosts/firsthundred-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/firsthundred-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/firsthundred-app/vendors/firsthundred-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/firsthundred-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/firsthundred-app/security/firsthundred-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/firsthundred-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.firsthundred.app/
- group: docs
  title: ''
  type: Documentation
  url: https://www.firsthundred.app/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.firsthundred.app/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.firsthundred.app/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.firsthundred.app/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.firsthundred.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.firsthundred.app/terms
coverage:
  checked: '2026-11-08'
  detail: Documentation is available but no OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://www.firsthundred.app/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: First100 provides an MCP server for AI agents such as Claude Code, Codex, Cursor, and ChatGPT, enabling automated social publishing, audience discovery, SEO analysis, and email outreach. The platform integrates with X, LinkedIn, Threads, Bluesky, and more, offering a go‑to‑market solution for AI‑driven marketing workflows.
image: https://www.firsthundred.app/og-image.png?v=ascii-color-20260913
layout: provider
modified: '2026-11-08'
name: First100
nav: Providers
network: true
overview: 'First100 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Artificial Intelligence, Marketing, and Social.


  First100''s developer surface includes authentication, documentation, getting-started guide, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: First100 Plans Pricing
  plan_count: 2
  slug: firsthundred-app-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 21.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.06
  coverage:
    artifact_dirs: 16
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 21.1
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/firsthundred-app/firsthundred-app-2026-12-08T205847.png
security:
- kind: authentication
  name: First100 Authentication
  slug: firsthundred-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: First100 Domain Security
  slug: firsthundred-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: firsthundred-app
tags:
- Company
- MCP
- Artificial Intelligence
- Marketing
- Social
- Automation
website: https://www.firsthundred.app/
---
