---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
  href: https://artifacts.apis.io/cofoundagent-ai/plans/cofoundagent-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cofoundagent-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/cofoundagent-ai/llms/cofoundagent-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cofoundagent-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/cofoundagent-ai/hosts/cofoundagent-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cofoundagent-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/cofoundagent-ai/vendors/cofoundagent-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cofoundagent-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cofoundagent.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cofoundagent.ai/privacy
- group: auth
  href: https://artifacts.apis.io/cofoundagent-ai/security/cofoundagent-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cofoundagent-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cofoundagent.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://cofoundagent.ai/how-it-works
- group: commercial
  title: ''
  type: Pricing
  url: https://cofoundagent.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://cofoundagent.ai/signup
created: '2026-11-04'
description: Cofound Agent is an AI‑powered directory that helps you find human co‑founders. It searches, screens, and drafts introductions on your behalf, enabling founders to discover complementary partners quickly. The service is free for searching both sides of the directory, with a daily limit on cold outreach messages to prevent abuse.
image: https://cofoundagent.ai/og-image.png
layout: provider
modified: '2026-11-04'
name: Cofound Agent
nav: Providers
network: true
overview: 'Cofound Agent is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Directory, Co‑founders, Startups, and Platform.


  Cofound Agent''s developer surface includes documentation, pricing, signup flow, and 8 more developer resources.'
plans:
- name: Cofound Agent Plans Pricing
  plan_count: 1
  slug: cofoundagent-ai-plans-pricing
random_paper: 4
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 18.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.13
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 17.1
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: Cofound Agent Domain Security
  slug: cofoundagent-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cofoundagent-ai
tags:
- Artificial Intelligence
- Directory
- Co‑founders
- Startups
- Platform
- Company
website: https://cofoundagent.ai/
---
