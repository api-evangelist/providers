---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Google Distributed Cloud Agentic Access
  operation_count: 7
  slug: google-distributed-cloud-agentic-access
  summary_line: 7 operations · 3 acting
api_count: 1
apis:
- description: The GDC Hardware Management API provides programmatic access to manage hardware lifecycle for Google Distributed Cloud deployments. Developers can use the API to track hardware orders, manage hardware
  name: GDC Hardware Management API
  slug: gdc-hardware-management-api
- baseURL: https://edgenetwork.googleapis.com
  baseurl_source: declared
  description: Operations for managing edge networks
  name: Google Distributed Cloud Networks API
  phrasing_intents:
  - id: listNetworks
    intent: List networks in a zone
    question: Which networks exist in a Distributed Cloud Edge zone?
  - id: createNetwork
    intent: Create a network in a zone
    question: How do I create a new network for a Distributed Cloud Edge zone?
  phrasing_ops: 2
  slug: google-distributed-cloud-networks-api
- baseURL: https://edgenetwork.googleapis.com
  baseurl_source: declared
  description: Operations for managing edge routers
  name: Google Distributed Cloud Routers API
  phrasing_intents:
  - id: listRouters
    intent: List routers in a zone
    question: Which routers exist in a Distributed Cloud zone?
  - id: createRouter
    intent: Create a router in a zone
    question: How do I create a new router for a network in a zone?
  phrasing_ops: 2
  slug: google-distributed-cloud-routers-api
- baseURL: https://edgenetwork.googleapis.com
  baseurl_source: declared
  description: Operations for managing subnets within edge networks
  name: Google Distributed Cloud Subnets API
  phrasing_intents:
  - id: listSubnets
    intent: List subnets in a zone
    question: Which subnets exist in a Distributed Cloud Edge zone?
  - id: createSubnet
    intent: Create a subnet in a zone
    question: How do I add a subnet to a Distributed Cloud Edge zone?
  phrasing_ops: 2
  slug: google-distributed-cloud-subnets-api
- baseURL: https://edgenetwork.googleapis.com
  baseurl_source: declared
  description: Operations for listing available edge zones
  name: Google Distributed Cloud Zones API
  phrasing_intents:
  - id: listZones
    intent: List edge zones for a location
    question: Which edge zones are available in a location for my Distributed Cloud project?
  phrasing_ops: 1
  slug: google-distributed-cloud-zones-api
artifact_total: 27
collections:
- collection_type: postman
  name: Google Distributed Cloud Edge Network Networks API
  slug: postman-google-distributed-cloud-networks-api
- collection_type: postman
  name: Google Distributed Cloud Edge Network Networks Routers API
  slug: postman-google-distributed-cloud-routers-api
- collection_type: postman
  name: Google Distributed Cloud Edge Network Networks Subnets API
  slug: postman-google-distributed-cloud-subnets-api
- collection_type: postman
  name: Google Distributed Cloud Edge Network Networks Zones API
  slug: postman-google-distributed-cloud-zones-api
- collection_type: open
  name: Google Distributed Cloud Edge Network API
  slug: open-distributed-cloud-edge-network-api
- collection_type: open
  name: Google Distributed Cloud Edge Network Networks API
  slug: open-google-distributed-cloud-networks-api
- collection_type: open
  name: Google Distributed Cloud Edge Network Networks Routers API
  slug: open-google-distributed-cloud-routers-api
- collection_type: open
  name: Google Distributed Cloud Edge Network Networks Subnets API
  slug: open-google-distributed-cloud-subnets-api
- collection_type: open
  name: Google Distributed Cloud Edge Network Networks Zones API
  slug: open-google-distributed-cloud-zones-api
common:
- group: design
  href: https://artifacts.apis.io/google-distributed-cloud/rules/google-distributed-cloud-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-distributed-cloud-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-distributed-cloud/rules/google-distributed-cloud-rules.yml
  title: ''
  type: Spectral
  url: rules/google-distributed-cloud-rules.yml
- group: design
  href: https://artifacts.apis.io/google-distributed-cloud/rules/google-distributed-cloud-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-distributed-cloud-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-distributed-cloud/vocabulary/google-distributed-cloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-distributed-cloud-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-distributed-cloud/data-model/google-distributed-cloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-distributed-cloud-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-distributed-cloud/cli/google-distributed-cloud-cli.yml
  title: ''
  type: CLI
  url: cli/google-distributed-cloud-cli.yml
- group: design
  href: https://artifacts.apis.io/google-distributed-cloud/lifecycle/google-distributed-cloud-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-distributed-cloud-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-distributed-cloud/conformance/google-distributed-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-distributed-cloud-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-distributed-cloud/llms/google-distributed-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-distributed-cloud-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-distributed-cloud/well-known/google-distributed-cloud-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-distributed-cloud-security.txt
