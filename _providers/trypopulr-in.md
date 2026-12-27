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
  band: agent-ready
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Populr platform, documented at the developer portal.
  name: Populr API
  slug: populr-api
- baseURL: https://www.trypopulr.in
  baseurl_source: declared
  description: Populr API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: Populr API
  slug: trypopulr-in-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/trypopulr-in/rules/trypopulr-in-rules.yml
  title: ''
  type: Spectral
  url: rules/trypopulr-in-rules.yml
- group: design
  href: https://artifacts.apis.io/trypopulr-in/json-ld/trypopulr-in-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trypopulr-in-context.jsonld
- group: design
  href: https://artifacts.apis.io/trypopulr-in/vocabulary/trypopulr-in-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trypopulr-in-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/trypopulr-in/data-model/trypopulr-in-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trypopulr-in-data-model.yml
- group: design
  href: https://artifacts.apis.io/trypopulr-in/conformance/trypopulr-in-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trypopulr-in-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trypopulr-in/llms/trypopulr-in-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trypopulr-in-llms.txt
- group: agent
  href: https://artifacts.apis.io/trypopulr-in/well-known/trypopulr-in-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trypopulr-in-well-known.yml
- group: other
  href: https://artifacts.apis.io/trypopulr-in/hosts/trypopulr-in-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trypopulr-in-hosts.yml
- group: other
  href: https://artifacts.apis.io/trypopulr-in/vendors/trypopulr-in-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trypopulr-in-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tryPopulr
- group: auth
  href: https://artifacts.apis.io/trypopulr-in/security/trypopulr-in-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trypopulr-in-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trypopulr.in/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.trypopulr.in/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.trypopulr.in/developers/docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trypopulr.in/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trypopulr.in/terms
coverage:
  detail: Developer portal pages are JavaScript‑rendered and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://www.trypopulr.in/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: Populr is an AI‑powered Chief Marketing Officer platform that helps businesses launch products, generate marketing content, and automate SEO fixes. Users can run free website analyses, receive AI‑generated drafts, and integrate the service with tools like VS Code, Claude, and Cursor. Populr offers a 14‑day free trial, then a paid plan at $15 / mo, providing up to 25 AI actions per month, automated SEO improvements, and content creation assistance. The platform emphasizes privacy, with a clear policy and terms of service, and provides developer documentation for API access and MCP integration.
image: https://www.trypopulr.in/opengraph-image?fbfd6dbed783554b
json_schemas:
- name: PostApiMcpRequest
  property_count: 3
  slug: trypopulr-in-post-api-mcp-request
jsonld:
- class_count: 1
  name: Trypopulr In Context
  property_count: 3
  slug: trypopulr-in-context
layout: provider
modified: '2026-11-27'
name: Populr
nav: Providers
network: true
overview: 'Populr is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketing, SEO, Content Generation, and Software-as-a-Service.


  The Populr catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Populr''s developer surface includes documentation and 15 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Populr API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: trypopulr-in-rules
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 22.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.77
  coverage:
    artifact_dirs: 17
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 22.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Populr Domain Security
  slug: trypopulr-in-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trypopulr-in
tags:
- Artificial Intelligence
- Marketing
- SEO
- Content Generation
- Software-as-a-Service
website: https://trypopulr.in/
---
