---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 26.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for TraderWAI platform connecting AI models to brokerage accounts, documented at the developer portal.
  name: TraderWAI API
  slug: traderwai-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/traderwai-com/mcp/traderwai-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/traderwai-com-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/traderwai-com/llms/traderwai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/traderwai-com-llms.txt
- group: other
  href: https://artifacts.apis.io/traderwai-com/hosts/traderwai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/traderwai-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://traderwai.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://traderwai.com/en/privacy
- group: start
  title: ''
  type: Login
  url: https://traderwai.com/en/login
- group: auth
  href: https://artifacts.apis.io/traderwai-com/security/traderwai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/traderwai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://traderwai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://traderwai.com/en/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://traderwai.com/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://traderwai.com/en/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://traderwai.com/en/status
- group: start
  title: ''
  type: DeveloperPortal
  url: https://traderwai.com/en
- group: commercial
  href: https://artifacts.apis.io/traderwai-com/terms/traderwai-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/traderwai-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/traderwai-com/privacy/traderwai-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/traderwai-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/traderwai-com/eligibility/traderwai-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/traderwai-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/traderwai-com/ai-preferences/traderwai-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/traderwai-com-ai-preferences.yml
coverage:
  checked: '2026-10-30'
  detail: Documentation is a JavaScript-rendered site with no accessible OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://traderwai.com/en/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: TraderWAI provides a platform that connects large language model AIs such as Claude, ChatGPT, Gemini, and others directly to users' brokerage accounts, enabling AI-driven analysis, order suggestions, and automated execution with user-defined risk controls. The service offers a free forever plan, no credit-card required, and supports multiple brokers. It includes documentation, pricing details, a blog, investor information, and a status page, all accessible via its website.
layout: provider
modified: '2026-10-30'
name: traderwai-com
nav: Providers
network: true
overview: 'traderwai-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Trading, Brokerage, Automation, and Platform.


  traderwai-com''s developer surface includes documentation, pricing, engineering blog, and 14 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.82
      facet: regulatory
      mean: 20.6
      score: 8.5
      weight: 0.15
    base: 22.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.33
  coverage:
    artifact_dirs: 16
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 63.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.3
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/traderwai-com/traderwai-com-2026-11-03T145001.png
security:
- kind: domain-security
  name: traderwai-com Domain Security
  slug: traderwai-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: traderwai-com
tags:
- Artificial Intelligence
- Trading
- Brokerage
- Automation
- Platform
website: https://traderwai.com/
---
