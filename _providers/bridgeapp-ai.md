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
    agent_skills: documented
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/bridgeapp-ai/plans/bridgeapp-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bridgeapp-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/bridgeapp-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/bridgeapp-ai/well-known/bridgeapp-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bridgeapp-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/bridgeapp-ai/hosts/bridgeapp-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bridgeapp-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bridgeapp.ai/legal/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://bridgeapp.ai/resources/help-center
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bridgeapp.ai/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://bridgeapp.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://bridgeapp.ai/resources/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://coder.bridgeapp.ai/getting-started/overview/
- group: auth
  href: https://artifacts.apis.io/bridgeapp-ai/security/bridgeapp-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bridgeapp-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bridgeapp.ai/
- group: commercial
  href: https://artifacts.apis.io/bridgeapp-ai/terms/bridgeapp-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bridgeapp-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bridgeapp-ai/privacy/bridgeapp-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bridgeapp-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bridgeapp-ai/eligibility/bridgeapp-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bridgeapp-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bridgeapp-ai/ai-preferences/bridgeapp-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bridgeapp-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bridgeapp-ai/data-license/bridgeapp-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bridgeapp-ai-data-license.yml
coverage:
  checked: '2026-11-03'
  detail: Provider docs are rendered via JavaScript and no machine‑readable OpenAPI or other contract could be found.
  evidence:
  - status: 200
    url: https://bridgeapp.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-03'
description: BridgeApp provides an on‑premise AI‑powered workspace for teams, enabling creation, management and sharing of knowledge through documents, copilots, tasks and chat. It offers a unified platform for AI agents, collaborative task handling, and a searchable knowledge base, targeting enterprises seeking integrated AI assistance in their workflows.
image: https://bridgeapp.ai/_next/image?url=%2Fassets%2Flogo.png&w=256&q=75
layout: provider
modified: '2026-11-03'
name: BridgeApp
nav: Providers
network: true
overview: 'BridgeApp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Workspace, Team, Collaboration, and Knowledge Base.


  BridgeApp''s developer surface includes support, pricing, engineering blog, getting-started guide, and 13 more developer resources.'
plans:
- name: BridgeApp Plans Pricing
  plan_count: 3
  slug: bridgeapp-ai-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 15.1
      score: 7.2
      weight: 0.15
    base: 14.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.98
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.0
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BridgeApp Domain Security
  slug: bridgeapp-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bridgeapp-ai
tags:
- Artificial Intelligence
- Workspace
- Team
- Collaboration
- Knowledge Base
website: https://bridgeapp.ai/
---
