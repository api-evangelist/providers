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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    operation_distinctiveness: false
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://pim-api.3dcloud.io
  baseurl_source: declared
  description: Marxentlabs API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-15); not the provider's own document.
  name: Marxentlabs API
  slug: marxentlabs-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/marxentlabs/rules/marxentlabs-rules.yml
  title: ''
  type: Spectral
  url: rules/marxentlabs-rules.yml
- group: design
  href: https://artifacts.apis.io/marxentlabs/json-ld/marxentlabs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/marxentlabs-context.jsonld
- group: design
  href: https://artifacts.apis.io/marxentlabs/vocabulary/marxentlabs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/marxentlabs-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/marxentlabs/data-model/marxentlabs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/marxentlabs-data-model.yml
- group: auth
  href: https://artifacts.apis.io/marxentlabs/authentication/marxentlabs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/marxentlabs-authentication.yml
- group: design
  href: https://artifacts.apis.io/marxentlabs/conformance/marxentlabs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/marxentlabs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/marxentlabs/llms/marxentlabs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/marxentlabs-llms.txt
- group: other
  href: https://artifacts.apis.io/marxentlabs/hosts/marxentlabs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/marxentlabs-hosts.yml
- group: other
  href: https://artifacts.apis.io/marxentlabs/vendors/marxentlabs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/marxentlabs-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://3dcloud.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://3dcloud.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://3dcloud.com/news/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.3dcloud.com/3d-cloud-ams/docs/getting-started-guides-1
- group: docs
  title: ''
  type: Documentation
  url: https://developers.3dcloud.com/
- group: auth
  href: https://artifacts.apis.io/marxentlabs/security/marxentlabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marxentlabs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://3dcloud.com
coverage:
  checked: '2026-12-15'
  detail: Documentation pages are served as markdown via a developer portal but no machine‑readable OpenAPI/AsyncAPI spec is published.
  evidence:
  - status: 200
    url: https://developers.3dcloud.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-15'
description: Marxentlabs, now operating under the brand 3D Cloud, delivers advanced 3D product visualization, augmented reality, and virtual reality solutions for furniture, interior design, and retail industries. Their platform enables manufacturers and retailers to create interactive 3D models, configure products in real time, and integrate immersive experiences into e‑commerce sites. Services include a 3D cloud platform, digital asset management, visual CPQ, AI‑driven chat configuration, and WebAR applications, helping businesses enhance customer engagement and streamline product customization.
image: https://3dcloud.com/wp-content/uploads/2026/03/3dcloud-home-social.jpg
json_schemas:
- name: GetPimV1BatchDataIdResponse
  property_count: 1
  slug: marxentlabs-get-pim-v1-batch-data-id-response
- name: GetPimV1PublishTargetDataIdResponse
  property_count: 1
  slug: marxentlabs-get-pim-v1-publish-target-data-id-response
- name: PostPimV1ProductsRequest
  property_count: 1
  slug: marxentlabs-post-pim-v1-products-request
jsonld:
- class_count: 3
  name: Marxentlabs Context
  property_count: 2
  slug: marxentlabs-context
layout: provider
modified: '2026-12-15'
name: Marxentlabs
nav: Providers
network: true
overview: 'Marxentlabs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, 3D Visualization, Augmented Reality, Virtual Reality, and Retail Tech.


  The Marxentlabs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Marxentlabs'' developer surface includes authentication, getting-started guide, documentation, and 13 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Marxentlabs API Rules
  rule_count: 47
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 3
  slug: marxentlabs-rules
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 15.1
      score: 21.8
      weight: 0.15
    base: 26.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.04
  coverage:
    artifact_dirs: 17
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.0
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
    score: 21.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Marxentlabs Authentication
  slug: marxentlabs-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Marxentlabs Domain Security
  slug: marxentlabs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: marxentlabs
tags:
- Company
- 3D Visualization
- Augmented Reality
- Virtual Reality
- Retail Tech
- Software-as-a-Service
website: https://3dcloud.com
---
