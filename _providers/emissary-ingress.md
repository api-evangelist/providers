---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Emissary-Ingress Agentic Access
  operation_count: 20
  slug: emissary-ingress-agentic-access
  summary_line: 20 operations · 11 acting
api_count: 1
apis:
- description: Emissary-Ingress supports a subset of the Kubernetes Gateway API standard, including GatewayClass, Gateway, and HTTPRoute resources. This enables teams to use the next-generation Kubernetes ingress st
  name: Emissary-Ingress Gateway API
  slug: emissary-ingress-gateway-api
- baseURL_template: https://{kubernetes-api-server}
  baseurl_source: spec_template
  description: Operations for managing Host custom resources that configure domain names, TLS certificate management via ACME/Let's Encrypt, and TLS termination for ingress traffic. A Host binds a hostname to TLS co
  name: Emissary-Ingress Host API
  slug: emissary-ingress-host-api
- baseURL_template: https://{kubernetes-api-server}
  baseurl_source: spec_template
  description: Operations for managing Mapping custom resources that define routing rules for inbound HTTP/HTTPS traffic. A Mapping connects a URL path or prefix to a backend Kubernetes service with support for head
  name: Emissary-Ingress Mapping API
  slug: emissary-ingress-mapping-api
- baseURL_template: https://{kubernetes-api-server}
  baseurl_source: spec_template
  description: Operations for managing RateLimitService custom resources that configure integration with external rate limiting services compatible with the Envoy rate limit API.
  name: Emissary-Ingress RateLimitService API
  slug: emissary-ingress-ratelimitservice-api
- baseURL_template: https://{kubernetes-api-server}
  baseurl_source: spec_template
  description: Operations for managing TLSContext custom resources that define reusable TLS configuration including certificates, cipher suites, minimum protocol versions, and client certificate validation settings.
  name: Emissary-Ingress TLSContext API
  slug: emissary-ingress-tlscontext-api
- baseURL_template: https://{kubernetes-api-server}
  baseurl_source: spec_template
  description: Operations for managing AuthService custom resources that configure external authentication and authorization services. Emissary-Ingress will call the configured auth service before forwarding request
  name: Emissary-Ingress Auth Service API
  slug: emissary-ingress-auth-service-api
artifact_total: 25
collections:
- collection_type: open
  name: Emissary-Ingress Configuration AuthService API
  slug: open-emissary-ingress-authservice-api
- collection_type: open
  name: Emissary-Ingress Configuration AuthService Host API
  slug: open-emissary-ingress-host-api
- collection_type: open
  name: Emissary-Ingress Configuration AuthService Mapping API
  slug: open-emissary-ingress-mapping-api
- collection_type: open
  name: Emissary-Ingress Configuration AuthService RateLimitService API
  slug: open-emissary-ingress-ratelimitservice-api
- collection_type: open
  name: Emissary-Ingress Configuration AuthService TLSContext API
  slug: open-emissary-ingress-tlscontext-api
- collection_type: open
  name: Emissary-Ingress Configuration API
  slug: open-emissary-ingress
common:
- group: design
  href: https://artifacts.apis.io/emissary-ingress/rules/emissary-ingress-rules.yml
  title: ''
  type: Spectral
  url: rules/emissary-ingress-rules.yml
- group: design
  href: https://artifacts.apis.io/emissary-ingress/rules/emissary-ingress-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/emissary-ingress-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/emissary-ingress/vocabulary/emissary-ingress-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/emissary-ingress-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/emissary-ingress/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/emissary-ingress/data-model/emissary-ingress-data-model.yml
  title: ''
  type: DataModel
  url: data-model/emissary-ingress-data-model.yml
- group: auth
  href: https://artifacts.apis.io/emissary-ingress/authentication/emissary-ingress-authentication.yml
  title: ''
  type: Authentication
  url: authentication/emissary-ingress-authentication.yml
- group: design
  href: https://artifacts.apis.io/emissary-ingress/errors/emissary-ingress-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/emissary-ingress-problem-types.yml
- group: design
  href: https://artifacts.apis.io/emissary-ingress/conformance/emissary-ingress-conformance.yml
  title: ''
  type: Conformance
  url: conformance/emissary-ingress-conformance.yml
- group: agent
  href: https://artifacts.apis.io/emissary-ingress/llms/emissary-ingress-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emissary-ingress-llms.txt
- group: other
  href: https://artifacts.apis.io/emissary-ingress/hosts/emissary-ingress-hosts.yml
  title: ''
  type: Hosts
  url: hosts/emissary-ingress-hosts.yml
- group: other
  href: https://artifacts.apis.io/emissary-ingress/vendors/emissary-ingress-vendors.yml
  title: ''
  type: Vendors
  url: vendors/emissary-ingress-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.gravitee.io/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getambassador.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gravitee.io/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gravitee.io/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.gravitee.io/news
