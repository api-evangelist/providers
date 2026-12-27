---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Google Knowledge Graph Search Agentic Access
  operation_count: 1
  slug: google-knowledge-graph-agentic-access
  summary_line: 1 operation
api_count: 2
apis:
- baseURL: https://kgsearch.googleapis.com
  baseurl_source: declared
  description: The Knowledge Graph Entities API from Google Knowledge Graph Search — 1 operation(s) for knowledge graph entities.
  name: Google Knowledge Graph Search Knowledge Graph Entities API
  slug: google-knowledge-graph-entities-api
- baseURL: https://kgsearch.googleapis.com/v1
  baseurl_source: declared
  description: The Entities:search API from Google Knowledge Graph Search, for entities:search.
  name: Google Knowledge Graph Search Entities:search API
  slug: google-knowledge-graph-entities-search-api
artifact_total: 20
collections:
- collection_type: postman
  name: Google Knowledge Graph Search Entities:search API
  slug: postman-google-knowledge-graph-entities-search-api
- collection_type: open
  name: Google Knowledge Graph Search Entities:search API
  slug: open-google-knowledge-graph-entities-search-api
- collection_type: open
  name: Google Knowledge Graph Search API
  slug: open-openapi
common:
- group: agent
  href: https://artifacts.apis.io/google-knowledge-graph/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://support.google.com/
  title: ''
  type: Support
  url: https://support.google.com/?utm_source=about&utm_medium=referral&utm_campaign=footer-link
- group: other
  href: https://artifacts.apis.io/google-knowledge-graph/capabilities/google-knowledge-graph-capability-edges.yml
  title: Google Knowledge Graph Search Business Capability Map
  type: X-CapabilityMap
  url: capabilities/google-knowledge-graph-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/google-knowledge-graph/rules/google-knowledge-graph-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-knowledge-graph-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-knowledge-graph/rules/google-knowledge-graph-rules.yml
  title: ''
  type: Spectral
  url: rules/google-knowledge-graph-rules.yml
- group: design
  href: https://artifacts.apis.io/google-knowledge-graph/rules/google-knowledge-graph-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-knowledge-graph-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-knowledge-graph/json-ld/google-knowledge-graph-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-knowledge-graph-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-knowledge-graph/vocabulary/google-knowledge-graph-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-knowledge-graph-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-knowledge-graph/data-model/google-knowledge-graph-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-knowledge-graph-data-model.yml
- group: design
  href: https://artifacts.apis.io/google-knowledge-graph/conventions/google-knowledge-graph-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-knowledge-graph-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.google.com/knowledge-graph
- group: design
  href: https://artifacts.apis.io/google-knowledge-graph/lifecycle/google-knowledge-graph-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-knowledge-graph-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-knowledge-graph/errors/google-knowledge-graph-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-knowledge-graph-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-knowledge-graph/conformance/google-knowledge-graph-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-knowledge-graph-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-knowledge-graph/llms/google-knowledge-graph-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-knowledge-graph-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-knowledge-graph/well-known/google-knowledge-graph-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-knowledge-graph-security.txt
- group: agent
  href: https://artifacts.apis.io/google-knowledge-graph/well-known/google-knowledge-graph-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-knowledge-graph-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-knowledge-graph/hosts/google-knowledge-graph-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/google-knowledge-graph-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-knowledge-graph/packages/google-knowledge-graph-packages.yml
  title: ''
  type: SDKs
  url: packages/google-knowledge-graph-packages.yml
- group: build
  href: https://artifacts.apis.io/google-knowledge-graph/packages/google-knowledge-graph-packages.yml
  title: ''
  type: Packages
  url: packages/google-knowledge-graph-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-30846822:1794453669555206
- group: commercial
  href: https://artifacts.apis.io/google-knowledge-graph/finops/google-knowledge-graph-finops.yml
  title: ''
  type: FinOps
  url: finops/google-knowledge-graph-finops.yml
