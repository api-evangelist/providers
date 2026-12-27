---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for FlowPath CMMS platform
  name: FlowPath API
  slug: flowpath-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/flowpath/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/flowpath/plans/flowpath-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flowpath-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/flowpath/llms/flowpath-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flowpath-llms.txt
- group: auth
  href: https://artifacts.apis.io/flowpath/well-known/flowpath-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/flowpath-api-security.txt
- group: agent
  href: https://artifacts.apis.io/flowpath/well-known/flowpath-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flowpath-well-known.yml
- group: other
  href: https://artifacts.apis.io/flowpath/hosts/flowpath-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flowpath-hosts.yml
- group: other
  href: https://artifacts.apis.io/flowpath/vendors/flowpath-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flowpath-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://helpcenter.getflowpath.com/onboarding?hsLang=en-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GetFlowPath
- group: auth
  href: https://artifacts.apis.io/flowpath/security/flowpath-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flowpath-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getflowpath.com/
- group: docs
  title: ''
  type: Documentation
  url: https://helpcenter.getflowpath.com/
- group: company
  title: ''
  type: Blog
  url: https://www.getflowpath.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getflowpath.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getflowpath.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getflowpath.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://helpcenter.getflowpath.com/
coverage:
  checked: '2026-12-02'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the API or docs hosts.
  evidence:
  - status: 404
    url: https://api.getflowpath.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: FlowPath provides a cloud‑based Computerized Maintenance Management System (CMMS) that helps facilities, municipalities, schools, and enterprises automate work orders, preventive maintenance, and asset tracking. Founded by Alex Cummings, Griffin Hamilton, and Brandon Cummings, the platform combines AI assistance with robust reporting to improve uptime and reduce operational costs. Backed by venture capital, FlowPath serves public‑sector and commercial customers across the United States, offering modules for work order management, condition assessment, and integration with enterprise asset management tools.
image: https://cdn.prod.website-files.com/650a53a68d1b9d93e5e4bbfd/65438a4146c8fbf84a8bcc79_OG.png
layout: provider
modified: '2026-12-01'
name: FlowPath
nav: Providers
network: true
overview: 'FlowPath is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Facilities, CMMS, Asset Management, and Artificial Intelligence.


  FlowPath''s developer surface includes getting-started guide, documentation, engineering blog, pricing, support, and 12 more developer resources.'
plans:
- name: FlowPath Plans Pricing
  plan_count: 3
  slug: flowpath-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 26.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.27
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.2
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.3
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flowpath/flowpath-2026-12-08T210057.png
security:
- kind: domain-security
  name: FlowPath Domain Security
  slug: flowpath-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flowpath
tags:
- Company
- Facilities
- CMMS
- Asset Management
- Artificial Intelligence
website: https://www.getflowpath.com/
---
