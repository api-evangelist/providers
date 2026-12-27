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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server for Instagram audience research, allowing OAuth connections to retrieve saved reports.
  name: Instaseer MCP
  slug: instaseer-mcp
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/instaseer-com/plans/instaseer-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/instaseer-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/instaseer-com/llms/instaseer-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/instaseer-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/instaseer-com/well-known/instaseer-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/instaseer-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/instaseer-com/hosts/instaseer-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/instaseer-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/instaseer-com/vendors/instaseer-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/instaseer-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.instaseer.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.instaseer.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.instaseer.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.instaseer.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.instaseer.com/ar/blog/agency-client-onboarding-social-media-audit
- group: auth
  href: https://artifacts.apis.io/instaseer-com/security/instaseer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/instaseer-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://instaseer.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.instaseer.com/mcp
coverage:
  checked: '2026-12-20'
  detail: Documentation exists at https://www.instaseer.com/mcp but provides no machine‑readable OpenAPI, GraphQL, AsyncAPI or other contract.
  evidence:
  - status: 200
    url: https://www.instaseer.com/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Instaseer provides a remote MCP server for Instagram audience research, allowing AI assistants to connect via OAuth and retrieve saved reports for free. Fresh research requires approval and credits. The platform offers tools for marketers to analyze public social posts, generate visual market research, and integrate insights into AI workflows.
image: https://www.instaseer.com/brand/og-default-1200x630-v2.png
layout: provider
modified: '2026-12-20'
name: Instaseer MCP
nav: Providers
network: true
overview: 'Instaseer MCP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Instagram, Market Research, AI Integration, and Data Analytics.


  Instaseer MCP''s developer surface includes pricing, engineering blog, getting-started guide, documentation, and 9 more developer resources.'
plans:
- name: Instaseer MCP Plans Pricing
  plan_count: 5
  slug: instaseer-com-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 21.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.49
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 0.0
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
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Instaseer MCP Domain Security
  slug: instaseer-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: instaseer-com
tags:
- Company
- Instagram
- Market Research
- AI Integration
- Data Analytics
website: https://instaseer.com/
---
