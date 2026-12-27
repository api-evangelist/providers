---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
    operation_distinctiveness: distinct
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: eesier provides an autonomous B2B sales agent platform
  name: eesier API
  slug: eesier-api
- baseURL: https://mcp.eesier.com
  baseurl_source: declared
  description: 'eesier API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-06); not the provider''s own document.'
  name: eesier API
  slug: eesier-com-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/eesier-com/capabilities/eesier-com-capability-edges.yml
  title: eesier Business Capability Map
  type: CapabilityMap
  url: capabilities/eesier-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/eesier-com/rules/eesier-com-rules.yml
  title: ''
  type: Spectral
  url: rules/eesier-com-rules.yml
- group: design
  href: https://artifacts.apis.io/eesier-com/json-ld/eesier-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/eesier-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/eesier-com/vocabulary/eesier-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eesier-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/eesier-com/data-model/eesier-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eesier-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/eesier-com/conformance/eesier-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eesier-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eesier-com/llms/eesier-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eesier-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/eesier-com/well-known/eesier-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eesier-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/eesier-com/hosts/eesier-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eesier-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/eesier-com/vendors/eesier-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eesier-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eesier.com/terms-and-conditions
- group: operate
  title: ''
  type: StatusPage
  url: https://eesier.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eesier.com/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://eesier.com/get-started
- group: company
  title: ''
  type: Blog
  url: https://eesier.com/blog
- group: auth
  href: https://artifacts.apis.io/eesier-com/security/eesier-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eesier-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eesier.com/
- group: docs
  title: ''
  type: Documentation
  url: https://eesier.com/documentation
- group: start
  title: ''
  type: DeveloperPortal
  url: https://eesier.com/rest
created: '2026-11-06'
description: eesier provides an autonomous B2B sales agent called the blue button that finds leads matching your ideal customer profile, reaches out across email, WhatsApp, and voice in a single AI-driven conversation, qualifies and nurtures each lead, and notifies you when someone wants a meeting — all without a sales team. The platform aims to simplify customer acquisition for businesses of any size, offering a seamless, automated outreach experience.
image: https://br-se1.magaluobjects.com/eesier-bucket-public-1/site/og/en/home.png
json_schemas:
- name: GetRestV1CallToolnameResponse
  property_count: 1
  slug: eesier-com-get-rest-v1-call-toolname-response
- name: GetRestV1ToolsResponse
  property_count: 3
  slug: eesier-com-get-rest-v1-tools-response
- name: GetRestV1ToolsToolnameResponse
  property_count: 1
  slug: eesier-com-get-rest-v1-tools-toolname-response
- name: PostRestV1ToolsToolnameRequest
  property_count: 1
  slug: eesier-com-post-rest-v1-tools-toolname-request
- name: PostRestV1ToolsToolnameResponse
  property_count: 1
  slug: eesier-com-post-rest-v1-tools-toolname-response
jsonld:
- class_count: 5
  name: Eesier Com Context
  property_count: 3
  slug: eesier-com-context
layout: provider
modified: '2026-11-06'
name: eesier
nav: Providers
network: true
overview: 'eesier is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include B2B, Sales Automation, Artificial Intelligence, Lead Generation, and Marketing.


  The eesier catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  eesier''s developer surface includes getting-started guide, engineering blog, documentation, and 16 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: eesier API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: eesier-com-rules
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 27.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.87
  coverage:
    artifact_dirs: 18
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 26.7
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: eesier Domain Security
  slug: eesier-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: eesier-com
tags:
- B2B
- Sales Automation
- Artificial Intelligence
- Lead Generation
- Marketing
website: https://eesier.com/
---
