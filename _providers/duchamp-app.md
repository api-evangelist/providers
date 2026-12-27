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
    agent_skills: verified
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
  score: 21.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/duchamp-app/plans/duchamp-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/duchamp-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/duchamp-app/llms/duchamp-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/duchamp-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/duchamp-app/well-known/duchamp-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/duchamp-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/duchamp-app/hosts/duchamp-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/duchamp-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/duchamp-app/vendors/duchamp-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/duchamp-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://duchamp.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://duchamp.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://duchamp.app/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/duchamp-app
- group: auth
  href: https://artifacts.apis.io/duchamp-app/security/duchamp-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/duchamp-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://duchamp.app/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/duchamp-app/duchamp
coverage:
  checked: '2026-11-06'
  detail: Documentation pages are rendered client‑side JavaScript, preventing machine‑readable contract discovery.
  evidence:
  - status: 200
    url: https://duchamp.app/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-06'
description: Duchamp (뒤샹) is a competitive advertising analysis tool that aggregates Meta ads for competitors, providing daily updates on new, paused, and long-running ads. It offers AI‑enhanced insights via Claude Code·Codex MCP, delivering ad copy, landing pages, keyframes, and transcription data for deep market research.
image: https://duchamp.app/opengraph-image.png?opengraph-image.1e2v4xjwtbxsd.png
layout: provider
modified: '2026-11-06'
name: Duchamp
nav: Providers
network: true
overview: 'Duchamp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, Competitive Intelligence, Artificial Intelligence, and Marketing.


  Duchamp''s developer surface includes pricing and 11 more developer resources.'
plans:
- name: Duchamp Plans Pricing
  plan_count: 2
  slug: duchamp-app-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 15.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.18
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 6.3
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/duchamp-app/duchamp-app-2026-12-08T202944.png
security:
- kind: domain-security
  name: Duchamp Domain Security
  slug: duchamp-app-domain-security
  summary_line: TLSv1.3 · HSTS
slug: duchamp-app
tags:
- Company
- Advertising
- Competitive Intelligence
- Artificial Intelligence
- Marketing
- Analytics
website: https://duchamp.app/
---
