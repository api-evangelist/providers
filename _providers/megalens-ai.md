---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: partial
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for MegaLens AI code review service (MCP endpoint, currently gated).
  name: MegaLens AI API
  slug: megalens-ai-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/megalens-ai/plans/megalens-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/megalens-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/megalens-ai/llms/megalens-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/megalens-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/megalens-ai/well-known/megalens-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/megalens-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/megalens-ai/hosts/megalens-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/megalens-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/megalens-ai/vendors/megalens-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/megalens-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/megalens-ai/packages/megalens-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/megalens-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/megalens-ai/packages/megalens-ai-packages.yml
  title: ''
  type: Packages
  url: packages/megalens-ai-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://megalens.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://megalens.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://megalens.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://megalens.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/megalens
- group: auth
  href: https://artifacts.apis.io/megalens-ai/security/megalens-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/megalens-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://megalens.ai/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/megalens/megalens-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/megalens/megalens-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/megalens/openclaw-google-access-pollar
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://megalens.ai/api/mcp
  - status: 200
    url: https://megalens.ai/
  reason: partner-login
  state: gated
created: '2026-11-18'
description: MegaLens.ai provides AI‑assisted code review, catching mistakes introduced by AI coding assistants before they reach your git history. It offers multiple review tiers, integrates with popular AI models like Claude, Codex, Gemini, and supports OAuth connectors. The service aims to improve software security and reliability by surfacing logic, security, and behavior bugs early.
image: https://megalens.ai/og-image.png
layout: provider
modified: '2026-11-18'
name: MegaLens.ai
nav: Providers
network: true
overview: 'MegaLens.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Code Review, Developer Tools, Security, and Automation.


  MegaLens.ai''s developer surface includes pricing, engineering blog, and 15 more developer resources.'
plans:
- name: MegaLens.ai Plans Pricing
  plan_count: 3
  slug: megalens-ai-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 20.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.24
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 15.6
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.2
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/megalens-ai/megalens-ai-2026-12-08T230643.png
security:
- kind: domain-security
  name: MegaLens.ai Domain Security
  slug: megalens-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: megalens-ai
tags:
- Artificial Intelligence
- Code Review
- Developer Tools
- Security
- Automation
website: https://megalens.ai/
---
