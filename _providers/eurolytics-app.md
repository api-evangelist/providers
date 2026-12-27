---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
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
  score: 23.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Eurolytics provides a REST API for analytics data. See the documentation for endpoints.
  name: Eurolytics API
  slug: eurolytics-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/eurolytics-app/authentication/eurolytics-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eurolytics-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/eurolytics-app/conformance/eurolytics-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eurolytics-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eurolytics-app/llms/eurolytics-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eurolytics-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/eurolytics-app/mcp/eurolytics-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/eurolytics-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/eurolytics-app/well-known/eurolytics-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eurolytics-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/eurolytics-app/hosts/eurolytics-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eurolytics-app-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://eurolytics.app/docs/install.md
- group: start
  title: ''
  type: GettingStarted
  url: https://eurolytics.app/features/getting-started
- group: auth
  href: https://artifacts.apis.io/eurolytics-app/security/eurolytics-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eurolytics-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eurolytics.app/
- group: commercial
  title: ''
  type: Pricing
  url: https://eurolytics.app/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eurolytics.app/privacy
- group: start
  title: ''
  type: SignUp
  url: https://eurolytics.app/signup
- group: start
  title: ''
  type: Login
  url: https://eurolytics.app/login
- group: other
  href: https://artifacts.apis.io/eurolytics-app/privacy/eurolytics-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eurolytics-app-privacy-policy.yml
coverage:
  checked: '2026-11-07'
  detail: Documentation is publicly available but no OpenAPI or other machine‑readable spec is published.
  evidence:
  - status: 404
    url: https://eurolytics.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: Eurolytics provides privacy‑first web analytics that is cookie‑free and GDPR‑compliant, offering heatmaps, goals, funnels, and real‑time dashboards. The service is free for up to 25 sites, hosted on Hetzner in Germany, ensuring all data stays within the European Union. It features a lightweight 1.2 KB tracking script, email reports, and a clean REST Stats API for developers. Eurolytics emphasizes no personal data storage, no consent banners, and strict EU‑hosted data residency.
image: https://eurolytics.app/_next/image?url=%2Fscreenshots%2Fheatmap-clickmap.webp&w=3840&q=75
layout: provider
mcp_servers:
- description: Remote MCP server at eurolytics.app.
  name: Eurolytics MCP Server
  slug: eurolytics-app-mcp-yml
modified: '2026-11-07'
name: Eurolytics
nav: Providers
network: true
overview: 'Eurolytics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Analytics, Privacy, GDPR, Web Analytics, and EU-hosted.


  Eurolytics'' developer surface includes authentication, documentation, getting-started guide, pricing, signup flow, and 10 more developer resources.'
plans:
- name: Eurolytics Plans Pricing
  plan_count: 0
  slug: eurolytics-app-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Eurolytics Rate Limits
  slug: eurolytics-app-rate-limits
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 22.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.57
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Eurolytics Authentication
  slug: eurolytics-app-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Eurolytics Domain Security
  slug: eurolytics-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: eurolytics-app
tags:
- Analytics
- Privacy
- GDPR
- Web Analytics
- EU-hosted
website: https://eurolytics.app/
---
