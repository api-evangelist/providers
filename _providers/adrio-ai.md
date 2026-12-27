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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Adrio provides an API for managing ad creative workflows.
  name: Adrio API
  slug: adrio-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/adrio-ai/plans/adrio-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adrio-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/adrio-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/adrio-ai/changelog/adrio-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/adrio-ai-changelog.yml
- group: agent
  href: https://artifacts.apis.io/adrio-ai/llms/adrio-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adrio-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/adrio-ai/mcp/adrio-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/adrio-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/adrio-ai/well-known/adrio-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adrio-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/adrio-ai/hosts/adrio-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adrio-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/adrio-ai/vendors/adrio-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adrio-ai-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://adrio.ai/docs/changelog
- group: auth
  href: https://artifacts.apis.io/adrio-ai/security/adrio-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adrio-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://adrio.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://adrio.ai/docs
- group: docs
  title: ''
  type: Documentation
  url: https://adrio.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://adrio.ai/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://adrio.ai/contact
- group: company
  title: ''
  type: Blog
  url: https://adrio.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://adrio.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://adrio.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://adrio.ai/legal/privacy
- group: commercial
  href: https://artifacts.apis.io/adrio-ai/terms/adrio-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/adrio-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/adrio-ai/privacy/adrio-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adrio-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/adrio-ai/eligibility/adrio-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/adrio-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/adrio-ai/ai-preferences/adrio-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/adrio-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/adrio-ai/data-license/adrio-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/adrio-ai-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: Public documentation exists but no machine‑readable OpenAPI/GraphQL/AsyncAPI spec is published.
  evidence:
  - status: 200
    url: https://adrio.ai/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: Adrio is an AI‑powered creative studio that helps performance marketers design, generate, and launch Meta (Facebook and Instagram) ad creatives in seconds. Its Spark agent researches competitor ads, creates static and video assets, and automates testing and budgeting, offering a fast, data‑driven workflow for high‑converting campaigns.
image: https://adrio.ai/android-chrome-512x512.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.adrio.ai.
  name: Adrio MCP Server
  slug: adrio-ai-mcp-yml
modified: '2026-10-31'
name: Adrio
nav: Providers
network: true
overview: 'Adrio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Advertising, Creative, Meta, and Marketing.


  Adrio''s developer surface includes changelog, documentation, getting-started guide, support, engineering blog, pricing, and 18 more developer resources.'
plans:
- name: Adrio Plans Pricing
  plan_count: 4
  slug: adrio-ai-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Adrio Rate Limits
  slug: adrio-ai-rate-limits
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 30.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.28
  coverage:
    artifact_dirs: 28
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 43.5
    discoverability: 66.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.3
  provenance:
    conformance: unknown
    mcp: first-party
    skills: unknown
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
screenshot: https://apis.io/screenshots/adrio-ai/adrio-ai-2026-12-08T091225.png
security:
- kind: authentication
  name: Adrio Authentication
  slug: adrio-ai-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Adrio Domain Security
  slug: adrio-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: adrio-ai
tags:
- Artificial Intelligence
- Advertising
- Creative
- Meta
- Marketing
website: https://adrio.ai/
---
