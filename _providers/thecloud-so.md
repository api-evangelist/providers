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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for The Cloud platform, providing AI‑powered workspace features.
  name: The Cloud API
  slug: the-cloud-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/thecloud-so/llms/thecloud-so-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thecloud-so-llms.txt
- group: agent
  href: https://artifacts.apis.io/thecloud-so/well-known/thecloud-so-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thecloud-so-well-known.yml
- group: other
  href: https://artifacts.apis.io/thecloud-so/hosts/thecloud-so-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thecloud-so-hosts.yml
- group: other
  href: https://artifacts.apis.io/thecloud-so/vendors/thecloud-so-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thecloud-so-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.thecloud.so/status
- group: start
  title: ''
  type: SignUp
  url: https://www.thecloud.so/signup
- group: auth
  title: ''
  type: Security
  url: https://www.thecloud.so/legal/security
- group: auth
  href: https://artifacts.apis.io/thecloud-so/security/thecloud-so-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thecloud-so-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.thecloud.so/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.thecloud.so/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.thecloud.so/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thecloud.so/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thecloud.so/legal/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.thecloud.so/updates
coverage:
  checked: '2026-11-26'
  detail: Developer docs at https://docs.thecloud.so are a JavaScript‑rendered single‑page app with no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://docs.thecloud.so
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-25'
description: The Cloud provides an AI‑powered workspace that unifies tools, memory, and agents in a single SaaS platform. Users can write, store, and retrieve documents, manage projects, integrate AI assistants, and run custom automations. The service includes features such as persistent memory across sessions, tool integrations like Gmail and calendars, and a marketplace for apps. It targets creators, developers, businesses, and families seeking a unified digital workspace that remembers context and streamlines workflows.
image: https://www.thecloud.so/opengraph-image
layout: provider
modified: '2026-11-25'
name: The Cloud
nav: Providers
network: true
overview: 'The Cloud is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Workspace, Toolkit, Software-as-a-Service, and Productivity.


  The Cloud''s developer surface includes signup flow, documentation, pricing, engineering blog, and 10 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 19.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.86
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
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: The Cloud Domain Security
  slug: thecloud-so-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: thecloud-so
tags:
- Artificial Intelligence
- Workspace
- Toolkit
- Software-as-a-Service
- Productivity
website: https://www.thecloud.so/
---
