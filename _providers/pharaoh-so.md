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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Pharaoh platform, documented at the Pharaoh Docs site.
  name: Pharaoh API
  slug: pharaoh-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/pharaoh-so/llms/pharaoh-so-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pharaoh-so-llms.txt
- group: agent
  href: https://artifacts.apis.io/pharaoh-so/well-known/pharaoh-so-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pharaoh-so-well-known.yml
- group: other
  href: https://artifacts.apis.io/pharaoh-so/hosts/pharaoh-so-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pharaoh-so-hosts.yml
- group: other
  href: https://artifacts.apis.io/pharaoh-so/vendors/pharaoh-so-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pharaoh-so-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://pharaoh.so/docs/use-pharaoh/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Pharaoh-so
- group: start
  title: ''
  type: GettingStarted
  url: https://mcp.pharaoh.so/setup
- group: auth
  href: https://artifacts.apis.io/pharaoh-so/security/pharaoh-so-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pharaoh-so-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pharaoh.so/
- group: docs
  title: ''
  type: Documentation
  url: https://pharaoh.so/docs
- group: company
  title: ''
  type: Blog
  url: https://pharaoh.so/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pharaoh.so/docs/use-pharaoh/terms-and-privacy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pharaoh.so/docs/use-pharaoh/terms-and-privacy
coverage:
  checked: '2026-11-20'
  detail: Documentation is served as a JavaScript‑rendered GitBook site, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://pharaoh.so/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-20'
description: Pharaoh is an AI‑powered platform that maps codebases, remembers team decisions, and provides contextual answers to developers. It offers a free trial, integrates with GitHub, Claude, Codex, Cursor, VS Code, and other tools, and helps prevent bugs by surfacing relevant code context, change impact analysis, and security insights. The service is designed to accelerate development, reduce token usage, and improve code quality across large projects.
image: https://pharaoh.so/assets/og-v2.jpg
layout: provider
modified: '2026-11-20'
name: Pharaoh
nav: Providers
network: true
overview: 'Pharaoh is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Developer Tools, Code Mapping, and Productivity.


  Pharaoh''s developer surface includes pricing, getting-started guide, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Pharaoh Plans Pricing
  plan_count: 0
  slug: pharaoh-so-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 16.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.66
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pharaoh Domain Security
  slug: pharaoh-so-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pharaoh-so
tags:
- Company
- Artificial Intelligence
- Developer Tools
- Code Mapping
- Productivity
website: https://pharaoh.so/
---
