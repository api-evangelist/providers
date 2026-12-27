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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The provider does not publish a machine‑readable API specification; only a consumer‑facing web site and a private MCP endpoint are available.
  name: Ménage Parfait API
  slug: m-nage-parfait
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/menageparfait-fr/llms/menageparfait-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/menageparfait-fr-llms.txt
- group: agent
  href: https://artifacts.apis.io/menageparfait-fr/mcp/menageparfait-fr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/menageparfait-fr-mcp.yml
- group: other
  href: https://artifacts.apis.io/menageparfait-fr/hosts/menageparfait-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/menageparfait-fr-hosts.yml
- group: other
  href: https://artifacts.apis.io/menageparfait-fr/vendors/menageparfait-fr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/menageparfait-fr-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://menageparfait.fr/privacyPolicy
- group: start
  title: ''
  type: Login
  url: https://menageparfait.fr/login
- group: auth
  href: https://artifacts.apis.io/menageparfait-fr/security/menageparfait-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/menageparfait-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://menageparfait.fr/
- group: docs
  title: ''
  type: Documentation
  url: https://menageparfait.fr/services
- group: commercial
  title: ''
  type: Pricing
  url: https://menageparfait.fr/tarif-nettoyage-bureaux
- group: company
  title: ''
  type: About
  url: https://menageparfait.fr/about_us
coverage:
  checked: '2026-11-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract is published; only a consumer website is available.
  evidence:
  - status: 200
    url: https://menageparfait.fr/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: Ménage Parfait provides professional home and office cleaning services across Paris and surrounding areas. Their offerings include regular house cleaning, deep cleaning, office cleaning, specialized services for seniors, event cleaning, and customized cleaning plans. Customers can obtain instant quotes online, schedule services via their app, and benefit from experienced staff ensuring high standards of hygiene and customer satisfaction.
image: https://i.ibb.co/ccjzX7rk/femme-menage-nettoyage-maison-bureau-saintmerriparis-menageparfait.webp
layout: provider
mcp_servers:
- description: Remote MCP server at menageparfait.fr.
  name: Ménage Parfait MCP Server
  slug: menageparfait-fr-mcp-yml
modified: '2026-11-18'
name: Ménage Parfait
nav: Providers
network: true
overview: 'Ménage Parfait is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cleaning, Home Services, Office Services, and Paris.


  Ménage Parfait''s developer surface includes documentation, pricing, and 9 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 14.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.86
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/menageparfait-fr/menageparfait-fr-2026-12-08T230733.png
security:
- kind: domain-security
  name: Ménage Parfait Domain Security
  slug: menageparfait-fr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: menageparfait-fr
tags:
- Company
- Cleaning
- Home Services
- Office Services
- Paris
website: https://menageparfait.fr/
---
