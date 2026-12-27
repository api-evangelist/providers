---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Kili Technology Agentic Access
  operation_count: 1
  slug: kili-technology-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://cloud.kili-technology.com
  baseurl_source: declared
  description: The Graph QL API from Kili Technology, for graph ql.
  name: Kili Technology Graph QL API
  slug: kili-technology-graph-ql-api
artifact_total: 17
asyncapis:
- description: AsyncAPI 2.6 description of Kili Technology's **GraphQL subscription** surface. Kili's labeling application is served from a single GraphQL endpoint at `https://cloud.kili-technology.com/api/label/v2/
  name: Kili Technology Label Subscription (GraphQL over WebSocket)
  slug: kili-technology-asyncapi
collections:
- collection_type: open
  name: Kili Technology GraphQL API
  slug: open-kili-technology-graphql-api
- collection_type: open
  name: Kili Technology GraphQL API
  slug: open-kili-technology
common:
- group: design
  href: https://artifacts.apis.io/kili-technology/rules/kili-technology-rules.yml
  title: ''
  type: Spectral
  url: rules/kili-technology-rules.yml
- group: design
  href: https://artifacts.apis.io/kili-technology/rules/kili-technology-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/kili-technology-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/kili-technology/json-ld/kili-technology-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kili-technology-context.jsonld
- group: design
  href: https://artifacts.apis.io/kili-technology/vocabulary/kili-technology-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kili-technology-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kili-technology/data-model/kili-technology-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kili-technology-data-model.yml
- group: design
  href: https://artifacts.apis.io/kili-technology/errors/kili-technology-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kili-technology-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kili-technology/conformance/kili-technology-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kili-technology-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kili-technology/llms/kili-technology-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kili-technology-llms.txt
- group: agent
  href: https://artifacts.apis.io/kili-technology/well-known/kili-technology-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kili-technology-well-known.yml
- group: other
  href: https://artifacts.apis.io/kili-technology/hosts/kili-technology-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kili-technology-hosts.yml
- group: build
  href: https://artifacts.apis.io/kili-technology/integrations/kili-technology-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/kili-technology-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/kili-technology/vendors/kili-technology-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/kili-technology-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://blog.kili-technology.com/topic/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kili-technology.com/legal-notice
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kili-technology.com/
- group: build
  title: ''
  type: SDKs
  url: https://python-sdk-docs.kili-technology.com/latest/sdk/tutorials/plugins_development/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kili-technology.com/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.kili-technology.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kili-technology.com/docs/getting-started-with-kili
- group: commercial
  title: ''
  type: Pricing
  url: https://kili-technology.com/pricing
- group: agent
  href: https://artifacts.apis.io/kili-technology/agentic-access/kili-technology-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kili-technology-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kili-technology/security/kili-technology-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kili-technology-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kili-technology/security/kili-technology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kili-technology-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kili-technology/authentication/kili-technology-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kili-technology-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kili-technology
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kili-technology
- group: company
  title: ''
  type: Website
  url: https://kili-technology.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kili-technology.com
- group: commercial
  href: https://artifacts.apis.io/kili-technology/plans/kili-technology-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kili-technology-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kili-technology/rate-limits/kili-technology-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kili-technology-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kili-technology/finops/kili-technology-finops.yml
  title: ''
  type: FinOps
  url: finops/kili-technology-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://kili-technology.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/kili-technology/compliance/kili-technology-compliance.yml
  title: ''
  type: Attestations
  url: compliance/kili-technology-compliance.yml
coverage:
  checked: '2026-12-24'
  detail: Docs site returns a bot challenge and OpenAPI URLs return 404, so no machine‑readable spec is available.
  evidence:
  - status: 404
    url: https://docs.kili-technology.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-21'
description: Kili Technology is a training-data and data-labeling platform for building high-quality datasets for machine learning and LLMs. Its labeling application is fully programmable through a single GraphQL API (and a Python SDK) covering projects, assets, labels, issues, and users at https://cloud.kili-technology.com/api/label/v2/graphql.
finops:
- has_sources: true
  method: generated
  name: Kili Technology Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: kili-technology-finops
  template: false
graphqls:
- description: GraphQL interface for the [Kili Technology](https://kili-technology.com) training-data and
  name: Kili Technology GraphQL API
  slug: kili-technology-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kili-technology.png
json_schemas:
- name: GraphQLRequest
  property_count: 3
  slug: kili-technology-graph-qlrequest
- name: GraphQLResponse
  property_count: 2
  slug: kili-technology-graph-qlresponse
jsonld:
- class_count: 2
  name: Kili Technology Context
  property_count: 5
  slug: kili-technology-context
layout: provider
modified: '2026-06-21'
name: Kili Technology
nav: Providers
network: true
overview: 'Kili Technology publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Graph QL API. Tagged areas include Artificial Intelligence, Data Labeling, Training Data, Annotation, and GraphQL.


  The Kili Technology catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Kili Technology''s developer surface includes changelog, getting-started guide, pricing, authentication, documentation, engineering blog, and 27 more developer resources.'
plans:
- name: Kili Technology Plans Pricing
  plan_count: 3
  slug: kili-technology-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 3
  name: Kili Technology Rate Limits
  slug: kili-technology-rate-limits
rules:
- authorship: generated
  effective_rule_count: 32
  extends:
  - spectral:asyncapi
  name: Kili Technology — asyncapi rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 3
  slug: kili-technology-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Kili Technology API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: kili-technology-rules
score:
  band: strong
  composite: 56.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.84
  coverage:
    artifact_dirs: 31
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 18.3
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 70.5
    developer_ergonomics: 45.3
    discoverability: 83.9
    operational_transparency: 47.6
  previous_composite: 38.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kili-technology/kili-technology-2026-07-25T223739.png
security:
- kind: authentication
  name: Kili Technology Authentication
  slug: kili-technology-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Kili Technology Domain Security
  slug: kili-technology-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Kili Technology Trust Center
  slug: kili-technology-trust-center
  summary_line: trust center published
slug: kili-technology
tags:
- Artificial Intelligence
- Data Labeling
- Training Data
- Annotation
- GraphQL
- Real-Time
website: https://kili-technology.com
---
