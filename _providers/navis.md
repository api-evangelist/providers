---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Navis (Kaleris) Agentic Access
  operation_count: 8
  slug: navis-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL_template: https://{terminal}.navis.example.com/apex/n4/api/v2
  baseurl_source: spec_template
  description: Truck gate transactions
  name: Navis (Kaleris) Gate API
  slug: navis-gate-api
- baseURL_template: https://{terminal}.navis.example.com/apex/n4/api/v2
  baseurl_source: spec_template
  description: Container hold management
  name: Navis (Kaleris) Holds API
  slug: navis-holds-api
- baseURL_template: https://{terminal}.navis.example.com/apex/n4/api/v2
  baseurl_source: spec_template
  description: Work queues and crane operations
  name: Navis (Kaleris) Operations API
  slug: navis-operations-api
- baseURL_template: https://{terminal}.navis.example.com/apex/n4/api/v2
  baseurl_source: spec_template
  description: Container and cargo unit tracking
  name: Navis (Kaleris) Units API
  slug: navis-units-api
- baseURL_template: https://{terminal}.navis.example.com/apex/n4/api/v2
  baseurl_source: spec_template
  description: Vessel port call management and planning
  name: Navis (Kaleris) Vessel Visits API
  slug: navis-vessel-visits-api
artifact_total: 27
collections:
- collection_type: postman
  name: Navis N4 Terminal Operating System REST Gate API
  slug: postman-navis-gate-api
- collection_type: postman
  name: Navis N4 Terminal Operating System REST Gate Holds API
  slug: postman-navis-holds-api
- collection_type: postman
  name: Navis N4 Terminal Operating System REST Gate Operations API
  slug: postman-navis-operations-api
- collection_type: postman
  name: Navis N4 Terminal Operating System REST Gate Units API
  slug: postman-navis-units-api
- collection_type: postman
  name: Navis N4 Terminal Operating System REST Gate Vessel Visits API
  slug: postman-navis-vessel-visits-api
- collection_type: open
  name: Navis N4 Terminal Operating System REST Gate API
  slug: open-navis-gate-api
- collection_type: open
  name: Navis N4 Terminal Operating System REST Gate Holds API
  slug: open-navis-holds-api
- collection_type: open
  name: Navis N4 Terminal Operating System REST API
  slug: open-navis-n4
- collection_type: open
  name: Navis N4 Terminal Operating System REST Gate Operations API
  slug: open-navis-operations-api
- collection_type: open
  name: Navis N4 Terminal Operating System REST Gate Units API
  slug: open-navis-units-api
- collection_type: open
  name: Navis N4 Terminal Operating System REST Gate Vessel Visits API
  slug: open-navis-vessel-visits-api
common:
- group: design
  href: https://artifacts.apis.io/navis/rules/navis-rules.yml
  title: ''
  type: Spectral
  url: rules/navis-rules.yml
- group: design
  href: https://artifacts.apis.io/navis/rules/navis-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/navis-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/navis/json-ld/navis-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/navis-context.jsonld
- group: design
  href: https://artifacts.apis.io/navis/vocabulary/navis-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/navis-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/navis/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/navis/data-model/navis-data-model.yml
  title: ''
  type: DataModel
  url: data-model/navis-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://kaleris.com/compliance/
- group: design
  href: https://artifacts.apis.io/navis/errors/navis-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/navis-problem-types.yml
- group: design
  href: https://artifacts.apis.io/navis/conformance/navis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/navis-conformance.yml
- group: agent
  href: https://artifacts.apis.io/navis/well-known/navis-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/navis-well-known.yml
- group: other
  href: https://artifacts.apis.io/navis/hosts/navis-hosts.yml
  title: ''
  type: Hosts
  url: hosts/navis-hosts.yml
- group: other
  href: https://artifacts.apis.io/navis/vendors/navis-vendors.yml
  title: ''
  type: Vendors
  url: vendors/navis-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://kaleris.com/news/
