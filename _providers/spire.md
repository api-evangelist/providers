---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: na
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
  score: 26.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SPIRE Agentic Access
  operation_count: 4
  slug: spire-agentic-access
  summary_line: 4 operations
api_count: 2
apis:
- description: The SPIRE Agent exposes the SPIFFE Workload API as a Unix domain socket, allowing workloads running on the same node to request their X.509-SVIDs and JWT-SVIDs without requiring any credentials. The W
  name: SPIRE Workload API
  slug: spire-workload-api
- description: The SPIRE Server exposes a gRPC API used by administrators and the SPIRE Agent to manage registration entries, node attestation, bundle federation, and server health. It allows creating and managing w
  name: SPIRE Server API
  slug: spire-server-api
- baseURL_template: https://{domain}
  baseurl_source: spec_template
  description: OpenID Connect discovery document endpoint that describes the OIDC provider configuration and supported capabilities.
  name: SPIRE Discovery API
  slug: spire-discovery-api
- baseURL_template: http://{bind_address}:{bind_port}
  baseurl_source: spec_template
  description: Liveness and readiness health check endpoints for SPIRE Server and SPIRE Agent components, suitable for use as Kubernetes probes.
  name: SPIRE Health API
  slug: spire-health-api
- baseURL_template: https://{domain}
  baseurl_source: spec_template
  description: JSON Web Key Set endpoint that exposes public keys used to verify JWT-SVIDs issued by SPIRE.
  name: SPIRE Keys API
  slug: spire-keys-api
artifact_total: 28
asyncapis:
- description: 'The SPIRE Workload API is a gRPC streaming interface exposed by the SPIRE Agent on each node, through which workloads request and receive SPIFFE Verifiable Identity Documents (SVIDs) and trust bundle '
  name: SPIRE Workload API Events
  slug: spire-workload-asyncapi
collections:
- collection_type: open
  name: SPIRE Health Check Discovery API
  slug: open-spire-discovery-api
- collection_type: open
  name: SPIRE Check Discovery Health API
  slug: open-spire-health-api
- collection_type: open
  name: SPIRE Health Check API
  slug: open-spire-health
- collection_type: open
  name: SPIRE Health Check Discovery Keys API
  slug: open-spire-keys-api
- collection_type: open
  name: SPIRE OIDC Discovery Provider API
  slug: open-spire-oidc-discovery
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/spire/overview
- group: commercial
  href: https://artifacts.apis.io/spire/plans/spire-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spire-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spire/rate-limits/spire-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spire-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spire/finops/spire-finops.yml
  title: ''
  type: FinOps
  url: finops/spire-finops.yml
- group: other
  href: https://artifacts.apis.io/spire/capabilities/spire-capability-edges.yml
  title: SPIRE Business Capability Map
  type: CapabilityMap
  url: capabilities/spire-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/spiffe/spire/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/spiffe/spire/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/spiffe/spire/blob/main/CODE-OF-CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/spiffe/spire/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/spiffe/spire/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/spire/agentic-access/spire-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spire-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spire/security/spire-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spire-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spiffe.io/
- group: docs
  title: ''
  type: Documentation
  url: https://spiffe.io/docs/latest/
- group: start
  title: ''
  type: GettingStarted
  url: https://spiffe.io/docs/latest/try/getting-started-k8s/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spiffe
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/spiffe/spire
- group: operate
  title: ''
  type: Community
  url: https://spiffe.io/community/
- group: operate
  title: ''
  type: Slack
  url: https://slack.spiffe.io
- group: company
  title: ''
  type: Blog
  url: https://spiffe.io/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/spiffe/spire/blob/main/CHANGELOG.md
- group: auth
  title: ''
  type: Security
  url: https://github.com/spiffe/spire/blob/main/SECURITY.md
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/spiffe
- group: docs
  href: https://artifacts.apis.io/spire/json-schema/spire-svid-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/spire-svid-schema.json
- group: docs
  href: https://artifacts.apis.io/spire/json-schema/spire-registration-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/spire-registration-schema.json
- group: design
  href: https://artifacts.apis.io/spire/json-structure/spire-svid-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/spire-svid-structure.json
- group: design
  href: https://artifacts.apis.io/spire/json-structure/spire-registration-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/spire-registration-structure.json
- group: design
  href: https://artifacts.apis.io/spire/json-ld/spire-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/spire-context.jsonld
- group: design
  href: https://artifacts.apis.io/spire/rules/spire-rules.yml
  title: ''
  type: SpectralRules
  url: rules/spire-rules.yml
- group: design
  href: https://artifacts.apis.io/spire/vocabulary/spire-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spire-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/spire/terms/spire-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spire-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/spire/data-license/spire-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/spire-data-license.yml
created: '2025'
description: SPIRE (SPIFFE Runtime Environment) is the reference implementation of the SPIFFE standard, providing a toolchain for establishing trust between software systems across a wide variety of hosting platforms through automated attestation and workload identity distribution. SPIRE manages a certificate authority, performs node and workload attestation, and issues SVIDs to workloads through the SPIFFE Workload API.
examples:
- key_count: 2
  name: SPIRE Get Jwks Example
  slug: spire-get-jwks-example
- key_count: 2
  name: SPIRE Get Liveness Example
  slug: spire-get-liveness-example
- key_count: 2
  name: SPIRE Get Openid Configuration Example
  slug: spire-get-openid-configuration-example
- key_count: 2
  name: SPIRE Get Readiness Example
  slug: spire-get-readiness-example
finops:
- has_sources: false
  method: generated
  name: SPIRE Finops
  primary_unit: request
  service_category: API
  slug: spire-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spire.png
json_schemas:
- name: SPIRE Registration Entries
  property_count: 0
  slug: spire-registration
- name: SPIRE SVID
  property_count: 5
  slug: spire-svid
json_structures:
- name: SPIRE Registration Structure
  property_count: 0
  slug: spire-registration-structure
- name: SPIRE Svid Structure
  property_count: 0
  slug: spire-svid-structure
jsonld:
- class_count: 0
  name: Spire Context
  property_count: 9
  slug: spire-context
layout: provider
modified: '2026-05-19'
name: SPIRE
nav: Providers
network: true
overview: 'SPIRE publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Workload API, Discovery API, Health API, and 2 more. Tagged areas include Authentication, Cloud-Native, Graduated, Identity, and Security.


  The SPIRE catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  SPIRE''s developer surface includes documentation, getting-started guide, engineering blog, changelog, Stack Overflow tag, and 27 more developer resources.'
plans:
- name: SPIRE Plans Pricing
  plan_count: 3
  slug: spire-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 5
  name: SPIRE Rate Limits
  slug: spire-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: SPIRE — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 6
  slug: spire-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: SPIRE — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: spire-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: SPIRE API Rules
  rule_count: 9
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 5
  slug: spire-rules
score:
  band: developing
  composite: 43.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: base
      contribution: 6.19
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 38.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.73
  coverage:
    artifact_dirs: 25
    catalog_earned: 57.4
    catalog_earned_first_party: 0.0
    catalog_gap: 57.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 27.3
    contract_quality: 58.9
    developer_ergonomics: 36.0
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 43.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/spire/spire-2026-06-20T194318.png
security:
- kind: domain-security
  name: SPIRE Domain Security
  slug: spire-domain-security
  summary_line: TLSv1.3 · HSTS
slug: spire
tags:
- Authentication
- Cloud-Native
- Graduated
- Identity
- Security
- Zero Trust
website: https://spiffe.io/
---
