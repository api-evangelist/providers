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
    agent_skills: documented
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
  score: 3.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Inlay Agentic Access
  operation_count: 1
  slug: inlay-dev-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: AI readiness audit API. Analyze any website across 11 criteria for AI agent discoverability.
  name: Inlay API
  slug: inlay-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/inlay-dev/agentic-access/inlay-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/inlay-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/inlay-dev/plans/inlay-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inlay-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/inlay-dev/rules/inlay-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/inlay-dev-rules.yml
- group: agent
  href: https://artifacts.apis.io/inlay-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/inlay-dev/conformance/inlay-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inlay-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/inlay-dev/llms/inlay-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inlay-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/inlay-dev/hosts/inlay-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inlay-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/inlay-dev/vendors/inlay-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inlay-dev-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://inlay.dev/register
- group: commercial
  title: ''
  type: Pricing
  url: https://www.inlay.dev/pricing
- group: docs
  title: ''
  type: APIReference
  url: https://www.inlay.dev/llms-full.txt
- group: auth
  href: https://artifacts.apis.io/inlay-dev/security/inlay-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inlay-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inlay.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://www.inlay.dev/
- group: company
  title: ''
  type: Blog
  url: https://www.inlay.dev/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.inlay.dev/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.inlay.dev/terms
- group: start
  title: ''
  type: GettingStarted
  url: https://www.inlay.dev/login
created: '2026-11-12'
description: Inlay provides AI readiness and optimization services for websites, offering automated audits, structured data injection, and a proprietary MCP server that makes site content discoverable to AI agents like Claude, ChatGPT, and Perplexity. Their platform includes a free AI audit, easy integration via plugins for WordPress, Shopify, Wix, Squarespace, and a single‑script tag for any site, helping businesses improve AI visibility, trust, and SEO performance.
image: https://inlay.dev/opengraph-image?d4b2873ade07ef74
layout: provider
modified: '2026-11-12'
name: Inlay
nav: Providers
network: true
overview: 'Inlay is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, SEO, Optimization, MCP, and Analytics.


  The Inlay catalog on APIs.io includes 1 Spectral governance ruleset.


  Inlay''s developer surface includes signup flow, pricing, API reference, documentation, engineering blog, getting-started guide, and 12 more developer resources.'
plans:
- name: Inlay Plans Pricing
  plan_count: 4
  slug: inlay-dev-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Inlay API Rules
  rule_count: 15
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 1
  slug: inlay-dev-rules
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 29.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.87
  coverage:
    artifact_dirs: 17
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 36.5
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.9
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inlay-dev/inlay-dev-2026-12-08T220612.png
security:
- kind: domain-security
  name: Inlay Domain Security
  slug: inlay-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: inlay-dev
tags:
- Artificial Intelligence
- SEO
- Optimization
- MCP
- Analytics
- Company
website: https://inlay.dev/
---
