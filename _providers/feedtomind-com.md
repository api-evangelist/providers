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
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for accessing FeedToMind video library and content generation features.
  name: FeedToMind API
  slug: feedtomind-api
- baseURL: https://app.feedtomind.com
  baseurl_source: declared
  description: 'FeedToMind API as documented publicly: 84 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: FeedToMind API
  slug: feedtomind-com-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/feedtomind-com/rules/feedtomind-com-rules.yml
  title: ''
  type: Spectral
  url: rules/feedtomind-com-rules.yml
- group: design
  href: https://artifacts.apis.io/feedtomind-com/json-ld/feedtomind-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/feedtomind-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/feedtomind-com/vocabulary/feedtomind-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/feedtomind-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/feedtomind-com/data-model/feedtomind-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/feedtomind-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/feedtomind-com/conformance/feedtomind-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/feedtomind-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/feedtomind-com/well-known/feedtomind-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/feedtomind-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/feedtomind-com/hosts/feedtomind-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/feedtomind-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/feedtomind-com/vendors/feedtomind-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/feedtomind-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://feedtomind.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://feedtomind.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://feedtomind.com/blog
- group: auth
  href: https://artifacts.apis.io/feedtomind-com/security/feedtomind-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/feedtomind-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://feedtomind.com/
- group: docs
  title: ''
  type: Documentation
  url: https://feedtomind.com/docs
coverage:
  checked: '2026-11-07'
  detail: Documentation is public HTML but provides no machine‑readable OpenAPI, GraphQL or AsyncAPI spec.
  evidence:
  - status: 200
    url: https://feedtomind.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: FeedToMind is a platform that transforms video content into searchable, transcribed, and summarized posts for social media. Users can follow channels, get every video transcribed and broken down, and turn the best ideas into posts for X and LinkedIn in their own voice. The service offers a 7‑day free trial and includes features like timestamps, action plans, and AI‑assisted content generation, aiming to help creators and professionals repurpose video insights efficiently.
image: https://feedtomind.com/images/og-feedtomind.png
json_schemas:
- name: GetApiBooksResponse
  property_count: 5
  slug: feedtomind-com-get-api-books-response
- name: GetApiPipelineRunsResponse
  property_count: 6
  slug: feedtomind-com-get-api-pipeline-runs-response
- name: GetApiSkillsResponse
  property_count: 11
  slug: feedtomind-com-get-api-skills-response
- name: GetApiXTemplatesResponse
  property_count: 11
  slug: feedtomind-com-get-api-xtemplates-response
- name: PostApiBooksIdKdpRequest
  property_count: 7
  slug: feedtomind-com-post-api-books-id-kdp-request
- name: PutApiXProfileRequest
  property_count: 12
  slug: feedtomind-com-put-api-xprofile-request
jsonld:
- class_count: 65
  name: Feedtomind Com Context
  property_count: 112
  slug: feedtomind-com-context
layout: provider
modified: '2026-11-07'
name: FeedToMind
nav: Providers
network: true
overview: 'FeedToMind is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Content, Video, Social Media, and Automation.


  The FeedToMind catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FeedToMind''s developer surface includes engineering blog, documentation, and 12 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: FeedToMind API Rules
  rule_count: 48
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 2
  slug: feedtomind-com-rules
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 22.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.84
  coverage:
    artifact_dirs: 17
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.8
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
  name: FeedToMind Domain Security
  slug: feedtomind-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: feedtomind-com
tags:
- Artificial Intelligence
- Content
- Video
- Social Media
- Automation
website: https://feedtomind.com/
---
