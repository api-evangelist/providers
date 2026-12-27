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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/scalably-io/llms/scalably-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scalably-io-llms.txt
- group: other
  href: https://artifacts.apis.io/scalably-io/hosts/scalably-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/scalably-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/scalably-io/vendors/scalably-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/scalably-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scalably.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scalably.io/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://scalably.io/blog/
- group: auth
  href: https://artifacts.apis.io/scalably-io/security/scalably-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scalably-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scalably.io/
coverage:
  checked: '2026-12-24'
  detail: OpenAPI spec at https://api.scalably.io/openapi.json requires authentication and no public spec is available.
  evidence:
  - status: 401
    url: https://api.scalably.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: ScalablyAI builds an AI workforce platform that embeds autonomous agents into business tools. The platform runs inside Slack, Telegram, WhatsApp, web and integrates with Klaviyo, Sheets, Asana, Meta Ads, Shopify, delivering finished work, reports, campaigns, and leads without human intervention. It offers a configurable runtime, versioned per company, with isolated, permissioned execution.
image: https://scalably.io/og/index.png
layout: provider
modified: '2026-12-24'
name: ScalablyAI
nav: Providers
network: true
overview: 'ScalablyAI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Operations Platform, CRM Integration, and ERP Integration.


  ScalablyAI''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 8.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.68
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ScalablyAI Domain Security
  slug: scalably-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scalably-io
tags:
- AI Agents
- Operations Platform
- CRM Integration
- ERP Integration
website: https://scalably.io/
---
