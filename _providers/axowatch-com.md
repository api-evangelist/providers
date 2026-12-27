---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
  score: 26.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AxoWatch provides monitoring capabilities but no public machine‑readable API contract was found.
  name: AxoWatch API
  slug: axowatch-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/axowatch-com/plans/axowatch-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/axowatch-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/axowatch-com/changelog/axowatch-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/axowatch-com-changelog.yml
- group: agent
  href: https://artifacts.apis.io/axowatch-com/llms/axowatch-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/axowatch-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/axowatch-com/mcp/axowatch-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/axowatch-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/axowatch-com/well-known/axowatch-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/axowatch-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/axowatch-com/hosts/axowatch-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/axowatch-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/axowatch-com/vendors/axowatch-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/axowatch-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://axowatch.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://axowatch.com/changelog
- group: auth
  href: https://artifacts.apis.io/axowatch-com/security/axowatch-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/axowatch-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://axowatch.com/
- group: company
  title: ''
  type: Blog
  url: https://axowatch.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://axowatch.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://axowatch.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://axowatch.com/privacy
- group: commercial
  href: https://artifacts.apis.io/axowatch-com/terms/axowatch-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/axowatch-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/axowatch-com/privacy/axowatch-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/axowatch-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/axowatch-com/eligibility/axowatch-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/axowatch-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/axowatch-com/ai-preferences/axowatch-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/axowatch-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/axowatch-com/data-license/axowatch-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/axowatch-com-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: Public website and marketing pages exist but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable spec is published.
  evidence:
  - status: 200
    url: https://axowatch.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-02'
description: AxoWatch provides AI‑driven website monitoring that continuously watches your site’s user flows, uptime, page speed, and error events. It detects issues such as broken checkout steps, SSL certificate expiry, and performance slowdowns, then generates automated fix suggestions that can be reviewed and applied. The platform offers real‑time alerts, a guard that simulates real visitors, and integrates with tools like Sentry to streamline remediation for site owners and developers.
image: https://axowatch.com/media/63b6463a-d2ce-42a8-b2f1-007ac4914e81.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at axowatch.com.
  name: AxoWatch MCP Server
  slug: axowatch-com-mcp-yml
modified: '2026-11-02'
name: AxoWatch
nav: Providers
network: true
overview: 'AxoWatch is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Monitoring, Uptime, Performance, Error Tracking, and Artificial Intelligence.


  AxoWatch''s developer surface includes changelog, engineering blog, pricing, and 17 more developer resources.'
plans:
- name: AxoWatch Plans Pricing
  plan_count: 4
  slug: axowatch-com-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: AxoWatch Rate Limits
  slug: axowatch-com-rate-limits
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 24.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.01
  coverage:
    artifact_dirs: 27
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.0
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/axowatch-com/axowatch-com-2026-12-08T193603.png
security:
- kind: authentication
  name: AxoWatch Authentication
  slug: axowatch-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: AxoWatch Domain Security
  slug: axowatch-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: axowatch-com
tags:
- Monitoring
- Uptime
- Performance
- Error Tracking
- Artificial Intelligence
- Software-as-a-Service
website: https://axowatch.com/
---
