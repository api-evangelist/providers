---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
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
  score: 22.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for integrating AI‑driven telephony via Aitocall, documented at the developer portal.
  name: Aitocall API
  slug: aitocall-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/aitocall-com/llms/aitocall-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aitocall-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/aitocall-com/mcp/aitocall-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aitocall-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aitocall-com/well-known/aitocall-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aitocall-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/aitocall-com/hosts/aitocall-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aitocall-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/aitocall-com/vendors/aitocall-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aitocall-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aitocall-com/security/aitocall-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aitocall-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aitocall.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.aitocall.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.aitocall.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.aitocall.com/#pricing
- group: operate
  title: ''
  type: Support
  url: https://www.aitocall.com/#faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aitocall.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aitocall.com/privacy
- group: commercial
  href: https://artifacts.apis.io/aitocall-com/terms/aitocall-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aitocall-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aitocall-com/privacy/aitocall-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aitocall-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aitocall-com/eligibility/aitocall-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aitocall-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aitocall-com/ai-preferences/aitocall-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aitocall-com-ai-preferences.yml
coverage:
  checked: '2026-11-01'
  detail: Documentation is publicly accessible but provides no machine‑readable OpenAPI, GraphQL, AsyncAPI, or other contract.
  evidence:
  - status: 200
    url: https://www.aitocall.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: Aitocall is an AI‑powered telephony service that enables users to place phone calls simply by speaking to large language models such as Claude or ChatGPT. By connecting these AI chat agents to a telephone gateway, Aitocall translates spoken prompts into calls, records conversations, summarizes them, and provides call logs. The platform offers a web interface with pricing tiers, FAQs, and documentation for developers to integrate voice calling into AI applications. It targets Korean users but is accessible globally.
image: https://www.aitocall.com/brand/aitocall-wordmark-light.svg
layout: provider
mcp_servers:
- description: Remote MCP server at www.aitocall.com.
  name: Aitocall MCP Server
  slug: aitocall-com-mcp-yml
modified: '2026-11-01'
name: Aitocall
nav: Providers
network: true
overview: 'Aitocall is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Telephony, Voice, Communications, and Korean.


  Aitocall''s developer surface includes documentation, getting-started guide, pricing, support, and 13 more developer resources.'
plans:
- name: Aitocall Plans Pricing
  plan_count: 0
  slug: aitocall-com-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Aitocall Rate Limits
  slug: aitocall-com-rate-limits
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 18.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.05
  coverage:
    artifact_dirs: 26
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.1
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aitocall-com/aitocall-com-2026-12-08T092437.png
security:
- kind: authentication
  name: Aitocall Authentication
  slug: aitocall-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Aitocall Domain Security
  slug: aitocall-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: aitocall-com
tags:
- Artificial Intelligence
- Telephony
- Voice
- Communications
- Korean
website: https://www.aitocall.com/
---
