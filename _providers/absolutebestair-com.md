---
access_model:
  confidence: low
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
    auth_clarity: false
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/absolutebestair-com/llms/absolutebestair-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/absolutebestair-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/absolutebestair-com/mcp/absolutebestair-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/absolutebestair-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/absolutebestair-com/hosts/absolutebestair-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/absolutebestair-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.absolutebestair.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.absolutebestair.com/privacy
- group: other
  title: ''
  type: Leadership
  url: https://www.absolutebestair.com/about/team
- group: company
  title: ''
  type: Blog
  url: https://www.absolutebestair.com/blog
- group: auth
  href: https://artifacts.apis.io/absolutebestair-com/security/absolutebestair-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/absolutebestair-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://absolutebestair.com/
- group: commercial
  href: https://artifacts.apis.io/absolutebestair-com/terms/absolutebestair-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/absolutebestair-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/absolutebestair-com/privacy/absolutebestair-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/absolutebestair-com-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/absolutebestair-com/ai-preferences/absolutebestair-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/absolutebestair-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/absolutebestair-com/data-license/absolutebestair-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/absolutebestair-com-data-license.yml
coverage:
  checked: '2026-10-31'
  detail: All attempted OpenAPI spec URLs returned redirects to 404 and the MCP endpoint was rate‑limited, providing no machine‑readable contract.
  evidence:
  - status: 301
    url: https://absolutebestair.com/openapi.json
  - status: 404
    url: https://www.absolutebestair.com/openapi.json
  - status: 429
    url: https://absolutebestair.com/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: Absolute Best Air Inc. is a family‑owned HVAC repair, installation and maintenance company serving Henry County and South Metro Atlanta. Founded in 2009 by third‑generation HVAC professional David Longino, the business offers heating, cooling, indoor air quality, and light commercial services. They provide 24/7 emergency service, AI‑assisted diagnostics, and serve residential and light‑commercial customers across McDonough, Stockbridge, and surrounding cities. Their mission is to deliver reliable climate‑control solutions with a focus on customer service and advanced technology.
image: https://www.absolutebestair.com/aba-official-share-logo.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at absolutebestair.com.
  name: Absolute Best Air MCP Server
  slug: absolutebestair-com-mcp-yml
modified: '2026-10-31'
name: Absolute Best Air
nav: Providers
network: true
overview: 'Absolute Best Air is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include HVAC, Heating, Cooling, Air Quality, and Georgia.


  Absolute Best Air''s developer surface includes engineering blog and 12 more developer resources.'
plans:
- name: Absolute Best Air Plans Pricing
  plan_count: 0
  slug: absolutebestair-com-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Absolute Best Air Rate Limits
  slug: absolutebestair-com-rate-limits
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.76
  coverage:
    artifact_dirs: 29
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 60.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.8
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/absolutebestair-com/absolutebestair-com-2026-12-08T090829.png
security:
- kind: authentication
  name: Absolute Best Air Authentication
  slug: absolutebestair-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Absolute Best Air Domain Security
  slug: absolutebestair-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: absolutebestair-com
tags:
- HVAC
- Heating
- Cooling
- Air Quality
- Georgia
- Family Owned
website: https://absolutebestair.com/
---
