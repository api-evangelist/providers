---
access_model:
  confidence: low
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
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
- description: MCP Server API allows AI agents to control Salesbot accounts for lead generation and campaign automation. Documentation at https://salesbot.cz/docs/mcp.
  name: Salesbot MCP Server API
  slug: salesbot-mcp-server-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/salesbot-cz/plans/salesbot-cz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/salesbot-cz-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/salesbot-cz/conformance/salesbot-cz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/salesbot-cz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/salesbot-cz/llms/salesbot-cz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/salesbot-cz-llms.txt
- group: agent
  href: https://artifacts.apis.io/salesbot-cz/well-known/salesbot-cz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/salesbot-cz-well-known.yml
- group: other
  href: https://artifacts.apis.io/salesbot-cz/hosts/salesbot-cz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/salesbot-cz-hosts.yml
- group: other
  href: https://artifacts.apis.io/salesbot-cz/vendors/salesbot-cz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/salesbot-cz-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://salesbot.cz/en/terms
- group: auth
  title: ''
  type: Security
  url: https://salesbot.cz/en/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://salesbot.cz/en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://salesbot.cz/en/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://salesbot.cz/docs/mcp
- group: company
  title: ''
  type: Blog
  url: https://salesbot.cz/blog
- group: auth
  href: https://artifacts.apis.io/salesbot-cz/security/salesbot-cz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salesbot-cz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://salesbot.cz/
coverage:
  checked: '2026-11-23'
  detail: Documentation page https://salesbot.cz/docs/mcp provides only HTML description and no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://salesbot.cz/docs/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Salesbot.cz is a Czech platform offering LinkedIn automation and AI-driven personalization for B2B sales. It provides tools for automated outreach, lead generation, and integrates with AI assistants like Claude and ChatGPT via its MCP server. The service includes free trials, tiered pricing, and features such as team leasing and advanced analytics, targeting sales teams, agencies, and freelancers.
image: https://salesbot.cz/og-image.jpg
layout: provider
modified: '2026-11-23'
name: Salesbot.cz
nav: Providers
network: true
overview: 'Salesbot.cz is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include B2B, Sales Automation, Artificial Intelligence, LinkedIn, and Czech Republic.


  Salesbot.cz''s developer surface includes pricing, documentation, engineering blog, and 11 more developer resources.'
plans:
- name: Salesbot.cz Plans Pricing
  plan_count: 2
  slug: salesbot-cz-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    base: 21.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.7
  coverage:
    artifact_dirs: 12
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - czech-republic
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.7
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Salesbot.cz Domain Security
  slug: salesbot-cz-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: salesbot-cz
tags:
- B2B
- Sales Automation
- Artificial Intelligence
- LinkedIn
- Czech Republic
- Platform
website: https://salesbot.cz/
---
