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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/revexa-io/plans/revexa-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/revexa-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/revexa-io/llms/revexa-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/revexa-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/revexa-io/mcp/revexa-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/revexa-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/revexa-io/well-known/revexa-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/revexa-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/revexa-io/hosts/revexa-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/revexa-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/revexa-io/vendors/revexa-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/revexa-io-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://revexa.io/en/help
- group: operate
  title: ''
  type: ChangeLog
  url: https://revexa.io/en/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://revexa.io/en/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/revexa-io/security/revexa-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/revexa-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://revexa.io/
- group: docs
  title: ''
  type: Documentation
  url: https://revexa.io/en/docs
- group: docs
  title: ''
  type: APIReference
  url: https://revexa.io/en/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://revexa.io/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://revexa.io/en/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://revexa.io/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://revexa.io/en/terms
coverage:
  checked: '2026-11-23'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI/GraphQL/AsyncAPI spec was found.
  evidence:
  - status: 200
    url: https://revexa.io/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-23'
description: Revexa provides an AI-driven go‑to‑market (GTM) agent named Leo that automatically identifies buy‑ready B2B prospects and books meetings on behalf of its customers. The service monitors buying signals across the web, crafts personalized LinkedIn and email outreach, and handles follow‑up communication, all while complying with GDPR. Founded by Adam Axelsson in Sweden, Revexa offers a free tier with 25 leads and paid plans starting at €39 per month. The platform emphasizes privacy, data protection, and a no‑card, no‑lock‑in model for early adopters.
image: https://revexa.io/opengraph-image.png?opengraph-image.2_plqet385-ze.png
layout: provider
mcp_servers:
- description: Remote MCP server at revexa.io.
  name: Revexa MCP Server
  slug: revexa-io-mcp-yml
modified: '2026-11-23'
name: Revexa
nav: Providers
network: true
overview: 'Revexa is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI GTM and B2B Outreach.


  Revexa''s developer surface includes support, changelog, getting-started guide, documentation, API reference, pricing, engineering blog, and 10 more developer resources.'
plans:
- name: Revexa Plans Pricing
  plan_count: 13
  slug: revexa-io-plans-pricing
random_paper: 32
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 24.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.24
  coverage:
    artifact_dirs: 10
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 50.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Revexa Domain Security
  slug: revexa-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: revexa-io
tags:
- AI GTM
- B2B Outreach
website: https://revexa.io/
---
