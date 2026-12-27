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
  band: agent-aware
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
  score: 14.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Machine-readable API exposing tools for searching founders, listing cities, retrieving founder details, and submitting listings.
  name: Founderhood MCP
  slug: founderhood-mcp
- description: 'Founderhood API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: Founderhood API
  slug: founderhood-app-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/founderhood-app/rules/founderhood-app-rules.yml
  title: ''
  type: Spectral
  url: rules/founderhood-app-rules.yml
- group: design
  href: https://artifacts.apis.io/founderhood-app/json-ld/founderhood-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/founderhood-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/founderhood-app/vocabulary/founderhood-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/founderhood-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/founderhood-app/data-model/founderhood-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/founderhood-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/founderhood-app/conformance/founderhood-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/founderhood-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/founderhood-app/llms/founderhood-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/founderhood-app-llms.txt
- group: other
  href: https://artifacts.apis.io/founderhood-app/hosts/founderhood-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/founderhood-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/founderhood-app/vendors/founderhood-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/founderhood-app-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://founderhood.app/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://founderhood.app/developers
- group: auth
  href: https://artifacts.apis.io/founderhood-app/security/founderhood-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/founderhood-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://founderhood.app/
- group: company
  title: ''
  type: Blog
  url: https://founderhood.app/blog
created: '2026-11-08'
description: Founderhood is a community directory that helps discover online businesses and founders by location. It connects indie makers, entrepreneurs, and startups worldwide, offering searchable listings, maps, cofounder matching, and a founders club. Users can browse directories, explore maps, find cofounders, and read the blog for insights into the startup ecosystem.
image: https://founderhood.app/opengraph-image
json_schemas:
- name: GetApiBusinessesResponse
  property_count: 2
  slug: founderhood-app-get-api-businesses-response
- name: PostApiSubmitRequest
  property_count: 2
  slug: founderhood-app-post-api-submit-request
jsonld:
- class_count: 2
  name: Founderhood App Context
  property_count: 2
  slug: founderhood-app-context
layout: provider
modified: '2026-11-08'
name: Founderhood
nav: Providers
network: true
overview: 'Founderhood is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Community, Directory, Startups, Entrepreneurs, and Indie Makers.


  The Founderhood catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Founderhood''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Founderhood API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: founderhood-app-rules
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 15.1
      score: 9.4
      weight: 0.15
    base: 18.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.79
  coverage:
    artifact_dirs: 18
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 22.2
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/founderhood-app/founderhood-app-2026-12-08T210608.png
security:
- kind: domain-security
  name: Founderhood Domain Security
  slug: founderhood-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: founderhood-app
tags:
- Community
- Directory
- Startups
- Entrepreneurs
- Indie Makers
website: https://founderhood.app/
---
