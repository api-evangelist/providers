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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Scanning and Removing Personal Info From Data Broker Sites
  name: Optery API
  slug: optery-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/optery/plans/optery-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/optery-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/optery/mcp/optery-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/optery-mcp.yml
- group: other
  href: https://artifacts.apis.io/optery/hosts/optery-hosts.yml
  title: ''
  type: Hosts
  url: hosts/optery-hosts.yml
- group: other
  href: https://artifacts.apis.io/optery/vendors/optery-vendors.yml
  title: ''
  type: Vendors
  url: vendors/optery-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.optery.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.optery.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.optery.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/optery/security/optery-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/optery-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.optery.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.optery.com/getting-started/
- group: docs
  title: ''
  type: APIReference
  url: https://www.optery.com/business/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.optery.com/getting-started/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.optery.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.optery.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://help.optery.com/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.optery.com/en/
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://help.optery.com/mcp
  - status: 200
    url: https://www.optery.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Optery helps consumers remove their personal information from data brokers and people‑search sites. Their mission is to put individuals in control of their data by offering a platform that identifies, requests removal, and automates takedown of personal profiles across hundreds of online sources. Optery provides free tools for basic opt‑outs and paid plans for automated, ongoing removal, serving both personal and business users.
image: https://www.optery.com/wp-content/uploads/2026/12/Optery-Home-Page-Thumbnail.png
layout: provider
mcp_servers:
- description: Remote MCP server at help.optery.com.
  name: Optery MCP Server
  slug: optery-mcp-yml
modified: '2026-12-17'
name: Optery
nav: Providers
network: true
overview: 'Optery is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Privacy, Consumer Protection, Personal Data Removal, and Software-as-a-Service.


  Optery''s developer surface includes documentation, API reference, getting-started guide, pricing, engineering blog, support, and 10 more developer resources.'
plans:
- name: Optery Plans Pricing
  plan_count: 4
  slug: optery-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 25.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.86
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 51.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Optery Domain Security
  slug: optery-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: optery
tags:
- Privacy
- Consumer Protection
- Personal Data Removal
- Software-as-a-Service
website: https://www.optery.com/
---
