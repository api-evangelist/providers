---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
api_count: 1
apis:
- description: API for Elijah Desent as described in the documentation.
  name: Elijah Desent API
  slug: elijah-desent-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/elijahdesent-com/authentication/elijahdesent-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/elijahdesent-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/elijahdesent-com/llms/elijahdesent-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elijahdesent-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/elijahdesent-com/well-known/elijahdesent-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/elijahdesent-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/elijahdesent-com/hosts/elijahdesent-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elijahdesent-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/elijahdesent-com/vendors/elijahdesent-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/elijahdesent-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.elijahdesent.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://www.elijahdesent.com/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.elijahdesent.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://www.elijahdesent.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.elijahdesent.com/website-chat-for-churches/setup
- group: auth
  href: https://artifacts.apis.io/elijahdesent-com/security/elijahdesent-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elijahdesent-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://elijahdesent.com/
coverage:
  checked: '2026-11-06'
  detail: Documentation pages exist but no machine‑readable API contract was found.
  evidence:
  - status: 200
    url: https://www.elijahdesent.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-06'
description: Elijah Desent provides AI‑assisted website design and an editing plugin that lets businesses modify their live site by chatting with ChatGPT or Claude. The service includes custom, mobile‑first design, hosting, domain, SSL, email, analytics, and ongoing support for a monthly fee. It is offered to churches, real‑estate agents, gyms, home and local service providers, nonprofits, and other small businesses.
layout: provider
modified: '2026-11-06'
name: elijahdesent-com
nav: Providers
network: true
overview: 'elijahdesent-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Website Design, AI Editing, Hosting, Small Business, and Churches.


  elijahdesent-com''s developer surface includes authentication, signup flow, documentation, getting-started guide, and 8 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 18.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.15
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.1
  provenance:
    mcp: unknown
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
security:
- kind: authentication
  name: elijahdesent-com Authentication
  slug: elijahdesent-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: elijahdesent-com Domain Security
  slug: elijahdesent-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: elijahdesent-com
tags:
- Website Design
- AI Editing
- Hosting
- Small Business
- Churches
- Real Estate
- Non-Profit
- Gyms
website: https://elijahdesent.com/
---
