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
  band: agent-ready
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
    error_semantics: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Topaz Agentic Access
  operation_count: 15
  slug: topaz-agentic-access
  summary_line: 15 operations · 7 acting
api_count: 1
apis:
- baseURL: https://localhost:8383
  baseurl_source: declared
  description: Policy-driven decisions - is, decisiontree, and query - evaluated by the OPA engine.
  name: Topaz Authorizer API
  slug: topaz-authorizer-api
- baseURL: https://localhost:8383
  baseurl_source: declared
  description: Graph-based check and graph-expansion queries over the directory.
  name: Topaz Directory Checks API
  slug: topaz-directory-checks-api
- baseURL: https://localhost:8383
  baseurl_source: declared
  description: Objects in the Zanzibar-style directory - users, groups, resources, and other entities.
  name: Topaz Directory Objects API
  slug: topaz-directory-objects-api
- baseURL: https://localhost:8383
  baseurl_source: declared
  description: Relations (tuples) connecting subjects to objects in the directory graph.
  name: Topaz Directory Relations API
  slug: topaz-directory-relations-api
- baseURL: https://localhost:8383
  baseurl_source: declared
  description: OPA policy modules loaded into the authorizer.
  name: Topaz Policies API
  slug: topaz-policies-api
artifact_total: 17
collections:
- collection_type: open
  name: Topaz and Directory Authorizer API
  slug: open-topaz-authorizer-api
- collection_type: open
  name: Topaz and Directory Authorizer Directory Checks API
  slug: open-topaz-directory-checks-api
- collection_type: open
  name: Topaz and Directory Authorizer Directory Objects API
  slug: open-topaz-directory-objects-api
- collection_type: open
  name: Topaz and Directory Authorizer Directory Relations API
  slug: open-topaz-directory-relations-api
- collection_type: open
  name: Topaz and Directory Authorizer Policies API
  slug: open-topaz-policies-api
- collection_type: open
  name: Topaz Authorizer and Directory API
  slug: open-topaz
common:
- group: auth
  href: https://artifacts.apis.io/topaz/security/topaz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/topaz-domain-security.yml
- group: other
  href: https://artifacts.apis.io/topaz/capabilities/topaz-capability-edges.yml
  title: Topaz Business Capability Map
  type: CapabilityMap
  url: capabilities/topaz-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/aserto-dev/topaz/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/aserto-dev/topaz/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/aserto-dev/topaz/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/aserto-dev/topaz/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/aserto-dev/topaz/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/aserto-dev/topaz/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/topaz/agentic-access/topaz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/topaz-agentic-access.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aserto-dev/topaz
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aserto
- group: company
  title: ''
  type: Website
  url: https://www.topaz.sh/
- group: docs
  title: ''
  type: Documentation
  url: https://www.topaz.sh/docs
- group: commercial
  href: https://artifacts.apis.io/topaz/plans/topaz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/topaz-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/topaz/rate-limits/topaz-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/topaz-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/topaz/finops/topaz-finops.yml
  title: ''
  type: FinOps
  url: finops/topaz-finops.yml
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/aserto-dev/topaz
- group: commercial
  href: https://artifacts.apis.io/topaz/terms/topaz-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/topaz-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/topaz/data-license/topaz-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/topaz-data-license.yml
created: '2026-07-11'
description: Topaz is an open-source (Apache-2.0) authorizer for fine-grained, policy-based, real-time access control for applications and APIs, maintained by Aserto (github.com/aserto-dev/topaz). It combines the Open Policy Agent (OPA) decision engine with a built-in Zanzibar-style relationship directory, so you can express authorization as policy-as-code and model RBAC, ReBAC, and ABAC over an object graph of users, groups, resources, and relations. Topaz is self-hosted - you run the authorizer yourself (Docker or binary) and it exposes gRPC plus REST (gRPC-gateway) APIs from your own instance. The Authorizer API answers decisions (is, decisiontree, query); the Directory API reads and writes objects, relations, and permission checks; and a local web Console ships alongside. Aserto is the commercial hosted control plane built on Topaz for centrally managing policies, data, and decision logs across many deployed authorizers.
finops:
- has_sources: true
  method: generated
  name: Topaz Finops
  primary_unit: ''
  service_category: Identity and Access Management
  slug: topaz-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/topaz.png
layout: provider
modified: '2026-07-11'
name: Topaz
nav: Providers
network: true
overview: 'Topaz publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Authorizer API, Directory Checks API, Directory Objects API, and 2 more. Tagged areas include Access Control, Authorization, Fine-Grained Authorization, Open Source, and RBAC.


  The Topaz catalog on APIs.io includes 1 Spectral governance ruleset.


  Topaz''s developer surface includes documentation and 18 more developer resources.'
plans:
- name: Topaz Plans Pricing
  plan_count: 2
  slug: topaz-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 3
  name: Topaz Rate Limits
  slug: topaz-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Topaz API Rules
  rule_count: 67
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 1
  slug: topaz-rules
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    - against: base
      contribution: 6.96
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.36
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 13.6
    contract_quality: 51.1
    developer_ergonomics: 17.4
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 35.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/topaz/topaz-2026-09-02T163918.png
security:
- kind: domain-security
  name: Topaz Domain Security
  slug: topaz-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: topaz
tags:
- Access Control
- Authorization
- Fine-Grained Authorization
- Open Source
- RBAC
- ReBAC
- Zanzibar
- OPA
- Policy as Code
website: https://www.topaz.sh/
---
