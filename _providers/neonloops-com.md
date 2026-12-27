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
- description: API for Neon Loops visual workflow builder
  name: Neon Loops API
  slug: neon-loops-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/neonloops-com/llms/neonloops-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neonloops-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/neonloops-com/well-known/neonloops-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/neonloops-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/neonloops-com/hosts/neonloops-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/neonloops-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://neonloops.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://neonloops.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://neonloops.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.neonloops.com/auth/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/neonloops
- group: auth
  href: https://artifacts.apis.io/neonloops-com/security/neonloops-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neonloops-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://neonloops.com/
coverage:
  checked: '2026-11-19'
  detail: API reference page returns 404 and site renders only JavaScript shell, no machine‑readable spec found.
  evidence:
  - status: 404
    url: https://app.neonloops.com/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: Neon Loops is a visual agentic workflow builder that lets you design AI‑agent‑driven workflows. Users can create step‑by‑step processes where AI agents perform open‑ended tasks for minutes or hours, supporting multi‑model, no‑keys, and long‑running workflows. The platform offers a no‑code interface, multi‑agent orchestration, and integration with large language models, enabling durable AI automation.
image: https://neonloops.com/opengraph-image.png?opengraph-image.2-k47gmcum9ei.png
layout: provider
modified: '2026-11-19'
name: Neon Loops
nav: Providers
network: true
overview: 'Neon Loops is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Workflows, No-Code, and Automation.


  Neon Loops'' developer surface includes pricing and 9 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 14.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.14
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.1
  provenance:
    mcp: unknown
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
  name: Neon Loops Domain Security
  slug: neonloops-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: neonloops-com
tags:
- Company
- Artificial Intelligence
- Workflows
- No-Code
- Automation
website: https://neonloops.com/
---
