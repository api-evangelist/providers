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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: HYPD provides AI co‑pilot for performance marketers, documented at https://docs.hypd.ai
  name: HYPD API
  slug: hypd-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/hypd-ai/plans/hypd-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hypd-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hypd-ai/changelog/hypd-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hypd-ai-changelog.yml
- group: agent
  href: https://artifacts.apis.io/hypd-ai/llms/hypd-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hypd-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/hypd-ai/a2a/hypd-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hypd-ai-a2a.yml
- group: other
  href: https://artifacts.apis.io/hypd-ai/hosts/hypd-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hypd-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/hypd-ai/vendors/hypd-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hypd-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hypd.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hypd.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hypd.ai/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hyPD-AI
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.hypd.ai/guides/resources/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.hypd.ai/resources/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.hypd.ai/getting-started/introduction
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hypd.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.hypd.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/hypd-ai/security/hypd-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hypd-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hypd.ai/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hypd-ai/ads-mcp-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hypd-ai/claude-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hypd-ai/hypd-grok-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hypd-ai/hypd-cursor-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hypd-ai/hypd-hermes-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.hypd.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.hypd.ai/.well-known/skills/index.json
coverage:
  checked: '2026-11-12'
  detail: Documentation is served via Mintlify with JavaScript rendering, no machine‑readable spec discovered.
  evidence:
  - status: 200
    url: https://docs.hypd.ai
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-11'
description: HYPD provides an AI co‑pilot for performance marketers, helping audit Google Ads, reduce wasted spend, and generate reports quickly. The platform is GDPR‑compliant, EU‑hosted, and integrates with major paid‑media channels to automate optimization and insights for agencies and brands.
image: https://www.hypd.ai/og-card?v=2
layout: provider
modified: '2026-11-11'
name: HYPD
nav: Providers
network: true
overview: 'HYPD is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Marketing, Advertising, and GDPR.


  HYPD''s developer surface includes changelog, pricing, engineering blog, getting-started guide, documentation, API reference, and 18 more developer resources.'
plans:
- name: HYPD Plans Pricing
  plan_count: 5
  slug: hypd-ai-plans-pricing
random_paper: 4
score:
  band: emerging
  composite: 25.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 26.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.66
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 36.5
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 25.7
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
screenshot: https://apis.io/screenshots/hypd-ai/hypd-ai-2026-12-08T215612.png
security:
- kind: domain-security
  name: HYPD Domain Security
  slug: hypd-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hypd-ai
tags:
- Company
- Artificial Intelligence
- Marketing
- Advertising
- GDPR
website: https://www.hypd.ai/
---
