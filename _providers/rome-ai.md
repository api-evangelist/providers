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
    agent_skills: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/rome-ai/hosts/rome-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rome-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/rome-ai/vendors/rome-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rome-ai-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://rome.ai
- group: company
  title: ''
  type: About
  url: https://rome.ai/about
- group: operate
  title: ''
  type: Contact
  url: https://rome.ai/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rome-hq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ai-rome
- group: other
  title: ''
  type: X
  url: https://x.com/RomeAIHQ
- group: auth
  href: https://artifacts.apis.io/rome-ai/security/rome-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rome-ai-domain-security.yml
coverage:
  checked: '2026-12-23'
  detail: Rome AI describes itself on rome.ai as an AI lab "quietly building something new" in stealth; its site has only about/founder/contact/projects pages, /docs and /pricing return 404, its GitHub org holds only a .github profile repo, and api.rome.ai does not resolve.
  evidence:
  - status: 200
    url: https://rome.ai
  - status: 200
    url: https://rome.ai/about
  - status: 404
    url: https://rome.ai/docs
  - status: 404
    url: https://rome.ai/llms.txt
  - status: 200
    url: https://github.com/rome-hq
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Rome AI is a San Francisco AI lab founded in 2021 by Craig Weiss (formerly engineer #20 at Scale AI) and backed by Y Combinator (W22). It began as Rome Trucking, a free load board that aggregated high-paying freight loads for truck drivers, which has since been sunset; the company also lists Rome Money, a tool that keeps unused credit cards open with small automatic purchases. Rome AI is currently building a new product in stealth and publishes no public API, developer documentation or SDKs.'
image: https://rome.ai/og.png?v=5
layout: provider
modified: '2026-12-23'
name: Rome AI
nav: Providers
network: true
overview: Rome AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Lab, Stealth, and Y Combinator.
random_paper: 2
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.49
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rome AI Domain Security
  slug: rome-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rome-ai
tags:
- Company
- Artificial Intelligence
- AI Lab
- Stealth
- Y Combinator
- San Francisco
- Trucking
website: https://rome.ai
---
