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
    agent_skills: documented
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
  score: 19.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/epictexting-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/epictexting-app/plans/epictexting-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/epictexting-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/epictexting-app/well-known/epictexting-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/epictexting-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/epictexting-app/hosts/epictexting-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/epictexting-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/epictexting-app/vendors/epictexting-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/epictexting-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://epictexting.app/terms
- group: operate
  title: ''
  type: Support
  url: https://epictexting.app/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://epictexting.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://epictexting.app/pricing
- group: start
  title: ''
  type: Login
  url: https://epictexting.app/signin
- group: company
  title: ''
  type: Blog
  url: https://epictexting.app/blog
- group: auth
  href: https://artifacts.apis.io/epictexting-app/security/epictexting-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/epictexting-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://epictexting.app/
coverage:
  checked: '2026-11-07'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found at the API host.
  evidence:
  - status: 0
    url: https://api.epictexting.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-06'
description: EpicTexting enables users to send SMS messages directly from ChatGPT, Claude, Google Sheets, or the web using their own Twilio number. The platform offers a free tier with 100 texts per month and paid plans for higher volumes, providing templates, scheduling, and integration with AI assistants. It emphasizes security by encrypting Twilio credentials and allowing users to disconnect at any time.
image: https://www.epictexting.app/assets/open-graph-image-epictexting-app.png
layout: provider
modified: '2026-11-06'
name: EpicTexting
nav: Providers
network: true
overview: 'EpicTexting is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include SMS, Artificial Intelligence, ChatGPT, Twilio, and Automation.


  EpicTexting''s developer surface includes support, pricing, engineering blog, and 10 more developer resources.'
plans:
- name: EpicTexting Plans Pricing
  plan_count: 4
  slug: epictexting-app-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.36
      facet: regulatory
      mean: 20.4
      score: 11.3
      weight: 0.15
    base: 19.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.46
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 13.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.5
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EpicTexting Domain Security
  slug: epictexting-app-domain-security
  summary_line: TLSv1.3
slug: epictexting-app
tags:
- SMS
- Artificial Intelligence
- ChatGPT
- Twilio
- Automation
- Messaging
website: https://epictexting.app/
---
