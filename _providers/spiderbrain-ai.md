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
    cli: half
    consent_identity: signal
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
  score: 21.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Spiderbrain's deterministic context layer platform
  name: Spiderbrain API
  slug: spiderbrain-api
artifact_total: 2
common:
- group: build
  href: https://artifacts.apis.io/spiderbrain-ai/cli/spiderbrain-ai-cli.yml
  title: ''
  type: CLI
  url: cli/spiderbrain-ai-cli.yml
- group: agent
  href: https://artifacts.apis.io/spiderbrain-ai/llms/spiderbrain-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spiderbrain-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/spiderbrain-ai/well-known/spiderbrain-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spiderbrain-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/spiderbrain-ai/hosts/spiderbrain-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spiderbrain-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/spiderbrain-ai/vendors/spiderbrain-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spiderbrain-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://spiderbrain.ai/login/
- group: start
  title: ''
  type: GettingStarted
  url: https://spiderbrain.ai/blog/onboarding-from-days-to-hours/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.spiderbrain.ai</code
- group: auth
  href: https://artifacts.apis.io/spiderbrain-ai/security/spiderbrain-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spiderbrain-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spiderbrain.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://spiderbrain.ai/api/
- group: company
  title: ''
  type: Blog
  url: https://spiderbrain.ai/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spiderbrain.ai/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spiderbrain.ai/terms/
coverage:
  checked: '2026-11-25'
  detail: API reference page returns HTML rendered by JavaScript, no machine‑readable spec found.
  evidence:
  - status: 200
    url: https://spiderbrain.ai/api/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-25'
description: Spiderbrain provides a deterministic context layer for enterprise AI, enabling reproducible, auditable, and versioned knowledge across teams. Their platform ingests code and data to build a governed brain that supports impact analysis, compliance, and risk assessment, with APIs for integration into existing workflows.
image: https://spiderbrain.ai/og-card.png
layout: provider
modified: '2026-11-25'
name: Spiderbrain
nav: Providers
network: true
overview: 'Spiderbrain is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Enterprise, Knowledge Graph, and Compliance.


  Spiderbrain''s developer surface includes CLI, getting-started guide, API reference, engineering blog, and 10 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 18.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.91
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.9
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
  name: Spiderbrain Domain Security
  slug: spiderbrain-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: spiderbrain-ai
tags:
- Artificial Intelligence
- Enterprise
- Knowledge Graph
- Compliance
website: https://spiderbrain.ai/
---
