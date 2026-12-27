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
    operation_distinctiveness: na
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
  score: 15.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: GraphQL API for parts, vendors, machines, work orders and quotes, as described on the developer portal.
  name: Gearflow Parts Hub GraphQL API
  slug: gearflow-parts-hub-graphql-api
- baseURL: https://gql.dashboard.gearflow.com
  baseurl_source: declared
  description: Gearflow API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-02); not the provider's own document.
  name: Gearflow API
  slug: gearflow-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/gearflow/rules/gearflow-rules.yml
  title: ''
  type: Spectral
  url: rules/gearflow-rules.yml
- group: design
  href: https://artifacts.apis.io/gearflow/json-ld/gearflow-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gearflow-context.jsonld
- group: design
  href: https://artifacts.apis.io/gearflow/vocabulary/gearflow-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gearflow-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gearflow/data-model/gearflow-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gearflow-data-model.yml
- group: auth
  href: https://artifacts.apis.io/gearflow/authentication/gearflow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gearflow-authentication.yml
- group: design
  href: https://artifacts.apis.io/gearflow/conformance/gearflow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gearflow-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gearflow/llms/gearflow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gearflow-llms.txt
- group: other
  href: https://artifacts.apis.io/gearflow/hosts/gearflow-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gearflow-hosts.yml
- group: other
  href: https://artifacts.apis.io/gearflow/vendors/gearflow-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gearflow-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gearflow.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gearflow.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://gearflow.com/category/news
- group: company
  title: ''
  type: Blog
  url: https://gearflow.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://devs.gearflow.com/parts-hub/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gearflow.com/
- group: auth
  href: https://artifacts.apis.io/gearflow/security/gearflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gearflow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gearflow.com
coverage:
  checked: '2026-12-02'
  detail: Developer portal renders GraphQL docs via JavaScript, no machine‑readable schema found.
  evidence:
  - status: 200
    url: https://devs.gearflow.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: Gearflow provides an AI‑powered procurement platform for fleet teams, enabling them to source parts, equipment, and services quickly and efficiently. Founded in 2018 as a parts marketplace, it now offers a full suite including parts sourcing, equipment rentals, mobilizations, maintenance tickets, and AI‑assisted workflow automation. The solution centralizes visibility, reduces costs, and streamlines communication between job sites and vendors, helping construction and industrial fleets scale without chaos.
image: https://cdn.prod.website-files.com/68e570d8077784977efa0fd1/6983c040a77988918ef235c3_Title%20slide%2C%20white%20BG.png
json_schemas:
- name: PostRequest
  property_count: 2
  slug: gearflow-post-request
jsonld:
- class_count: 1
  name: Gearflow Context
  property_count: 2
  slug: gearflow-context
layout: provider
modified: '2026-12-02'
name: Gearflow
nav: Providers
network: true
overview: 'Gearflow is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Procurement, Artificial Intelligence, Fleet Management, and Construction.


  The Gearflow catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Gearflow''s developer surface includes authentication, engineering blog, getting-started guide, documentation, and 13 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Gearflow API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: gearflow-rules
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 22.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.63
  coverage:
    artifact_dirs: 19
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 19.9
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.6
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
screenshot: https://apis.io/screenshots/gearflow/gearflow-2026-12-08T211507.png
security:
- kind: authentication
  name: Gearflow Authentication
  slug: gearflow-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Gearflow Domain Security
  slug: gearflow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gearflow
tags:
- Company
- Procurement
- Artificial Intelligence
- Fleet Management
- Construction
website: https://gearflow.com
---
