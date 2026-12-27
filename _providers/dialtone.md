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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/dialtone/conformance/dialtone-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dialtone-conformance.yml
- group: other
  href: https://artifacts.apis.io/dialtone/hosts/dialtone-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dialtone-hosts.yml
- group: other
  href: https://artifacts.apis.io/dialtone/vendors/dialtone-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dialtone-vendors.yml
- group: build
  href: https://artifacts.apis.io/dialtone/packages/dialtone-packages.yml
  title: ''
  type: SDKs
  url: packages/dialtone-packages.yml
- group: build
  href: https://artifacts.apis.io/dialtone/packages/dialtone-packages.yml
  title: ''
  type: Packages
  url: packages/dialtone-packages.yml
- group: auth
  href: https://artifacts.apis.io/dialtone/security/dialtone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dialtone-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.usedialtone.com/
- group: company
  title: ''
  type: About
  url: https://www.usedialtone.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.usedialtone.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.usedialtone.com/terms-of-use
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/usedialtone/
- group: other
  title: ''
  type: YCombinator
  url: https://www.ycombinator.com/companies/dialtone
coverage:
  checked: '2026-12-15'
  detail: usedialtone.com advertises "Custom Integrations + API" but links no docs, reference or spec (/docs, /api, /openapi.json, /llms.txt all 404; docs./developers./api. subdomains do not resolve) and its only call to action is a cal.com demo booking.
  evidence:
  - status: 200
    url: https://www.usedialtone.com/
  - status: 404
    url: https://www.usedialtone.com/docs
  - status: 404
    url: https://www.usedialtone.com/openapi.json
  - status: 404
    url: https://www.usedialtone.com/llms.txt
  - status: 200
    url: https://cal.com/team/dialtone/intro
  reason: sales-gate
  state: gated
created: '2026-12-15'
description: Dialtone is a San Francisco-based, Y Combinator-backed (Summer 2023) startup building AI agents for enterprises. Its platform offers a no-code agent builder, humans-in-the-loop collaboration, triggers from integration events, schedules or arbitrary webhooks, an integrations library of first-party data, action and event connectors, observability with real-time logs and traces, and custom integrations that extend agents using a customer's existing OpenAPI specs and MCP servers. Agents can be used from chat and email systems and run on dedicated cloud-hosted, cloud-prem or on-prem infrastructure with SSO/OAuth access control, audit logs and SOC 2 Type II compliance. The company is also backed by Amino Capital and Z Venture Capital.
image: https://www.usedialtone.com/images/webclip.png
layout: provider
modified: '2026-12-15'
name: Dialtone
nav: Providers
network: true
overview: Dialtone is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Artificial Intelligence, Enterprise, and Workflow Automation.
plans:
- name: Dialtone Plans Pricing
  plan_count: 0
  slug: dialtone-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Dialtone Rate Limits
  slug: dialtone-rate-limits
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.19
      facet: regulatory
      mean: 15.1
      score: 13.8
      weight: 0.15
    base: 9.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.43
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.1
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dialtone Domain Security
  slug: dialtone-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dialtone
tags:
- Company
- AI Agents
- Artificial Intelligence
- Enterprise
- Workflow Automation
- Integration
- Y Combinator
website: https://www.usedialtone.com/
---