- group: start
  title: ''
  type: Login
  url: https://kaleris.com/login/
- group: other
  title: ''
  type: Leadership
  url: https://kaleris.com/company/leadership/
- group: commercial
  href: https://artifacts.apis.io/navis/plans/navis-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/navis-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/navis/rate-limits/navis-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/navis-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/navis/finops/navis-finops.yml
  title: ''
  type: FinOps
  url: finops/navis-finops.yml
- group: other
  href: https://artifacts.apis.io/navis/capabilities/navis-capability-edges.yml
  title: Navis (Kaleris) Business Capability Map
  type: CapabilityMap
  url: capabilities/navis-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/navis-kaleris/overview
- group: agent
  href: https://artifacts.apis.io/navis/agentic-access/navis-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/navis-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/navis/security/navis-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/navis-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/navis/security/navis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/navis-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/navis/authentication/navis-authentication.yml
  title: ''
  type: Authentication
  url: authentication/navis-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/navis
- group: start
  title: ''
  type: Portal
  url: https://kaleris.com/
- group: company
  title: ''
  type: Website
  url: https://kaleris.com/
- group: operate
  title: ''
  type: Support
  url: https://kaleris.com/support/
- group: operate
  title: ''
  type: Support
  url: https://kaleriscommunity.force.com/
- group: company
  title: ''
  type: Blog
  url: https://kaleris.com/resources/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kaleris.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kaleris.com/terms-and-conditions/
- group: operate
  title: ''
  type: StatusPage
  url: https://trust.kaleris.com/
- group: other
  href: https://artifacts.apis.io/navis/privacy/navis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/navis-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/navis/compliance/navis-compliance.yml
  title: ''
  type: Attestations
  url: compliance/navis-compliance.yml
coverage:
  checked: '2026-12-10'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's documented hosts.
  evidence:
  - status: 200
    url: https://kaleris.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-03-18'
description: Navis (now operated by Kaleris) provides terminal operating systems and supply chain software for the maritime and intermodal industries. The flagship N4 product offers APIs for container tracking, vessel planning, berth scheduling, yard management, and gate operations, serving 650+ organizations across 95+ countries.
finops:
- has_sources: false
  method: generated
  name: Navis (Kaleris) Finops
  primary_unit: request
  service_category: API
  slug: navis-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/navis.png
json_schemas:
- name: Navis N4 Container Unit
  property_count: 18
  slug: navis-unit
jsonld:
- class_count: 9
  name: Navis Context
  property_count: 13
  slug: navis-context
layout: provider
modified: '2026-05-19'
name: Navis (Kaleris)
nav: Providers
network: true
overview: 'Navis (Kaleris) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Gate API, Holds API, Operations API, and 2 more. Tagged areas include Maritime, Ports, Terminal, Containers, and Logistics.


  The Navis (Kaleris) catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Navis (Kaleris)''s developer surface includes authentication, developer portal, support, engineering blog, and 31 more developer resources.'
plans:
- name: Navis (Kaleris) Plans Pricing
  plan_count: 3
  slug: navis-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 5
  name: Navis (Kaleris) Rate Limits
  slug: navis-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Navis (Kaleris) — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: navis-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Navis (Kaleris) API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: navis-rules
score:
  band: developing
  composite: 49.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 47.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.26
  coverage:
    artifact_dirs: 35
    catalog_earned: 60.2
    catalog_earned_first_party: 0.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 65.5
    developer_ergonomics: 44.7
    discoverability: 60.7
    operational_transparency: 21.4
  previous_composite: 49.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/navis/navis-2026-06-20T190102.png
security:
- kind: authentication
  name: Navis (Kaleris) Authentication
  slug: navis-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Navis (Kaleris) Domain Security
  slug: navis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Navis (Kaleris) Trust Center
  slug: navis-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: navis
tags:
- Maritime
- Ports
- Terminal
- Containers
- Logistics
website: https://kaleris.com/
---
