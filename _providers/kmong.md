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
    agent_skills: partial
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.9
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/kmong/llms/kmong-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kmong-llms.txt
- group: other
  href: https://artifacts.apis.io/kmong/hosts/kmong-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kmong-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://kmong.com/support/expert-center
- group: start
  title: ''
  type: SignUp
  url: https://kmong.com/signup?next_page=/
- group: company
  title: ''
  type: Blog
  url: https://kmong.com/blog
- group: auth
  href: https://artifacts.apis.io/kmong/security/kmong-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kmong-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kmong.com
- group: agent
  title: ''
  type: AgentSkills
  url: https://kmong.com/.well-known/agent-skills/index.json
coverage:
  checked: '2026-12-05'
  detail: No machine‑readable API specification (OpenAPI/AsyncAPI/GraphQL) was found on any discovered host.
  evidence:
  - status: 200
    url: https://kmong.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Kmong (크몽) is a South Korean online marketplace that connects freelancers and experts with clients seeking services across categories such as IT programming, design, marketing, translation, and more. The platform enables users to post project requests, receive proposals, communicate directly, and complete work securely with escrow payment protection. It emphasizes vetted professionals, rating systems, and a range of tools to facilitate hiring and project management, catering to both individuals and businesses looking for skilled assistance.
image: https://static.cdn.kmong.com/assets/og/og-main@2x.png
layout: provider
modified: '2026-12-05'
name: Kmong
nav: Providers
network: true
overview: 'Kmong is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Marketplace, Freelancing, South Korea, Services, and Online Platform.


  Kmong''s developer surface includes support, signup flow, engineering blog, and 5 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 10.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.06
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 13.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kmong/kmong-2026-12-08T223107.png
security:
- kind: domain-security
  name: Kmong Domain Security
  slug: kmong-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kmong
tags:
- Marketplace
- Freelancing
- South Korea
- Services
- Online Platform
website: https://kmong.com
---
