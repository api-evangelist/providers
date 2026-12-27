---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/mailercloud-com/rate-limits/mailercloud-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mailercloud-com-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/mailercloud-com/llms/mailercloud-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mailercloud-com-llms.txt
- group: other
  href: https://artifacts.apis.io/mailercloud-com/a2a/mailercloud-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/mailercloud-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/mailercloud-com/mcp/mailercloud-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mailercloud-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mailercloud-com/well-known/mailercloud-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mailercloud-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mailercloud-com/hosts/mailercloud-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mailercloud-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mailercloud-com/vendors/mailercloud-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mailercloud-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.mailercloud.com/features/webhook
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mailercloud.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://help.mailercloud.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mailercloud.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.mailercloud.com/register
- group: operate
  title: ''
  type: Roadmap
  url: https://feedback.mailercloud.com/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mailercloud.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mailercloud.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.mailercloud.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://apidoc.mailercloud.com/guides/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://apidoc.mailercloud.com/
- group: docs
  title: ''
  type: APIReference
  url: https://apidoc.mailercloud.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/mailercloud-com/security/mailercloud-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mailercloud-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mailercloud.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://apidoc.mailercloud.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://apidoc.mailercloud.com/.well-known/skills/index.json
coverage:
  checked: '2026-11-17'
  detail: API documentation is served as a JavaScript‑rendered site with no machine‑readable OpenAPI spec.
  evidence:
  - status: 404
    url: https://apidoc.mailercloud.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-17'
description: Mailercloud provides an all‑in‑one email marketing platform with drag‑and‑drop design, automation, segmentation, custom domains, dedicated IPs, and real‑time inbox tracking. It serves over 37,000 businesses, delivering billions of emails monthly, and offers an API for sending, managing contacts, and tracking metrics.
image: https://www.mailercloud.com/img/brand/og-mailercloud.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.mailercloud.com.
  name: Mailercloud MCP Server
  slug: mailercloud-com-mcp-yml
modified: '2026-11-17'
name: Mailercloud
nav: Providers
network: true
overview: 'Mailercloud is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Email Marketing, Software-as-a-Service, Automation, and Marketing.


  Mailercloud''s developer surface includes support, signup flow, pricing, engineering blog, getting-started guide, documentation, API reference, and 16 more developer resources.'
random_paper: 13
rate_limits:
- limit_count: 1
  name: Mailercloud Rate Limits
  slug: mailercloud-com-rate-limits
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 26.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.54
  coverage:
    artifact_dirs: 13
    catalog_earned: 30.0
    catalog_earned_first_party: 8.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.2
    discoverability: 50.0
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.5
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
screenshot: https://apis.io/screenshots/mailercloud-com/mailercloud-com-2026-12-08T225758.png
security:
- kind: domain-security
  name: Mailercloud Domain Security
  slug: mailercloud-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: mailercloud-com
tags:
- Email Marketing
- Software-as-a-Service
- Automation
- Marketing
website: https://mailercloud.com/
---
