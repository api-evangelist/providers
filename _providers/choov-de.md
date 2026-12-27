---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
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
    auth_clarity: open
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
    openapi_examples: documented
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
  score: 15.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (streamable HTTP, JSON-RPC, serverInfo mcp-adserver 0.2.0) advertised on the choov.de homepage for connecting AI assistants such as Claude, Cursor and GitHub Copil
  name: Choov MCP Server
  slug: choov-mcp-server
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/choov-de/plans/choov-de-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/choov-de-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/choov-de/conventions/choov-de-conventions.yml
  title: ''
  type: Conventions
  url: conventions/choov-de-conventions.yml
- group: auth
  href: https://artifacts.apis.io/choov-de/authentication/choov-de-authentication.yml
  title: ''
  type: Authentication
  url: authentication/choov-de-authentication.yml
- group: agent
  href: https://artifacts.apis.io/choov-de/llms/choov-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/choov-de-llms.txt
- group: agent
  href: https://artifacts.apis.io/choov-de/mcp/choov-de-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/choov-de-mcp.yml
- group: other
  href: https://artifacts.apis.io/choov-de/hosts/choov-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/choov-de-hosts.yml
- group: build
  href: https://artifacts.apis.io/choov-de/integrations/choov-de-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/choov-de-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/choov-de/security/choov-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/choov-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://choov.de/
- group: operate
  title: ''
  type: Support
  url: https://choov.de/faq.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://choov.de/agb.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://choov.de/datenschutz.html
- group: company
  title: ''
  type: Impressum
  url: https://choov.de/impressum.html
- group: company
  title: ''
  type: Partners
  url: https://choov.de/fuer-anbieter.html
- group: commercial
  href: https://artifacts.apis.io/choov-de/terms/choov-de-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/choov-de-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/choov-de/privacy/choov-de-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/choov-de-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/choov-de/eligibility/choov-de-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/choov-de-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/choov-de/ai-preferences/choov-de-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/choov-de-ai-preferences.yml
created: '2026-11-03'
description: Choov (choov.de) is a German AI marketplace that provides a free electricity tariff comparison (Tarifvergleich Strom) directly inside AI assistants such as ChatGPT, Claude and Cursor. Users connect their assistant once to Choov's MCP server (advertised at https://www.choov.de/mcp.php) and then ask questions like which electricity provider fits a postcode and annual consumption, receiving current tariffs from certified partner feeds; sponsored results are labelled [Anzeige]. It is free for users, requires no registration, and providers pay a commission only on concluded contracts. Gas, insurance, credit cards and internet are announced as upcoming categories. Choov is a project of Agundur.de, operated by Alexander Scholz, Mannheim, Germany (per its Impressum).
examples:
- key_count: 3
  name: Choov Mcp Initialize
  slug: choov-de-mcp-initialize
- key_count: 3
  name: Choov Mcp Tools List
  slug: choov-de-mcp-tools-list
image: https://choov.de/social-preview.jpg
json_schemas:
- name: find_products input
  property_count: 2
  slug: choov-de-find-products-input
- name: get_product_docs input
  property_count: 1
  slug: choov-de-get-product-docs-input
- name: get_tariffs input
  property_count: 4
  slug: choov-de-get-tariffs-input
layout: provider
mcp_servers:
- description: Remote MCP server at www.choov.de; 3 tools listed.
  name: Choov MCP Server
  slug: mcp-adserver
modified: '2026-11-03'
name: Choov
nav: Providers
network: true
overview: 'Choov is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Electricity, Tariff Comparison, and MCP.


  Choov''s developer surface includes authentication, support, and 16 more developer resources.'
plans:
- name: Choov Plans Pricing
  plan_count: 2
  slug: choov-de-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Choov Rate Limits
  slug: choov-de-rate-limits
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 13.2
      score: 12.8
      weight: 0.15
    base: 25.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.59
  coverage:
    artifact_dirs: 20
    catalog_earned: 54.0
    catalog_earned_first_party: 8.0
    catalog_gap: 61.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 22.1
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/choov-de/choov-de-2026-12-08T200003.png
security:
- kind: authentication
  name: Choov Authentication
  slug: choov-de-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Choov Domain Security
  slug: choov-de-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: choov-de
tags:
- Company
- Energy
- Electricity
- Tariff Comparison
- MCP
- AI Agents
- Marketplace
- Germany
website: https://choov.de/
---
