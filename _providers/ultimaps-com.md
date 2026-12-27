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
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Ultimaps Agentic Access
  operation_count: 10
  slug: ultimaps-com-agentic-access
  summary_line: 10 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.ultimaps.com
  baseurl_source: declared
  description: Usage and service state.
  name: Ultimaps Account API
  slug: ultimaps-com-account-api
- baseURL: https://api.ultimaps.com
  baseurl_source: declared
  description: Discover maps and their regions. Keyless, cached.
  name: Ultimaps Catalog API
  slug: ultimaps-com-catalog-api
- baseURL: https://api.ultimaps.com
  baseurl_source: declared
  description: Create map images (and dry-run them).
  name: Ultimaps Renders API
  slug: ultimaps-com-renders-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/ultimaps-com/capabilities/ultimaps-com-capability-edges.yml
  title: Ultimaps Business Capability Map
  type: CapabilityMap
  url: capabilities/ultimaps-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ultimaps-com/agentic-access/ultimaps-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ultimaps-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ultimaps-com/rules/ultimaps-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ultimaps-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ultimaps-com/json-ld/ultimaps-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ultimaps-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/ultimaps-com/vocabulary/ultimaps-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ultimaps-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ultimaps-com/data-model/ultimaps-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ultimaps-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/ultimaps-com/errors/ultimaps-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ultimaps-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ultimaps-com/conformance/ultimaps-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ultimaps-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ultimaps-com/llms/ultimaps-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ultimaps-com-llms.txt
- group: other
  href: https://artifacts.apis.io/ultimaps-com/hosts/ultimaps-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ultimaps-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ultimaps-com/vendors/ultimaps-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ultimaps-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ultimaps.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ultimaps.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://ultimaps.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://ultimaps.com/docs/getting-started/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ultimaps
- group: auth
  href: https://artifacts.apis.io/ultimaps-com/authentication/ultimaps-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ultimaps-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ultimaps-com/security/ultimaps-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ultimaps-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ultimaps.com/
- group: docs
  title: ''
  type: Documentation
  url: https://ultimaps.com/docs/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ultimaps.com/developers/
- group: commercial
  href: https://studio.ultimaps.com
  title: ''
  type: Pricing
  url: https://studio.ultimaps.com?utm_source=landing&utm_content=pricing
created: '2026-11-27'
description: Ultimaps provides a custom map maker and data visualization tool that lets users create, edit, and share interactive maps directly in the browser. Users can import data from Excel, CSV, Google Sheets, or Notion, and the platform automatically matches data to geographic regions. The service offers free maps with a credit, paid high‑resolution exports, and a Pro plan that removes branding. It also supports custom map creation for specific regions, commercial use, and discounts for non‑profits. Ultimaps integrates with popular website builders and offers embed codes for easy publishing.
image: https://ultimaps.com/og/home.png
json_schemas:
- name: CatalogMap
  property_count: 6
  slug: ultimaps-com-catalog-map
- name: DryRunResponse
  property_count: 6
  slug: ultimaps-com-dry-run-response
- name: MapDetail
  property_count: 9
  slug: ultimaps-com-map-detail
- name: RenderRequest
  property_count: 12
  slug: ultimaps-com-render-request
jsonld:
- class_count: 9
  name: Ultimaps Com Context
  property_count: 44
  slug: ultimaps-com-context
layout: provider
modified: '2026-11-27'
name: Ultimaps
nav: Providers
network: true
overview: 'Ultimaps publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Account API, Catalog API, and Renders API. Tagged areas include Mapping, Data Visualization, GIS, Software-as-a-Service, and Free.


  The Ultimaps catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ultimaps'' developer surface includes engineering blog, getting-started guide, authentication, documentation, pricing, and 17 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Ultimaps API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: ultimaps-com-rules
score:
  band: developing
  composite: 41.5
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
    base: 41.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.46
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 75.2
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: unknown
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
security:
- kind: authentication
  name: Ultimaps Authentication
  slug: ultimaps-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Ultimaps Domain Security
  slug: ultimaps-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ultimaps-com
tags:
- Mapping
- Data Visualization
- GIS
- Software-as-a-Service
- Free
website: https://ultimaps.com/
---
