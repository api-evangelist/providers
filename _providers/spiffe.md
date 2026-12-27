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
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SPIFFE Agentic Access
  operation_count: 1
  slug: spiffe-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: The SPIFFE Workload API is a gRPC streaming interface through which workloads request and receive SPIFFE Verifiable Identity Documents (SVIDs) including X.509-SVIDs and JWT-SVIDs, as well as trust bun
  name: SPIFFE Workload API
  slug: spiffe-workload-api
- description: The SPIFFE X.509 SVID (SPIFFE Verifiable Identity Document) is a standard for encoding SPIFFE identities into X.509 certificates. The Subject Alternative Name field carries the SPIFFE ID URI, enabling
  name: SPIFFE X.509 SVID
  slug: spiffe-x509-svid-api
- description: The SPIFFE JWT SVID standard defines a format for encoding SPIFFE identities as JSON Web Tokens. JWT-SVIDs are used in scenarios where X.509 certificates are not practical, such as HTTP header-based a
  name: SPIFFE JWT SVID
  slug: spiffe-jwt-svid-api
- baseURL_template: https://{trust-domain}
  baseurl_source: spec_template
  description: SPIFFE trust bundle retrieval operations for fetching root CA certificates used to validate SVIDs issued by a trust domain
  name: SPIFFE Bundle API
  slug: spiffe-bundle-api
artifact_total: 19
asyncapis:
- description: 'The SPIFFE Workload API is a gRPC streaming interface through which workloads request and receive SPIFFE Verifiable Identity Documents (SVIDs) and trust bundle updates. Workloads subscribe to the API '
  name: SPIFFE Workload API Events
  slug: spiffe-workload-asyncapi
collections:
- collection_type: open
  name: SPIFFE Federation Endpoint Bundle API
  slug: open-spiffe-bundle-api
- collection_type: open
  name: SPIFFE Federation Bundle Endpoint API
  slug: open-spiffe-federation
common:
- group: commercial
  href: https://artifacts.apis.io/spiffe/plans/spiffe-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spiffe-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spiffe/rate-limits/spiffe-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spiffe-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spiffe/finops/spiffe-finops.yml
  title: ''
  type: FinOps
  url: finops/spiffe-finops.yml
- group: other
  href: https://artifacts.apis.io/spiffe/capabilities/spiffe-capability-edges.yml
  title: SPIFFE Business Capability Map
  type: CapabilityMap
  url: capabilities/spiffe-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/spiffe/spiffe/issues
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/spiffe/spiffe/blob/main/CODE-OF-CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/spiffe/spiffe/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/spiffe/spiffe/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/spiffe/agentic-access/spiffe-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spiffe-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spiffe/security/spiffe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spiffe-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spiffe-secure-production-identity-framework-for-everyone
- group: docs
  href: https://artifacts.apis.io/spiffe/json-schema/spiffe-svid-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/spiffe-svid-schema.json
- group: design
  href: https://artifacts.apis.io/spiffe/json-ld/spiffe-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/spiffe-context.jsonld
- group: design
  href: https://artifacts.apis.io/spiffe/rules/spiffe-rules.yml
  title: ''
  type: SpectralRules
  url: rules/spiffe-rules.yml
- group: design
  href: https://artifacts.apis.io/spiffe/vocabulary/spiffe-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spiffe-vocabulary.yml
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
  url: https://spiffe.io/docs/latest/spiffe-about/spiffe-concepts/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spiffe
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/spiffe/spiffe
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
- group: auth
  title: ''
  type: Security
  url: https://github.com/spiffe/spiffe/blob/main/SECURITY.md
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/spiffe
created: '2025'
description: Secure Production Identity Framework for Everyone (SPIFFE) is a set of open-source standards for securely identifying software systems in dynamic and heterogeneous environments through platform-agnostic, cryptographic identities. SPIFFE defines the SPIFFE ID URI format, the X.509 SVID and JWT SVID identity document formats, and the Workload API for issuing and rotating identities without secrets or passwords. SPIFFE is a graduated CNCF project.
examples:
- key_count: 2
  name: SPIFFE Get Trust Bundle Example
  slug: spiffe-get-trust-bundle-example
finops:
- has_sources: false
  method: generated
  name: SPIFFE Finops
  primary_unit: request
  service_category: API
  slug: spiffe-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spiffe.png
json_schemas:
- name: SPIFFE Identity Documents
  property_count: 0
  slug: spiffe-svid
json_structures:
- name: SPIFFE Svid Structure
  property_count: 0
  slug: spiffe-svid-structure
jsonld:
- class_count: 0
  name: Spiffe Context
  property_count: 7
  slug: spiffe-context
layout: provider
modified: '2026-05-19'
name: SPIFFE
nav: Providers
network: true
overview: 'SPIFFE publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Workload API, Bundle API, and 2 more. Tagged areas include Authentication, Cloud-Native, Graduated, Identity, and Security.


  The SPIFFE catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  SPIFFE''s developer surface includes documentation, getting-started guide, engineering blog, Stack Overflow tag, and 21 more developer resources.'
plans:
- name: SPIFFE Plans Pricing
  plan_count: 3
  slug: spiffe-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 5
  name: SPIFFE Rate Limits
  slug: spiffe-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: SPIFFE — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 6
  slug: spiffe-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: SPIFFE — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: spiffe-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: SPIFFE API Rules
  rule_count: 7
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 3
  slug: spiffe-rules
score:
  band: thin
  composite: 32.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: base
      contribution: 0.73
      facet: open_source
      score: 40.0
      weight: 0.1
    base: 32.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.88
  coverage:
    artifact_dirs: 21
    catalog_earned: 52.0
    catalog_earned_first_party: 0.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 55.7
    developer_ergonomics: 34.9
    discoverability: 57.1
    operational_transparency: 11.9
  open_source:
    applies: true
    score: 40.0
  previous_composite: 32.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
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
screenshot: https://apis.io/screenshots/spiffe/spiffe-2026-06-20T194311.png
security:
- kind: domain-security
  name: SPIFFE Domain Security
  slug: spiffe-domain-security
  summary_line: TLSv1.3 · HSTS
slug: spiffe
tags:
- Authentication
- Cloud-Native
- Graduated
- Identity
- Security
- Zero Trust
website: https://spiffe.io/
---
