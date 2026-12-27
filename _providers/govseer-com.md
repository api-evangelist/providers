---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 1
  name: Govseer Agentic Access
  operation_count: 2
  slug: govseer-com-agentic-access
  summary_line: 2 operations · 2 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://govseer-api-823928849037.europe-west1.run.app
  baseurl_source: declared
  description: Read a safety data sheet and get the label in the shop's languages.
  name: Govseer Labels API
  slug: govseer-com-labels-api
- baseURL: https://govseer-api-823928849037.europe-west1.run.app
  baseurl_source: declared
  description: The hazard fields marketplaces ask sellers for.
  name: Govseer Marketplaces API
  slug: govseer-com-marketplaces-api
- baseURL: https://govseer-api-823928849037.europe-west1.run.app
  baseurl_source: declared
  description: 'Read a safety data sheet and return its transport fields: UN number, proper shipping name, hazard class and packing group, plus whether the US limited quantity exception applies.'
  name: Govseer Shipping API
  slug: govseer-com-shipping-api
- baseURL: https://govseer-api-823928849037.europe-west1.run.app
  baseurl_source: declared
  description: Check a safety data sheet, and optionally a container label, against OSHA Hazard Communication Standard 2024 and Canada WHMIS, with the rule behind each gap.
  name: Govseer Safety Data Sheets API
  slug: govseer-com-sds-api
- baseURL: https://govseer-api-823928849037.europe-west1.run.app
  baseurl_source: declared
  description: Draft CPSC eFiling certificates from a lab test report, review and edit them, export the CPSC upload file or file them into the importer Product Registry.
  name: Govseer CPSC Certificates API
  slug: govseer-com-cpsc-certificates-api
- baseURL: https://govseer-api-823928849037.europe-west1.run.app
  baseurl_source: declared
  description: Rule changes ahead for product and packaging compliance, with dates and official sources; needs no key.
  name: Govseer Upcoming Rules API
  slug: govseer-com-upcoming-rules-api
- description: Remote MCP server exposing Govseer compliance checks (CLP label check, official statement wording, green claims, Amazon listing claims, US limited quantity, CPSC lab and HTS lookups, upcoming rules) t
  name: Govseer MCP Server
  slug: govseer-com-mcp
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/govseer-com/capabilities/govseer-com-capability-edges.yml
  title: Govseer Business Capability Map
  type: CapabilityMap
  url: capabilities/govseer-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/govseer-com/json-ld/govseer-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/govseer-com-context.jsonld
- group: build
  href: https://artifacts.apis.io/govseer-com/integrations/govseer-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/govseer-com-integration-edges.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://govseer.com/docs/api-changelog
- group: auth
  href: https://artifacts.apis.io/govseer-com/authentication/govseer-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/govseer-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/govseer-com/data-model/govseer-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/govseer-com-data-model.yml
- group: agent
  href: https://artifacts.apis.io/govseer-com/agentic-access/govseer-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/govseer-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/govseer-com/plans/govseer-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/govseer-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/govseer-com/rules/govseer-com-rules.yml
  title: ''
  type: Spectral
  url: rules/govseer-com-rules.yml
- group: design
  href: https://artifacts.apis.io/govseer-com/vocabulary/govseer-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/govseer-com-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/govseer-com/changelog/govseer-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/govseer-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/govseer-com/errors/govseer-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/govseer-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/govseer-com/conformance/govseer-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/govseer-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/govseer-com/llms/govseer-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/govseer-com-llms.txt
- group: other
  href: https://artifacts.apis.io/govseer-com/hosts/govseer-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/govseer-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/govseer-com/vendors/govseer-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/govseer-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/govseer-com/security/govseer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/govseer-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://govseer.com
- group: docs
  title: ''
  type: Documentation
  url: https://govseer.com/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://govseer.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://govseer.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://govseer.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://govseer.com/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/govseer
- group: build
  title: ''
  type: Postman
  url: https://god.gw.postman.com/run-collection/60384557-d9810df3-d115-4403-bb9b-fcbe9b810eec?action=collection%2Ffork&source=rip_html
created: '2026-11-24'
description: Govseer provides a SaaS platform for product and packaging compliance that works from the documents a business already has. Its API reads a safety data sheet and returns EU CLP hazard label elements in any of the 24 EU languages, the hazard fields bol.com, eBay and Amazon EU ask sellers for, and shipping fields (UN number, proper shipping name, class, packing group and the US limited quantity rule); checks a sheet against OSHA HCS 2024 and Canada WHMIS; and drafts CPSC eFiling certificates from a lab test report and files them into the importer Product Registry. A free remote MCP server exposes its checks to AI assistants.
json_schemas:
- name: Certificate
  property_count: 13
  slug: govseer-com-certificate
- name: CheckResult
  property_count: 0
  slug: govseer-com-check-result
- name: ConfirmedLabel
  property_count: 7
  slug: govseer-com-confirmed-label
- name: Market
  property_count: 0
  slug: govseer-com-market
- name: MultiLabel
  property_count: 0
  slug: govseer-com-multi-label
- name: Products
  property_count: 2
  slug: govseer-com-products
- name: SdsCheckResult
  property_count: 3
  slug: govseer-com-sds-check-result
- name: ShippingFields
  property_count: 11
  slug: govseer-com-shipping-fields
- name: Usage
  property_count: 6
  slug: govseer-com-usage
jsonld:
- class_count: 11
  name: Govseer Com Context
  property_count: 58
  slug: govseer-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at govseer-api-823928849037.europe-west1.run.app over streamable HTTP; 8 tools listed.
  name: Govseer MCP server
  slug: govseer-mcp-server
modified: '2026-12-03'
name: Govseer
nav: Providers
network: true
overview: 'Govseer publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Labels API, Marketplaces API, Shipping API, and 4 more. Tagged areas include Company, Compliance, Packaging, Hazard Labels, and Safety Data Sheets.


  The Govseer catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Govseer''s developer surface includes changelog, authentication, documentation, pricing, support, and 20 more developer resources.'
plans:
- name: Govseer Plans Pricing
  plan_count: 15
  slug: govseer-com-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Govseer API Rules
  rule_count: 67
  severity_counts:
    error: 61
    hint: 0
    info: 2
    warn: 4
  slug: govseer-com-rules
score:
  band: developing
  composite: 49.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.31
  coverage:
    artifact_dirs: 24
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 81.1
    developer_ergonomics: 30.2
    discoverability: 78.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/govseer-com/govseer-com-2026-12-08T213013.png
security:
- kind: authentication
  name: Govseer Authentication
  slug: govseer-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Govseer Domain Security
  slug: govseer-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: govseer-com
tags:
- Company
- Compliance
- Packaging
- Hazard Labels
- Safety Data Sheets
- Shipping
- Product Safety
website: https://govseer.com
---
