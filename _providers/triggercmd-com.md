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
- group: commercial
  href: https://artifacts.apis.io/triggercmd-com/plans/triggercmd-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/triggercmd-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/triggercmd-com/well-known/triggercmd-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/triggercmd-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/triggercmd-com/hosts/triggercmd-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/triggercmd-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/triggercmd-com/vendors/triggercmd-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/triggercmd-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.triggercmd.com/tos.htm
- group: operate
  title: ''
  type: StatusPage
  url: https://status.triggercmd.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.triggercmd.com/user/auth/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.triggercmd.com/privacy.htm
- group: auth
  href: https://artifacts.apis.io/triggercmd-com/security/triggercmd-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/triggercmd-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://triggercmd.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.triggercmd.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.triggercmd.com/en/pricing.html
- group: start
  title: ''
  type: GettingStarted
  url: https://www.triggercmd.com/en/
coverage:
  checked: '2026-11-27'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found at typical endpoints (e.g., https://api.triggercmd.com/openapi.json returned 0 bytes).
  evidence:
  - status: 0
    url: https://api.triggercmd.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: TRIGGERcmd provides a cloud service that lets users securely run commands on Windows, macOS, and Linux computers remotely via voice assistants, ChatGPT, IFTTT, Zapier, and other integrations. It offers a free tier and paid plans, with features like multi‑device management, scheduling, and secure authentication without requiring a VPN.
image: https://www.triggercmd.com/images/guieditor.webp
layout: provider
modified: '2026-11-26'
name: TRIGGERcmd
nav: Providers
network: true
overview: 'TRIGGERcmd is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Automation, Remote Execution, Voice Assistant Integration, and Cross-Platform.


  TRIGGERcmd''s developer surface includes signup flow, documentation, pricing, getting-started guide, and 9 more developer resources.'
plans:
- name: TRIGGERcmd Plans Pricing
  plan_count: 2
  slug: triggercmd-com-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 20.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.79
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 8.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 39.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TRIGGERcmd Domain Security
  slug: triggercmd-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: triggercmd-com
tags:
- Automation
- Remote Execution
- Voice Assistant Integration
- Cross-Platform
website: https://triggercmd.com/
---
