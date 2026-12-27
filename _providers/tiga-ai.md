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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/tiga-ai/plans/tiga-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tiga-ai-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://tiga.ai/security/
- group: agent
  href: https://artifacts.apis.io/tiga-ai/llms/tiga-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tiga-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/tiga-ai/well-known/tiga-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tiga-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/tiga-ai/hosts/tiga-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tiga-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/tiga-ai/integrations/tiga-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tiga-ai-integration-edges.yml
- group: company
  title: ''
  type: Website
  url: https://tiga.ai
- group: auth
  href: https://artifacts.apis.io/tiga-ai/security/tiga-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tiga-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tiga-ai/security/tiga-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tiga-ai-domain-security.yml
- group: auth
  title: ''
  type: TrustCenterPage
  url: https://trust.tiga.ai/
- group: auth
  title: ''
  type: Security
  url: https://tiga.ai/security/
- group: company
  title: ''
  type: Blog
  url: https://tiga.ai/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://tiga.ai/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tiga.ai/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tiga.ai/master-agreement
- group: operate
  title: ''
  type: Support
  url: https://tiga.ai/frequently-asked-questions/
- group: build
  title: ''
  type: Integrations
  url: https://tiga.ai/integrations/
- group: company
  title: ''
  type: AboutUs
  url: https://tiga.ai/about/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tiga-ai
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@TigaSalesAI
coverage:
  checked: '2026-12-25'
  detail: tiga.ai publishes no API reference, developer portal or spec. Its FAQ claims "built-in MCP servers" for Claude Code/OpenClaw but documents no endpoint or tools. The only machine-readable surfaces on the host are WordPress/WooCommerce plugin endpoints (the auto-generated llms.txt, the WooCommerce Store API at /wp-json/wc/store/v1, and a 401 WordPress MCP adapter), not the Tiga product.
  evidence:
  - status: 200
    url: https://tiga.ai/frequently-asked-questions/
  - status: 200
    url: https://tiga.ai/llms.txt
  - status: 200
    url: https://tiga.ai/.well-known/oauth-protected-resource
  - status: 401
    url: https://tiga.ai/wp-json/mcp/mcp-oauth-server
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Tiga AI (operated by Tiga Labs; site footer reads Tiga.AI) is an AI go-to-market platform that gives sellers and marketers an "AI Revenue Teammate" living in Slack or Microsoft Teams. Prompted in natural language, it researches buying signals, builds and enriches target account and contact lists, keeps CRM records up to date and runs personalized outbound sequences, with solutions for events and tradeshows, healthcare tech, and staffing and recruiting teams. The company was founded by Andre Yee, previously founder and CEO of Triblio.
image: https://tiga.ai/wp-content/uploads/2025/10/Tiga-AI-logo-200x83-1.png
layout: provider
modified: '2026-12-25'
name: Tiga AI
nav: Providers
network: true
overview: 'Tiga AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Sales, Go-To-Market, and Buyer Signals.


  Tiga AI''s developer surface includes engineering blog, pricing, support, YouTube channel, and 16 more developer resources.'
plans:
- name: Tiga AI Plans Pricing
  plan_count: 4
  slug: tiga-ai-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Tiga AI Rate Limits
  slug: tiga-ai-rate-limits
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 20.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.38
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tiga AI Domain Security
  slug: tiga-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Tiga AI Trust Center
  slug: tiga-ai-trust-center
  summary_line: SOC 2, ISO 27001
slug: tiga-ai
tags:
- Company
- Artificial Intelligence
- Sales
- Go-To-Market
- Buyer Signals
- Sales Automation
- Data Enrichment
- CRM
website: https://tiga.ai
---
