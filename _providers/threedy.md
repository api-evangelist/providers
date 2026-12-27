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
    consent_identity: signal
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
  score: 15.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Threedy API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-22); not the provider's own document.
  name: Threedy API
  slug: threedy-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/threedy/rules/threedy-rules.yml
  title: ''
  type: Spectral
  url: rules/threedy-rules.yml
- group: design
  href: https://artifacts.apis.io/threedy/json-ld/threedy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/threedy-context.jsonld
- group: design
  href: https://artifacts.apis.io/threedy/vocabulary/threedy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/threedy-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/threedy/data-model/threedy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/threedy-data-model.yml
- group: design
  href: https://artifacts.apis.io/threedy/conformance/threedy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/threedy-conformance.yml
- group: agent
  href: https://artifacts.apis.io/threedy/llms/threedy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/threedy-llms.txt
- group: other
  href: https://artifacts.apis.io/threedy/hosts/threedy-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/threedy-hosts.yml
- group: other
  href: https://artifacts.apis.io/threedy/vendors/threedy-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/threedy-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.threedy.io/sign-up-to-see-prices
- group: auth
  title: ''
  type: Security
  url: https://www.threedy.io/security
- group: commercial
  title: ''
  type: Pricing
  url: https://www.threedy.io/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.threedy.io/resources/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.threedy.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.threedy.io/3.14.3/getting_started/ai_agents.html
- group: docs
  title: ''
  type: Documentation
  url: https://docs.threedy.io/
- group: auth
  href: https://artifacts.apis.io/threedy/security/threedy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/threedy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.threedy.io
- group: company
  title: ''
  type: Blog
  url: https://www.threedy.io/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.threedy.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.threedy.io/legal-notice
- group: operate
  title: ''
  type: Support
  url: https://www.threedy.io/contact-us
coverage:
  checked: '2026-12-22'
  detail: No machine‑readable OpenAPI/AsyncAPI/GraphQL spec found despite public documentation.
  evidence:
  - status: 200
    url: https://www.threedy.io
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: Threedy provides 3D visualization software for industrial teams, enabling collaborative design review, model inspection, and real‑time data integration. The platform supports multiple file formats, offers cloud‑based rendering, and includes tools for annotations, measurements, and version control, helping engineers and manufacturers streamline product development and reduce errors.
image: https://cdn.prod.website-files.com/693aadc24c1c71eb52dec2f0/69a947fa23568b1d235e6f4b_graph!.jpg
json_schemas:
- name: GetApiCapabilitiesV1Response
  property_count: 1
  slug: threedy-get-api-capabilities-v1-response
- name: PostApiAgentV1Request
  property_count: 6
  slug: threedy-post-api-agent-v1-request
- name: PostApiAgentV1Response
  property_count: 1
  slug: threedy-post-api-agent-v1-response
jsonld:
- class_count: 3
  name: Threedy Context
  property_count: 7
  slug: threedy-context
layout: provider
modified: '2026-12-22'
name: Threedy
nav: Providers
network: true
overview: 'Threedy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, 3D Visualization, Industrial Software, Collaboration, and Cloud Rendering.


  The Threedy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Threedy''s developer surface includes signup flow, pricing, getting-started guide, documentation, engineering blog, support, and 15 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Threedy API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: threedy-rules
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 30.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.15
  coverage:
    artifact_dirs: 16
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 21.1
    developer_ergonomics: 37.2
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Threedy Domain Security
  slug: threedy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: threedy
tags:
- Company
- 3D Visualization
- Industrial Software
- Collaboration
- Cloud Rendering
website: https://www.threedy.io
---
