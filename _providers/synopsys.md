---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 20.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Synopsys Agentic Access
  operation_count: 12
  slug: synopsys-agentic-access
  summary_line: 12 operations · 2 acting
api_count: 2
apis:
- description: 'The Coverity Platform REST API provides programmatic access to Coverity static analysis results, project and stream management, defect management, and security findings. Coverity performs deep source '
  name: Synopsys Coverity REST API
  slug: coverity
- description: The Seeker REST API provides programmatic access to Seeker IAST (Interactive Application Security Testing) functionality including project management, vulnerability export, compliance reporting, and a
  name: Synopsys Seeker REST API
  slug: seeker
- baseURL: https://polaris.synopsys.com/api
  baseurl_source: declared
  description: Vendor entitlement queries from Synopsys Cloud.
  name: Synopsys Entitlements API
  slug: synopsys-entitlements-api
- baseURL: https://polaris.synopsys.com/api
  baseurl_source: declared
  description: Retrieve and manage security issues.
  name: Synopsys Issues API
  slug: synopsys-issues-api
- baseURL: https://polaris.synopsys.com/api
  baseurl_source: declared
  description: License file generation and delivery.
  name: Synopsys Licenses API
  slug: synopsys-licenses-api
- baseURL: https://polaris.synopsys.com/api
  baseurl_source: declared
  description: Project and branch management.
  name: Synopsys Projects API
  slug: synopsys-projects-api
- baseURL: https://polaris.synopsys.com/api
  baseurl_source: declared
  description: Generate and retrieve security reports.
  name: Synopsys Reports API
  slug: synopsys-reports-api
- baseURL: https://polaris.synopsys.com/api
  baseurl_source: declared
  description: Trigger and manage security scans.
  name: Synopsys Scans API
  slug: synopsys-scans-api
artifact_total: 30
collections:
- collection_type: open
  name: Synopsys Cloud OpenLink API
  slug: open-synopsys-cloud-openlink
- collection_type: open
  name: Synopsys Cloud OpenLink Entitlements API
  slug: open-synopsys-entitlements-api
- collection_type: open
  name: Synopsys Cloud OpenLink Entitlements Issues API
  slug: open-synopsys-issues-api
- collection_type: open
  name: Synopsys Cloud OpenLink Entitlements Licenses API
  slug: open-synopsys-licenses-api
- collection_type: open
  name: Synopsys Polaris API
  slug: open-synopsys-polaris
- collection_type: open
  name: Synopsys Cloud OpenLink Entitlements Projects API
  slug: open-synopsys-projects-api
- collection_type: open
  name: Synopsys Cloud OpenLink Entitlements Reports API
  slug: open-synopsys-reports-api
- collection_type: open
  name: Synopsys Cloud OpenLink Entitlements Scans API
  slug: open-synopsys-scans-api
common:
- group: other
  href: https://artifacts.apis.io/synopsys/capabilities/synopsys-capability-edges.yml
  title: Synopsys Business Capability Map
  type: CapabilityMap
  url: capabilities/synopsys-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/synopsys/plans/synopsys-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/synopsys-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/synopsys/rate-limits/synopsys-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/synopsys-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/synopsys/finops/synopsys-finops.yml
  title: ''
  type: FinOps
  url: finops/synopsys-finops.yml
- group: agent
  href: https://artifacts.apis.io/synopsys/agentic-access/synopsys-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/synopsys-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/synopsys/security/synopsys-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synopsys-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/synopsys/authentication/synopsys-authentication.yml
  title: ''
  type: Authentication
  url: authentication/synopsys-authentication.yml
- group: auth
  href: https://artifacts.apis.io/synopsys/scopes/synopsys-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/synopsys-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/synopsys
- group: company
  title: ''
  type: Website
  url: https://www.synopsys.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://polaris.synopsys.com/developer/
- group: operate
  title: ''
  type: Community
  url: https://community.synopsys.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/synopsys-sig
