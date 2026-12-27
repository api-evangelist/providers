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
api_count: 1
apis:
- description: API for PAPI platform, documented at https://getpapi.ai/docs/guide
  name: PAPI API
  slug: papi-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/getpapi-ai/plans/getpapi-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getpapi-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/getpapi-ai/changelog/getpapi-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/getpapi-ai-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://getpapi.ai/trust
- group: auth
  title: ''
  type: Security
  url: https://getpapi.ai/privacy
- group: agent
  href: https://artifacts.apis.io/getpapi-ai/llms/getpapi-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getpapi-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/getpapi-ai/well-known/getpapi-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getpapi-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/getpapi-ai/well-known/getpapi-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getpapi-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/getpapi-ai/hosts/getpapi-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getpapi-ai-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://getpapi.ai/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://getpapi.ai/changelog
- group: auth
  href: https://artifacts.apis.io/getpapi-ai/security/getpapi-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/getpapi-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/getpapi-ai/security/getpapi-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getpapi-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getpapi-ai/security/getpapi-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getpapi-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getpapi.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://getpapi.ai/docs/guide
- group: docs
  title: ''
  type: APIReference
  url: https://getpapi.ai/docs/guide
- group: start
  title: ''
  type: GettingStarted
  url: https://getpapi.ai/docs/guide/quick-start
- group: operate
  title: ''
  type: Support
  url: https://getpapi.ai/contact
- group: company
  title: ''
  type: Blog
  url: https://getpapi.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getpapi/papi
- group: commercial
  title: ''
  type: Pricing
  url: https://getpapi.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getpapi.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getpapi.ai/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://getpapi.ai/status
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/getpapi/cliffcheck
created: '2026-11-10'
description: PAPI provides end-to-end project management for AI builders, enabling teams to plan, build, review, and learn within a shared board. Founded by Cathal O'Sullivan, the platform grew from personal workflows of copying tasks between AI chats into a cohesive system that streamlines AI‑driven product development. PAPI offers features such as task planning, automated builds, real‑time updates, and integrations with popular AI tools, aiming to reduce chaos and improve collaboration across AI projects.
image: https://getpapi.ai/opengraph-image?44121e558816dea8
layout: provider
modified: '2026-11-10'
name: PAPI
nav: Providers
network: true
overview: 'PAPI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Project Management, Collaboration, Productivity, and Platform.


  PAPI''s developer surface includes changelog, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 18 more developer resources.'
plans:
- name: PAPI Plans Pricing
  plan_count: 3
  slug: getpapi-ai-plans-pricing
random_paper: 33
score:
  band: thin
  composite: 38.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 36.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.27
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.2
    discoverability: 75.0
    operational_transparency: 42.9
  previous_composite: 38.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getpapi-ai/getpapi-ai-2026-12-08T212139.png
security:
- kind: domain-security
  name: PAPI Domain Security
  slug: getpapi-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PAPI Vulnerability Disclosure
  slug: getpapi-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: PAPI Trust Center
  slug: getpapi-ai-trust-center
  summary_line: trust center published
slug: getpapi-ai
tags:
- Artificial Intelligence
- Project Management
- Collaboration
- Productivity
- Platform
website: https://getpapi.ai/
---
