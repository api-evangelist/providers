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
    agent_skills: false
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
    mcp_registry_listing: listed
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Caimera AI visual production platform
  name: Caimera API
  slug: caimera-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/caimera-ai/plans/caimera-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/caimera-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/caimera-ai/llms/caimera-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/caimera-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/caimera-ai/mcp/caimera-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/caimera-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/caimera-ai/well-known/caimera-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/caimera-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/caimera-ai/hosts/caimera-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/caimera-ai-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.caimera.ai/
- group: operate
  title: ''
  type: ChangeLog
  url: https://app.caimera.ai/changelog
- group: auth
  href: https://artifacts.apis.io/caimera-ai/security/caimera-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/caimera-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.caimera.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.caimera.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.caimera.ai/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.caimera.ai/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://help.caimera.ai/en/
- group: docs
  title: ''
  type: Documentation
  url: https://help.caimera.ai/en/
- group: commercial
  href: https://artifacts.apis.io/caimera-ai/terms/caimera-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/caimera-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/caimera-ai/privacy/caimera-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/caimera-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/caimera-ai/compliance/caimera-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/caimera-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/caimera-ai/eligibility/caimera-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/caimera-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/caimera-ai/ai-preferences/caimera-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/caimera-ai-ai-preferences.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://help.caimera.ai/mcp/v1
  - status: 401
    url: https://app.caimera.ai/api/mcp
  - status: 200
    url: https://caimera.ai/
  reason: partner-login
  state: gated
created: '2026-11-03'
description: On-brand fashion visuals from sketch to sale. Caimera provides an AI visual production platform for fashion teams, offering AI fashion models, flat‑lay to on‑model catalog, editorials, video and tech packs in one solution. Try free.
image: https://framerusercontent.com/images/XdXXVRqvEk3ykrFjNO2zskNkyM.png
layout: provider
mcp_servers:
- description: Remote MCP server at help.caimera.ai.
  name: Caimera MCP Server
  slug: caimera-ai-mcp-yml
modified: '2026-11-03'
name: Caimera
nav: Providers
network: true
overview: 'Caimera is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Fashion, Visual-Production, Platform, and Image Generation.


  Caimera''s developer surface includes changelog, pricing, support, documentation, and 15 more developer resources.'
plans:
- name: Caimera Plans Pricing
  plan_count: 5
  slug: caimera-ai-plans-pricing
random_paper: 9
score:
  band: thin
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.39
      facet: regulatory
      mean: 17.9
      score: 20.5
      weight: 0.15
    base: 26.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.62
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 14.0
    discoverability: 66.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/caimera-ai/caimera-ai-2026-12-08T195147.png
security:
- kind: domain-security
  name: Caimera Domain Security
  slug: caimera-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: caimera-ai
tags:
- Artificial Intelligence
- Fashion
- Visual-Production
- Platform
- Image Generation
website: https://www.caimera.ai/
---
