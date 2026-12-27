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
api_count: 1
apis:
- description: Marketplace API for discovering and integrating AI agent skills. Documentation is available at the provider's site.
  name: Agent Skills API
  slug: agent-skills-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/agent-skills-cc/llms/agent-skills-cc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agent-skills-cc-llms.txt
- group: other
  href: https://artifacts.apis.io/agent-skills-cc/hosts/agent-skills-cc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agent-skills-cc-hosts.yml
- group: other
  href: https://artifacts.apis.io/agent-skills-cc/vendors/agent-skills-cc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agent-skills-cc-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agent-skills.cc/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agent-skills.cc/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://agent-skills.cc/claude-skills/documentation
- group: auth
  href: https://artifacts.apis.io/agent-skills-cc/security/agent-skills-cc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agent-skills-cc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agent-skills.cc/
- group: company
  title: ''
  type: Blog
  url: https://agent-skills.cc/blog
- group: operate
  title: ''
  type: Support
  url: https://agent-skills.cc/
coverage:
  detail: Provider's documentation pages are rendered via JavaScript and no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://agent-skills.cc/claude-skills/documentation
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-06'
description: Agent Skills (agent-skills.cc) operates a curated marketplace of AI agent skills, offering over a thousand reusable code and prompt packages for Claude, ChatGPT, and other large language models. The platform enables developers to discover, copy, and integrate skills ranging from code generation to data analysis, with community contributions and open‑source licensing. It serves as a hub for AI‑enhanced tooling, providing documentation, support, and a growing ecosystem of prompts and agents.
image: https://agent-skills.cc/preview.png
layout: provider
modified: '2026-12-06'
name: Agent Skills (agent-skills.cc)
nav: Providers
network: true
overview: 'Agent Skills (agent-skills.cc) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketplace, Skills, Claude, and Open Source.


  Agent Skills (agent-skills.cc)''s developer surface includes documentation, engineering blog, support, and 7 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 13.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.18
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agent-skills-cc/agent-skills-cc-2026-12-08T091539.png
security:
- kind: domain-security
  name: Agent Skills (agent-skills.cc) Domain Security
  slug: agent-skills-cc-domain-security
  summary_line: TLSv1.3 · HSTS
slug: agent-skills-cc
tags:
- Artificial Intelligence
- Marketplace
- Skills
- Claude
- Open Source
website: https://agent-skills.cc/
---