- group: agent
  href: https://artifacts.apis.io/google-distributed-cloud/well-known/google-distributed-cloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-distributed-cloud-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-distributed-cloud/hosts/google-distributed-cloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-distributed-cloud-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-distributed-cloud/packages/google-distributed-cloud-packages.yml
  title: ''
  type: SDKs
  url: packages/google-distributed-cloud-packages.yml
- group: build
  href: https://artifacts.apis.io/google-distributed-cloud/packages/google-distributed-cloud-packages.yml
  title: ''
  type: Packages
  url: packages/google-distributed-cloud-packages.yml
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
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S1983413096:1794451879230936
- group: commercial
  href: https://artifacts.apis.io/google-distributed-cloud/plans/google-distributed-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-distributed-cloud-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-distributed-cloud/rate-limits/google-distributed-cloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-distributed-cloud-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-distributed-cloud/finops/google-distributed-cloud-finops.yml
  title: ''
  type: FinOps
  url: finops/google-distributed-cloud-finops.yml
- group: other
  href: https://artifacts.apis.io/google-distributed-cloud/capabilities/google-distributed-cloud-capability-edges.yml
  title: Google Distributed Cloud Business Capability Map
  type: CapabilityMap
  url: capabilities/google-distributed-cloud-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-distributed-cloud/overview
- group: agent
  href: https://artifacts.apis.io/google-distributed-cloud/agentic-access/google-distributed-cloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-distributed-cloud-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-distributed-cloud/security/google-distributed-cloud-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-distributed-cloud-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-distributed-cloud/security/google-distributed-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-distributed-cloud-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-distributed-cloud/authentication/google-distributed-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-distributed-cloud-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-distributed-cloud/scopes/google-distributed-cloud-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-distributed-cloud-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/distributed-cloud
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/distributed-cloud/docs/overview
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/distributed-cloud/docs
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/docs/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/distributed-cloud/edge/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloud.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: design
  href: https://artifacts.apis.io/google-distributed-cloud/json-ld/google-distributed-cloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-distributed-cloud-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/google-distributed-cloud/terms/google-distributed-cloud-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-distributed-cloud-terms-of-service.yml
created: '2026-03-13'
description: Google Distributed Cloud provides fully managed hardware and software solutions that extend Google Cloud infrastructure and services to the edge and into customer data centers. It supports both connected and air-gapped deployments, enabling organizations to run workloads locally while leveraging Google Cloud management, security, and services.
finops:
- has_sources: true
  method: derived
  name: Google Distributed Cloud Finops
  primary_unit: ''
  service_category: ''
  slug: google-distributed-cloud-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-distributed-cloud.png
json_schemas:
- name: Google Distributed Cloud Edge Network
  property_count: 8
  slug: google-distributed-cloud-network
jsonld:
- class_count: 0
  name: Google Distributed Cloud Context
  property_count: 4
  slug: google-distributed-cloud-context
layout: provider
modified: '2026-05-19'
name: Google Distributed Cloud
nav: Providers
network: true
overview: 'Google Distributed Cloud publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Networks API, Routers API, Subnets API, and 2 more. Tagged areas include Distributed Infrastructure, Edge Computing, Hardware, Hybrid Cloud, and Kubernetes.


  The Google Distributed Cloud catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Google Distributed Cloud''s developer surface includes CLI, sandbox, authentication, developer portal, getting-started guide, documentation, pricing, and 33 more developer resources.'
plans:
- name: Google Distributed Cloud Plans Pricing
  plan_count: 1
  slug: google-distributed-cloud-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 5
  name: Google Distributed Cloud Rate Limits
  slug: google-distributed-cloud-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Distributed Cloud — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-distributed-cloud-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Google Distributed Cloud API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: google-distributed-cloud-rules
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Google Distributed Cloud API Rules
  rule_count: 17
  severity_counts:
    error: 10
    hint: 0
    info: 2
    warn: 5
  slug: google-distributed-cloud-spectral-rules
scopes:
- name: Google Distributed Cloud Scopes
  scope_count: 1
  slug: google-distributed-cloud-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 57.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.69
  coverage:
    artifact_dirs: 36
    catalog_earned: 64.2
    catalog_earned_first_party: 8.0
    catalog_gap: 50.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 63.0
    developer_ergonomics: 66.3
    discoverability: 83.9
    operational_transparency: 35.7
  previous_composite: 57.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-distributed-cloud/google-distributed-cloud-2026-06-20T182158.png
security:
- kind: authentication
  name: Google Distributed Cloud Authentication
  slug: google-distributed-cloud-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Distributed Cloud Domain Security
  slug: google-distributed-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Distributed Cloud Vulnerability Disclosure
  slug: google-distributed-cloud-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-distributed-cloud
tags:
- Distributed Infrastructure
- Edge Computing
- Hardware
- Hybrid Cloud
- Kubernetes
- On-Premises
website: https://www.google.com/
---
