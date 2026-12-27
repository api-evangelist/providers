---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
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
    auth_clarity: false
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://awardcast.ai
  baseurl_source: declared
  description: MCP tool list providing search, fetch, and forecasting utilities for US federal contract data.
  name: AwardCast AI MCP
  slug: awardcast-ai-mcp
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/awardcast-ai/plans/awardcast-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/awardcast-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/awardcast-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/awardcast-ai/llms/awardcast-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/awardcast-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/awardcast-ai/mcp/awardcast-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/awardcast-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/awardcast-ai/hosts/awardcast-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/awardcast-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/awardcast-ai/vendors/awardcast-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/awardcast-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://awardcast.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://awardcast.ai/legal/privacy
- group: auth
  href: https://artifacts.apis.io/awardcast-ai/security/awardcast-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/awardcast-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://awardcast.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://awardcast.ai/pricing
- group: commercial
  href: https://artifacts.apis.io/awardcast-ai/terms/awardcast-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/awardcast-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/awardcast-ai/privacy/awardcast-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/awardcast-ai-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/awardcast-ai/ai-preferences/awardcast-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/awardcast-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/awardcast-ai/data-license/awardcast-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/awardcast-ai-data-license.yml
created: '2026-11-02'
description: AwardCast AI forecasts the U.S. federal award price range, the competition you should expect, and how agencies have paid before, drawing from millions of real federal awards. The platform helps contractors and agencies make data‑driven bidding decisions.
image: https://awardcast.ai/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at awardcast.ai.
  name: AwardCast AI MCP Server
  slug: awardcast-ai-mcp-yml
modified: '2026-11-02'
name: AwardCast AI
nav: Providers
network: true
overview: 'AwardCast AI is listed with 1 API on the [APIs.io](https://apis.io/) network: MCP. Tagged areas include Artificial Intelligence, Forecasting, Government, Contracts, and Pricing.


  AwardCast AI''s developer surface includes pricing and 14 more developer resources.'
plans:
- name: AwardCast AI Plans Pricing
  plan_count: 5
  slug: awardcast-ai-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: AwardCast AI Rate Limits
  slug: awardcast-ai-rate-limits
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.65
      facet: regulatory
      mean: 13.3
      score: 9.0
      weight: 0.15
    base: 28.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.03
  coverage:
    artifact_dirs: 28
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 6.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.0
  provenance:
    conformance: unknown
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/awardcast-ai/awardcast-ai-2026-12-08T193518.png
security:
- kind: authentication
  name: AwardCast AI Authentication
  slug: awardcast-ai-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: AwardCast AI Domain Security
  slug: awardcast-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: awardcast-ai-search
  slug: awardcast-ai-search
  url: https://artifacts.apis.io/awardcast-ai/skills/awardcast-ai-search.md
slug: awardcast-ai
tags:
- Artificial Intelligence
- Forecasting
- Government
- Contracts
- Pricing
website: https://awardcast.ai/
---
