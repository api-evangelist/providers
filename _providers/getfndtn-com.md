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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MCP (Machine Control Protocol) API for Foundation platform providing skill pricing optimizer and feasibility study operations.
  name: Foundation MCP
  slug: foundation-mcp
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/getfndtn-com/llms/getfndtn-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getfndtn-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/getfndtn-com/well-known/getfndtn-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getfndtn-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getfndtn-com/hosts/getfndtn-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getfndtn-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getfndtn.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getfndtn.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://getfndtn.com/docs/reference/skills/pricing-optimizer
- group: start
  title: ''
  type: Login
  url: https://getfndtn.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://getfndtn.com/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://getfndtn.com/docs/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://getfndtn.com/docs/reference/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://getfndtn.com/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/getfndtn-com/security/getfndtn-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getfndtn-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getfndtn.com/
coverage:
  checked: '2026-11-10'
  detail: Docs are rendered via JavaScript and no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://getfndtn.com/docs/quickstart
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-09'
description: Foundation provides a free, AI‑assisted feasibility study platform that turns business ideas into detailed plans with calculated investment, operating costs, break‑even analysis, ROI, NPV and IRR. Users can generate structured feasibility studies and business plans, access an open‑source MCP server, and explore AI‑drafted plans, all without charge.
image: https://getfndtn.com/opengraph-image?745f85c36564d028
layout: provider
modified: '2026-11-09'
name: Foundation
nav: Providers
network: true
overview: 'Foundation is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Business, Artificial Intelligence, Feasibility, Planning, and Free.


  Foundation''s developer surface includes pricing, documentation, changelog, API reference, getting-started guide, and 8 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 21.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.19
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.2
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/getfndtn-com/getfndtn-com-2026-12-08T212048.png
security:
- kind: domain-security
  name: Foundation Domain Security
  slug: getfndtn-com-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: getfndtn-com
tags:
- Business
- Artificial Intelligence
- Feasibility
- Planning
- Free
- Company
website: https://getfndtn.com/
---
