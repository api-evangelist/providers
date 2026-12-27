---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
    agent_skills: verified
    agentic_access: derived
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
  score: 4.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: MailBeast Agentic Access
  operation_count: 1
  slug: mailbeast-ai-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Task-shaped REST API for campaigns, leads, deliverability, verification and lead discovery.
  name: MailBeast Public API
  slug: mailbeast-public-api
artifact_total: 4
common:
- group: docs
  title: ''
  type: Documentation
  url: https://developer.mailbeast.ai/
- group: agent
  href: https://artifacts.apis.io/mailbeast-ai/agentic-access/mailbeast-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mailbeast-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/mailbeast-ai/rules/mailbeast-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/mailbeast-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/mailbeast-ai/conformance/mailbeast-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mailbeast-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mailbeast-ai/llms/mailbeast-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mailbeast-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/mailbeast-ai/a2a/mailbeast-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/mailbeast-ai-a2a.yml
- group: other
  href: https://artifacts.apis.io/mailbeast-ai/hosts/mailbeast-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mailbeast-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/mailbeast-ai/vendors/mailbeast-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mailbeast-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mailbeast.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mailbeast.ai/privacy
- group: start
  title: ''
  type: Login
  url: https://app.mailbeast.ai/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://mailbeast.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://mailbeast.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.mailbeast.ai/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://developer.mailbeast.ai/api-reference/lead-finder/list-lead-searches
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mailbeast
- group: auth
  href: https://artifacts.apis.io/mailbeast-ai/security/mailbeast-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mailbeast-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mailbeast.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://mailbeast.ai/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.mailbeast.ai
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mailbeast/cold-email-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mailbeast/mailbeast-mcp
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://developer.mailbeast.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://developer.mailbeast.ai/.well-known/skills/index.json
created: '2026-11-17'
description: MailBeast is a flexible outreach engine for founders, agencies, and sales teams, offering personalized email campaigns at scale. It provides protected deliverability, dynamic variables, spintax, multi-step sequences, A/B testing, and manages replies in one place. The platform discovers local businesses from public directories, supplying verified emails and phone numbers, and supports unlimited SMTP accounts with automatic sender rotation and load balancing, all without per‑seat pricing or daily caps.
image: https://mailbeast.ai/og/home.png
layout: provider
modified: '2026-11-17'
name: MailBeast
nav: Providers
network: true
overview: 'MailBeast is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Email Outreach, Lead Finder, Sales Automation, and Local Business.


  The MailBeast catalog on APIs.io includes 1 Spectral governance ruleset.


  MailBeast''s developer surface includes documentation, changelog, engineering blog, getting-started guide, API reference, pricing, and 18 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: MailBeast API Rules
  rule_count: 5
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 1
  slug: mailbeast-ai-rules
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 27.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.18
  coverage:
    artifact_dirs: 16
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 45.8
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.2
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mailbeast-ai/mailbeast-ai-2026-12-08T225755.png
security:
- kind: domain-security
  name: MailBeast Domain Security
  slug: mailbeast-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mailbeast-ai
tags:
- Email Outreach
- Lead Finder
- Sales Automation
- Local Business
website: https://mailbeast.ai/
---
