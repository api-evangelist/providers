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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.toolio.com/security
- group: agent
  href: https://artifacts.apis.io/toolio/llms/toolio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/toolio-llms.txt
- group: auth
  href: https://artifacts.apis.io/toolio/well-known/toolio-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/toolio-help-security.txt
- group: agent
  href: https://artifacts.apis.io/toolio/well-known/toolio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/toolio-well-known.yml
- group: other
  href: https://artifacts.apis.io/toolio/hosts/toolio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/toolio-hosts.yml
- group: other
  href: https://artifacts.apis.io/toolio/vendors/toolio-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/toolio-vendors.yml
- group: build
  href: https://artifacts.apis.io/toolio/packages/toolio-packages.yml
  title: ''
  type: SDKs
  url: packages/toolio-packages.yml
- group: build
  href: https://artifacts.apis.io/toolio/packages/toolio-packages.yml
  title: ''
  type: Packages
  url: packages/toolio-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.toolio.com/security
- group: commercial
  title: ''
  type: Pricing
  url: https://www.toolio.com/plans-pricing
- group: start
  title: ''
  type: Login
  url: https://www.toolio.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://help.toolio.com/en/collections/3260535-getting-started-with-toolio
- group: docs
  title: ''
  type: Documentation
  url: https://help.toolio.com/
- group: auth
  href: https://artifacts.apis.io/toolio/security/toolio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/toolio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/toolio/security/toolio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/toolio-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/toolio/security/toolio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toolio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.toolio.com/
coverage:
  checked: '2026-12-25'
  detail: API documentation is publicly available but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 302
    url: https://api.toolio.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: Toolio provides an AI‑powered retail planning platform that helps mid‑market and enterprise retailers with merchandise planning, assortment optimization, allocation, and reporting. The solution combines data‑driven forecasting, intelligent allocation engines, and a suite of analytics tools to improve inventory management, boost sales, and reduce waste. Toolio’s platform is built for scalability and integrates with existing ERP and POS systems, offering a unified view of inventory, sales trends, and supply‑chain insights for better decision‑making across planning, merchandising, and finance teams.
image: https://cdn.prod.website-files.com/5d7ab80fa9740ce01c57ee9d/679106a2d76fc1c3fb443d11_toolio-open-graph.png
layout: provider
modified: '2026-12-25'
name: Toolio
nav: Providers
network: true
overview: 'Toolio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Retail, Artificial Intelligence, Planning, Merchandise, and Inventory.


  Toolio''s developer surface includes pricing, getting-started guide, documentation, and 14 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.56
      facet: regulatory
      mean: 15.1
      score: 18.8
      weight: 0.15
    base: 19.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.36
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 9.5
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
    score: 18.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Toolio Domain Security
  slug: toolio-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Toolio Vulnerability Disclosure
  slug: toolio-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Toolio Trust Center
  slug: toolio-trust-center
  summary_line: SOC 2
slug: toolio
tags:
- Retail
- Artificial Intelligence
- Planning
- Merchandise
- Inventory
- Analytics
website: https://www.toolio.com/
---