- group: commercial
  href: https://artifacts.apis.io/emissary-ingress/plans/emissary-ingress-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/emissary-ingress-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/emissary-ingress/rate-limits/emissary-ingress-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/emissary-ingress-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/emissary-ingress/finops/emissary-ingress-finops.yml
  title: ''
  type: FinOps
  url: finops/emissary-ingress-finops.yml
- group: other
  href: https://artifacts.apis.io/emissary-ingress/capabilities/emissary-ingress-capability-edges.yml
  title: Emissary-Ingress Business Capability Map
  type: CapabilityMap
  url: capabilities/emissary-ingress-capability-edges.yml
- group: operate
  title: ''
  type: Releases
  url: https://github.com/emissary-ingress/emissary/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/emissary-ingress/emissary/blob/main/.github/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/emissary-ingress/emissary/blob/main/LICENSE
- group: other
  title: Gravitee
  type: ParentCompany
  url: https://www.gravitee.io/
- group: agent
  href: https://artifacts.apis.io/emissary-ingress/agentic-access/emissary-ingress-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/emissary-ingress-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/emissary-ingress/security/emissary-ingress-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emissary-ingress-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.getambassador.io/docs/emissary/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.getambassador.io/docs/emissary/latest/topics/install/yaml-install
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/emissary-ingress
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/emissary-ingress/emissary
- group: operate
  title: ''
  type: Support
  url: https://www.getambassador.io/docs/emissary/latest/about/support
- group: operate
  title: ''
  type: Community
  url: https://emissary-ingress.dev/docs/4.0/community/
- group: operate
  title: ''
  type: Issue Tracker
  url: https://github.com/emissary-ingress/emissary/issues
- group: company
  title: ''
  type: Blog
  url: https://blog.getambassador.io/
- group: design
  href: https://artifacts.apis.io/emissary-ingress/json-ld/emissary-ingress-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/emissary-ingress-context.jsonld
- group: docs
  href: https://artifacts.apis.io/emissary-ingress/json-schema/emissary-ingress-mapping-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/emissary-ingress-mapping-schema.json
- group: commercial
  href: https://artifacts.apis.io/emissary-ingress/terms/emissary-ingress-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/emissary-ingress-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/emissary-ingress/data-license/emissary-ingress-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/emissary-ingress-data-license.yml
- group: company
  title: ''
  type: Website
  url: https://emissary-ingress.dev
created: '2026-03-16'
description: Emissary-Ingress is a CNCF incubating Kubernetes-native API gateway built on the Envoy proxy. It provides ingress control, load balancing, authentication, rate limiting, and traffic management for microservices. Emissary-Ingress is configured through Kubernetes custom resources and supports canary releases, circuit breaking, and automatic retries.
finops:
- has_sources: false
  method: generated
  name: Emissary-Ingress Finops
  primary_unit: request
  service_category: API
  slug: emissary-ingress-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/emissary-ingress.png
json_schemas:
- name: AuthServiceList
  property_count: 4
  slug: emissary-ingress-auth-service-list
- name: AuthService
  property_count: 4
  slug: emissary-ingress-auth-service
- name: Emissary-Ingress Mapping
  property_count: 5
  slug: emissary-ingress-mapping
jsonld:
- class_count: 0
  name: Emissary Ingress Context
  property_count: 10
  slug: emissary-ingress-context
layout: provider
modified: '2026-05-19'
name: Emissary-Ingress
nav: Providers
network: true
overview: 'Emissary-Ingress publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Host API, Mapping API, RateLimitService API, and 3 more. Tagged areas include API Gateway, Cloud-Native, Envoy, Incubating, and Ingress.


  The Emissary-Ingress catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Emissary-Ingress'' developer surface includes authentication, pricing, documentation, getting-started guide, support, engineering blog, and 33 more developer resources.'
plans:
- name: Emissary-Ingress Plans Pricing
  plan_count: 3
  slug: emissary-ingress-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 5
  name: Emissary-Ingress Rate Limits
  slug: emissary-ingress-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Emissary-Ingress — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: emissary-ingress-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Emissary-Ingress API Rules
  rule_count: 59
  severity_counts:
    error: 55
    hint: 0
    info: 2
    warn: 2
  slug: emissary-ingress-rules
score:
  band: developing
  composite: 40.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    - against: base
      contribution: 1.07
      facet: open_source
      score: 50.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.38
  coverage:
    artifact_dirs: 33
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 65.3
    developer_ergonomics: 19.2
    discoverability: 58.9
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 50.0
  previous_composite: 40.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/emissary-ingress/emissary-ingress-2026-06-20T180636.png
security:
- kind: authentication
  name: Emissary-Ingress Authentication
  slug: emissary-ingress-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Emissary-Ingress Domain Security
  slug: emissary-ingress-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: emissary-ingress-create-and-get-mapping
  slug: emissary-ingress-create-and-get-mapping
  url: https://artifacts.apis.io/emissary-ingress/skills/emissary-ingress-create-and-get-mapping.md
slug: emissary-ingress
tags:
- API Gateway
- Cloud-Native
- Envoy
- Incubating
- Ingress
- Kubernetes
website: https://emissary-ingress.dev
---