- group: company
  title: ''
  type: Website
  url: https://developers.google.com/knowledge-graph
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-knowledge-graph-search/overview
- group: agent
  href: https://artifacts.apis.io/google-knowledge-graph/agentic-access/google-knowledge-graph-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-knowledge-graph-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-knowledge-graph/security/google-knowledge-graph-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-knowledge-graph-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-knowledge-graph/security/google-knowledge-graph-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-knowledge-graph-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-knowledge-graph/authentication/google-knowledge-graph-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-knowledge-graph-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://developers.google.com/knowledge-graph
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/knowledge-graph/how-tos/search-widget
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/knowledge-graph
- group: auth
  title: ''
  type: Authentication
  url: https://developers.google.com/knowledge-graph/how-tos/authorizing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: design
  href: https://artifacts.apis.io/google-knowledge-graph/json-ld/context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/context.jsonld
- group: commercial
  href: https://artifacts.apis.io/google-knowledge-graph/terms/google-knowledge-graph-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-knowledge-graph-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-knowledge-graph/privacy/google-knowledge-graph-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/google-knowledge-graph-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/google-knowledge-graph/eligibility/google-knowledge-graph-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-knowledge-graph-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/google-knowledge-graph/data-license/google-knowledge-graph-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-knowledge-graph-data-license.yml
coverage:
  checked: '2026-12-23'
  detail: Documentation is HTML without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://developers.google.com/knowledge-graph/reference/rest/v1
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-03-13'
description: The Google Knowledge Graph Search API enables developers to query Google’s Knowledge Graph for entities such as people, places, organizations, and things. It returns structured JSON‑LD data that follows schema.org vocabularies, including entity names, descriptions, images, and relevance scores. The service supports rich metadata, multilingual results, and integrates with Google Cloud’s authentication mechanisms, allowing applications to enrich content, improve search relevance, and power knowledge‑driven features across web and mobile platforms.
finops:
- has_sources: false
  method: generated
  name: Google Knowledge Graph Search Finops
  primary_unit: request
  service_category: API
  slug: google-knowledge-graph-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-knowledge-graph.png
json_schemas:
- name: Google Knowledge Graph Entity
  property_count: 7
  slug: Entity
- name: SearchResponse
  property_count: 3
  slug: google-knowledge-graph-search-response
jsonld:
- class_count: 14
  name: context Context
  property_count: 0
  slug: context
- class_count: 2
  name: Google Knowledge Graph Context
  property_count: 2
  slug: google-knowledge-graph-context
layout: provider
modified: '2026-05-19'
name: Google Knowledge Graph Search
nav: Providers
network: true
overview: 'Google Knowledge Graph Search is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Knowledge Graph Entities API and Entities:search API. Tagged areas include Entities, Google, Knowledge Graph, Linked Data, and Schema.org.


  The Google Knowledge Graph Search catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Google Knowledge Graph Search''s developer surface includes support, sandbox, authentication, developer portal, getting-started guide, documentation, and 36 more developer resources.'
plans:
- name: Google Knowledge Graph Search Plans Pricing
  plan_count: 0
  slug: google-knowledge-graph-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Google Knowledge Graph Search Rate Limits
  slug: google-knowledge-graph-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Knowledge Graph Search — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-knowledge-graph-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Google Knowledge Graph Search API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: google-knowledge-graph-rules
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Google Knowledge Graph Search API Rules
  rule_count: 16
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 5
  slug: google-knowledge-graph-spectral-rules
score:
  band: strong
  composite: 56.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 53.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.33
  coverage:
    artifact_dirs: 43
    catalog_earned: 56.2
    catalog_earned_first_party: 0.0
    catalog_gap: 58.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.4
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 72.6
    developer_ergonomics: 67.9
    discoverability: 73.2
    operational_transparency: 31.0
  previous_composite: 56.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 50.0
      total: 2
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/google-knowledge-graph/google-knowledge-graph-2026-06-20T182208.png
security:
- kind: authentication
  name: Google Knowledge Graph Search Authentication
  slug: google-knowledge-graph-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Google Knowledge Graph Search Domain Security
  slug: google-knowledge-graph-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Knowledge Graph Search Vulnerability Disclosure
  slug: google-knowledge-graph-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: search-entities
  slug: google-knowledge-graph-search-entities
  url: https://artifacts.apis.io/google-knowledge-graph/skills/google-knowledge-graph-search-entities.md
slug: google-knowledge-graph
tags:
- Entities
- Google
- Knowledge Graph
- Linked Data
- Schema.org
- Semantic Search
website: https://developers.google.com/knowledge-graph
---