- group: design
  href: https://artifacts.apis.io/synopsys/json-ld/synopsys-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/synopsys-context.jsonld
- group: design
  href: https://artifacts.apis.io/synopsys/vocabulary/synopsys-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/synopsys-vocabulary.yml
created: '2026-05-03'
description: Synopsys is a global leader in semiconductor design EDA tools and software security testing. The company's Software Integrity Group (now rebranded as Black Duck) provides application security testing products including Polaris, Coverity (SAST), Black Duck (SCA), and Seeker (IAST). Synopsys also offers cloud-based EDA and semiconductor design services through the Synopsys Cloud platform with the OpenLink API for license entitlement management.
examples:
- key_count: 2
  name: Synopsys Cloud Openlink Getentitlements Example
  slug: synopsys-cloud-openlink-getEntitlements-example
- key_count: 2
  name: Synopsys Polaris Listissues Example
  slug: synopsys-polaris-listIssues-example
finops:
- has_sources: true
  method: generated
  name: Synopsys Finops
  primary_unit: ''
  service_category: Application Security / EDA
  slug: synopsys-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/synopsys.png
json_schemas:
- name: Security Issue
  property_count: 12
  slug: synopsys-security-issue
json_structures:
- name: Synopsys Security Issue Structure
  property_count: 0
  slug: synopsys-security-issue-structure
jsonld:
- class_count: 25
  name: Synopsys Context
  property_count: 3
  slug: synopsys-context
layout: provider
modified: '2026-05-19'
name: Synopsys
nav: Providers
network: true
overview: 'Synopsys publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Coverity REST API, Entitlements API, Issues API, and 5 more. Tagged areas include Software Security, Application Security Testing, Static Analysis, Software Composition Analysis, and EDA Tools.


  The Synopsys catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Synopsys'' developer surface includes authentication and 14 more developer resources.'
plans:
- name: Synopsys Plans Pricing
  plan_count: 1
  slug: synopsys-plans-pricing
press:
- date: ''
  title: Synopsys, Inc. | Investor Relations & Investor Resources
  url: https://investor.synopsys.com/overview/default.aspx
- date: ''
  title: NVIDIA | Synopsys Partnership
  url: https://www.synopsys.com/partners/nvidia.html
- date: ''
  title: Synopsys and Ansys are Now United
  url: https://www.synopsys.com/synopsys-ansys-united.html
- date: ''
  title: Synopsys News Releases - News Releases
  url: https://news.synopsys.com/
- date: ''
  title: Synopsys Outlines Vision for Engineering the Future
  url: https://www.prnewswire.com/news-releases/synopsys-outlines-vision-for-engineering-the-future-302711205.html
random_paper: 0
rate_limits:
- limit_count: 3
  name: Synopsys Rate Limits
  slug: synopsys-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Synopsys — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: synopsys-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Synopsys API Rules
  rule_count: 12
  severity_counts:
    error: 3
    hint: 0
    info: 2
    warn: 7
  slug: synopsys-rules
scopes:
- name: Synopsys Scopes
  scope_count: 1
  slug: synopsys-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.06
  coverage:
    artifact_dirs: 25
    catalog_earned: 56.0
    catalog_earned_first_party: 0.0
    catalog_gap: 59.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 27.3
    contract_quality: 60.4
    developer_ergonomics: 30.2
    discoverability: 67.9
    operational_transparency: 11.9
  previous_composite: 34.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 33.3
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/synopsys/synopsys-2026-06-20T194831.png
security:
- kind: authentication
  name: Synopsys Authentication
  slug: synopsys-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Synopsys Domain Security
  slug: synopsys-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: synopsys
tags:
- Software Security
- Application Security Testing
- Static Analysis
- Software Composition Analysis
- EDA Tools
- Semiconductor Design
- Fortune 1000
- Developer Tools
website: https://www.synopsys.com
---
