---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agent_skills: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: OptiFunder Agentic Access
  operation_count: 3
  slug: optifunder-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 2
apis:
- baseURL: https://app.optifunder.com
  baseurl_source: declared
  description: The Authenticate API from OptiFunder, for authenticate.
  name: OptiFunder Authenticate API
  slug: optifunder-authenticate-api
- baseURL: https://app.optifunder.com
  baseurl_source: declared
  description: Basic-auth token exchange for the OptiFunder application API.
  name: OptiFunder Authentication API
  slug: optifunder-authentication-api
- baseURL: https://app.optifunder.com
  baseurl_source: declared
  description: The Fedref API from OptiFunder, for fedref.
  name: OptiFunder Fedref API
  slug: optifunder-fedref-api
- baseURL: https://app.optifunder.com
  baseurl_source: declared
  description: The Health Check API from OptiFunder, for health check.
  name: OptiFunder Health Check API
  slug: optifunder-health-check-api
artifact_total: 15
common:
- group: auth
  href: https://artifacts.apis.io/optifunder/well-known/optifunder-portal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/optifunder-portal-security.txt
- group: docs
  title: ''
  type: Documentation
  url: https://dev.optifunder.com/
- group: build
  href: https://artifacts.apis.io/optifunder/integrations/optifunder-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/optifunder-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/optifunder/agentic-access/optifunder-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/optifunder-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/optifunder/rules/optifunder-rules.yml
  title: ''
  type: Spectral
  url: rules/optifunder-rules.yml
- group: design
  href: https://artifacts.apis.io/optifunder/json-ld/optifunder-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/optifunder-context.jsonld
- group: design
  href: https://artifacts.apis.io/optifunder/vocabulary/optifunder-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/optifunder-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/optifunder/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/optifunder/data-model/optifunder-data-model.yml
  title: ''
  type: DataModel
  url: data-model/optifunder-data-model.yml
- group: design
  href: https://artifacts.apis.io/optifunder/conventions/optifunder-conventions.yml
  title: ''
  type: Conventions
  url: conventions/optifunder-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.optifunder.com
- group: auth
  href: https://artifacts.apis.io/optifunder/security/optifunder-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/optifunder-trust-center.yml
- group: design
  href: https://artifacts.apis.io/optifunder/errors/optifunder-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/optifunder-problem-types.yml
- group: design
  href: https://artifacts.apis.io/optifunder/conformance/optifunder-conformance.yml
  title: ''
  type: Conformance
  url: conformance/optifunder-conformance.yml
- group: other
  href: https://artifacts.apis.io/optifunder/overlays/optifunder-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/optifunder-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/optifunder/well-known/optifunder-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/optifunder-well-known.yml
- group: other
  href: https://artifacts.apis.io/optifunder/hosts/optifunder-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/optifunder-hosts.yml
- group: other
  href: https://artifacts.apis.io/optifunder/vendors/optifunder-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/optifunder-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.optifunder.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://portal.support.optifunder.com/
- group: auth
  href: https://artifacts.apis.io/optifunder/authentication/optifunder-authentication.yml
  title: ''
  type: Authentication
  url: authentication/optifunder-authentication.yml
- group: auth
  href: https://artifacts.apis.io/optifunder/security/optifunder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/optifunder-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.optifunder.com
- group: start
  title: ''
  type: Login
  url: https://app.optifunder.com/login
- group: operate
  title: ''
  type: Support
  url: https://www.optifunder.com/get-support
- group: company
  title: ''
  type: Blog
  url: https://news.optifunder.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.optifunder.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/optifunder
- group: other
  title: ''
  type: Marketplace
  url: https://www.optifunder.com/optiexchange
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/optifunder
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.optifunder.com/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://na1.hs-data-privacy.com/request/pHgDFgTqKda4viNkYCnx8g
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.optifunder.com/subprocessors
created: '2026-12-23'
description: 'OptiFunder, founded in 2018 and based in Clayton, Missouri, builds mortgage warehouse management systems that connect mortgage originators and warehouse lenders across the funding lifecycle: Genesis for originators, Greyhound for warehouse lenders, and the OptiExchange partner network linking loan origination systems, fraud prevention, doc custodians, investors and FedWire providers. Its application host publishes an OpenAPI for a small authenticated API used to submit Fedwire reference data per loan. Backed by Arthur Ventures.'
image: https://www.optifunder.com/hubfs/WMS%20Screenshots%20(800%20%C3%97%20600%20px)%20(6).png
json_schemas:
- name: Body_authenticate_api_authenticate_post
  property_count: 2
  slug: optifunder-body-authenticate-api-authenticate-post
- name: FedRefData
  property_count: 1
  slug: optifunder-fed-ref-data
jsonld:
- class_count: 5
  name: Optifunder Context
  property_count: 12
  slug: optifunder-context
layout: provider
modified: '2026-12-23'
name: OptiFunder
nav: Providers
network: true
overview: 'OptiFunder publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Authenticate API, Authentication API, Fedref API, and 1 more. Tagged areas include Warehouse Management, Mortgage Originators, Warehouse Lenders, Funding Lifecycle, and Mortgage.


  The OptiFunder catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OptiFunder''s developer surface includes documentation, authentication, support, engineering blog, and 29 more developer resources.'
plans:
- name: OptiFunder Plans Pricing
  plan_count: 0
  slug: optifunder-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: OptiFunder Rate Limits
  slug: optifunder-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: OptiFunder API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: optifunder-rules
score:
  band: developing
  composite: 44.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.51
      facet: regulatory
      mean: 15.1
      score: 38.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.45
  coverage:
    artifact_dirs: 24
    catalog_earned: 59.2
    catalog_earned_first_party: 0.0
    catalog_gap: 55.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 68.6
    developer_ergonomics: 29.7
    discoverability: 76.8
    operational_transparency: 14.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 75.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: OptiFunder Authentication
  slug: optifunder-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: OptiFunder Domain Security
  slug: optifunder-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: OptiFunder Trust Center
  slug: optifunder-trust-center
  summary_line: SOC 2 Type II
skill_count: 1
skills:
- name: submit-fed-references
  slug: optifunder-submit-fed-references
  url: https://artifacts.apis.io/optifunder/skills/optifunder-submit-fed-references.md
slug: optifunder
tags:
- Warehouse Management
- Mortgage Originators
- Warehouse Lenders
- Funding Lifecycle
- Mortgage
- Fintech
- Lending
website: https://www.optifunder.com
---
