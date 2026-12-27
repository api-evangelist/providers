---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/neadlab-com/plans/neadlab-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/neadlab-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/neadlab-com/llms/neadlab-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neadlab-com-llms.txt
- group: other
  href: https://artifacts.apis.io/neadlab-com/hosts/neadlab-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/neadlab-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://neadlab.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://neadlab.com/datenschutz
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chrysogonus
- group: docs
  title: ''
  type: Documentation
  url: https://neadlab.com/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/chrysogonus/prompt-maker-studio/releases
- group: auth
  href: https://artifacts.apis.io/neadlab-com/security/neadlab-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neadlab-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://neadlab.com/
coverage:
  checked: '2026-11-19'
  detail: Documentation pages are rendered via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://neadlab.com/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: Prompt Maker Studio is an open-source prompt template editor and library that lets users save, fill in, and reuse their best AI prompts across assistants like ChatGPT, Claude, and Gemini. It offers a web-based interface for creating, managing, and sharing prompt collections, with features such as variable placeholders, versioning, and easy export to various AI platforms.
image: https://neadlab.com/landing/editor.png
layout: provider
modified: '2026-11-19'
name: Prompt Maker Studio
nav: Providers
network: true
overview: 'Prompt Maker Studio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Prompt Engineering, Open Source, Web App, and Productivity.


  Prompt Maker Studio''s developer surface includes documentation, changelog, and 8 more developer resources.'
plans:
- name: Prompt Maker Studio Plans Pricing
  plan_count: 2
  slug: neadlab-com-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 16.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.91
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.9
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: Prompt Maker Studio Domain Security
  slug: neadlab-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: neadlab-com
tags:
- Artificial Intelligence
- Prompt Engineering
- Open Source
- Web App
- Productivity
website: https://neadlab.com/
---
