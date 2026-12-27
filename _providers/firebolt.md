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
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 52
  human_in_the_loop: 5
  name: Firebolt Agentic Access
  operation_count: 96
  slug: firebolt-agentic-access
  summary_line: 96 operations · 52 acting · 5 human-in-the-loop
api_count: 1
apis:
- description: The Firebolt REST API issues SQL queries against running engines and manages account, engine, and database resources. Authentication is OAuth 2.0 client_credentials against `https://id.app.firebolt.io
  name: Firebolt REST API
  slug: firebolt-rest-api
- baseURL: https://api.app.firebolt.io
  baseurl_source: declared
  description: The auth.v1 API from Firebolt — 3 operation(s) for auth.v1.
  name: Firebolt Auth.v1 API
  slug: firebolt-auth-v1-api
- baseURL: https://api.app.firebolt.io
  baseurl_source: declared
  description: The aws.v2.credits API from Firebolt — 1 operation(s) for aws.v2.credits.
  name: Firebolt Aws.v2.credits API
  slug: firebolt-aws-v2-credits-api
- baseURL: https://api.app.firebolt.io
  baseurl_source: declared
  description: The aws.v2.instanceTypes API from Firebolt — 2 operation(s) for aws.v2.instancetypes.
  name: Firebolt Aws.v2.instance Types API
  slug: firebolt-aws-v2-instancetypes-api
- baseURL: https://api.app.firebolt.io
  baseurl_source: declared
  description: The aws.v2.marketplace API from Firebolt — 4 operation(s) for aws.v2.marketplace.
  name: Firebolt Aws.v2.marketplace API
  slug: firebolt-aws-v2-marketplace-api
- baseURL: https://api.app.firebolt.io
  baseurl_source: declared
  description: The aws.v2.tenants API from Firebolt — 1 operation(s) for aws.v2.tenants.
  name: Firebolt Aws.v2.tenants API
  slug: firebolt-aws-v2-tenants-api
- baseURL: https://api.app.firebolt.io
  baseurl_source: declared
  description: The compute.v1.instanceTypes API from Firebolt — 2 operation(s) for compute.v1.instancetypes.
  name: Firebolt Compute.v1.instance Types API
  slug: firebolt-compute-v1-instancetypes-api
- baseURL: https://api.app.firebolt.io
  baseurl_source: declared
  description: The compute.v1.providers API from Firebolt — 2 operation(s) for compute.v1.providers.
  name: Firebolt Compute.v1.providers API
  slug: firebolt-compute-v1-providers-api
- baseURL: https://api.app.firebolt.io
  baseurl_source: declared
  description: The compute.v1.regions API from Firebolt — 3 operation(s) for compute.v1.regions.
  name: Firebolt Compute.v1.regions API
  slug: firebolt-compute-v1-regions-api
- baseURL: https://api.app.firebolt.io
  baseurl_source: declared
  description: The core.v1.bindings API from Firebolt — 2 operation(s) for core.v1.bindings.
  name: Firebolt Core.v1.bindings API
  slug: firebolt-core-v1-bindings-api
- baseURL: https://api.app.firebolt.io
  baseurl_source: declared
  description: The core.v1.databases API from Firebolt — 3 operation(s) for core.v1.databases.
  name: Firebolt Core.v1.databases API
  slug: firebolt-core-v1-databases-api
- baseURL: https://api.app.firebolt.io
  baseurl_source: declared
  description: The core.v1.engineRevisions API from Firebolt — 2 operation(s) for core.v1.enginerevisions.
  name: Firebolt Core.v1.engine Revisions API
  slug: firebolt-core-v1-enginerevisions-api
- baseURL: https://api.app.firebolt.io
  baseurl_source: declared
  description: The core.v1.engines API from Firebolt — 7 operation(s) for core.v1.engines.
  name: Firebolt Core.v1.engines API
  slug: firebolt-core-v1-engines-api
- baseURL: https://api.app.firebolt.io
  baseurl_source: declared
  description: The editor.v1.scripts API from Firebolt — 2 operation(s) for editor.v1.scripts.
  name: Firebolt Editor.v1.scripts API
  slug: firebolt-editor-v1-scripts-api
- baseURL: https://api.app.firebolt.io
  baseurl_source: declared
  description: The iam.v2.account_members API from Firebolt — 3 operation(s) for iam.v2.account_members.
  name: Firebolt Iam.v2.account Members API
  slug: firebolt-iam-v2-account-members-api
- baseURL: https://api.app.firebolt.io
  baseurl_source: declared
  description: The iam.v2.accountMembers API from Firebolt — 8 operation(s) for iam.v2.accountmembers.
  name: Firebolt Iam.v2.account Members API
  slug: firebolt-iam-v2-accountmembers-api
- baseURL: https://api.app.firebolt.io
  baseurl_source: declared
  description: The iam.v2.accounts API from Firebolt — 2 operation(s) for iam.v2.accounts.
  name: Firebolt Iam.v2.accounts API
  slug: firebolt-iam-v2-accounts-api
- baseURL: https://api.app.firebolt.io
  baseurl_source: declared
  description: The iam.v2.actors API from Firebolt — 2 operation(s) for iam.v2.actors.
  name: Firebolt Iam.v2.actors API
  slug: firebolt-iam-v2-actors-api
- baseURL: https://api.app.firebolt.io
  baseurl_source: declared
  description: The iam.v2.databaseGrants API from Firebolt — 3 operation(s) for iam.v2.databasegrants.
  name: Firebolt Iam.v2.database Grants API
  slug: firebolt-iam-v2-databasegrants-api
- baseURL: https://api.app.firebolt.io
  baseurl_source: declared
  description: The iam.v2.permissions API from Firebolt — 2 operation(s) for iam.v2.permissions.
  name: Firebolt Iam.v2.permissions API
  slug: firebolt-iam-v2-permissions-api
- baseURL: https://api.app.firebolt.io
  baseurl_source: declared
  description: The iam.v2.policies API from Firebolt — 3 operation(s) for iam.v2.policies.
  name: Firebolt Iam.v2.policies API
  slug: firebolt-iam-v2-policies-api
- baseURL: https://api.app.firebolt.io
  baseurl_source: declared
  description: The iam.v2.roles API from Firebolt — 3 operation(s) for iam.v2.roles.
  name: Firebolt Iam.v2.roles API
  slug: firebolt-iam-v2-roles-api
- baseURL: https://api.app.firebolt.io
  baseurl_source: declared
  description: The iam.v2.serviceAccounts API from Firebolt — 4 operation(s) for iam.v2.serviceaccounts.
  name: Firebolt Iam.v2.service Accounts API
  slug: firebolt-iam-v2-serviceaccounts-api
- baseURL: https://api.app.firebolt.io
  baseurl_source: declared
  description: The iam.v2.users API from Firebolt — 8 operation(s) for iam.v2.users.
  name: Firebolt Iam.v2.users API
  slug: firebolt-iam-v2-users-api
artifact_total: 39
collections:
- collection_type: open
  name: Firebolt REST Firebolt REST API API
  slug: open-firebolt-firebolt-rest-api-api
- collection_type: open
  name: Firebolt REST Firebolt REST API Oauth API
  slug: open-firebolt-oauth-api
- collection_type: open
  name: Firebolt REST Firebolt REST API Query API
  slug: open-firebolt-query-api
- collection_type: open
  name: Firebolt REST Firebolt REST API Web API
  slug: open-firebolt-web-api
- collection_type: open
  name: Firebolt REST API
  slug: open-firebolt
common:
- group: other
  href: https://artifacts.apis.io/firebolt/capabilities/firebolt-capability-edges.yml
  title: Firebolt Business Capability Map
  type: CapabilityMap
  url: capabilities/firebolt-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/firebolt/agentic-access/firebolt-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/firebolt-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/firebolt/security/firebolt-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/firebolt-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/firebolt/security/firebolt-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/firebolt-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/firebolt/security/firebolt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/firebolt-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/firebolt/authentication/firebolt-authentication.yml
  title: ''
  type: Authentication
  url: authentication/firebolt-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/firebolt-db
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/firebolt
- group: company
  title: ''
  type: Website
  url: https://www.firebolt.io/
- group: start
  title: ''
  type: Portal
  url: https://docs.firebolt.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.firebolt.io/pricing
- group: commercial
  href: https://artifacts.apis.io/firebolt/plans/firebolt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/firebolt-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/firebolt/rate-limits/firebolt-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/firebolt-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/firebolt/finops/firebolt-finops.yml
  title: ''
  type: FinOps
  url: finops/firebolt-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.firebolt.io/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.firebolt.io/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.firebolt.io/blog
- group: other
  href: https://artifacts.apis.io/firebolt/compliance/firebolt-compliance.yml
  title: ''
  type: Attestations
  url: compliance/firebolt-compliance.yml
created: '2026-05-08'
description: Firebolt is a cloud data warehouse with elastic engines and consumption-based pricing. It exposes a REST API for issuing SQL queries and managing engines/databases, plus language SDKs (Python, Node.js, Java, .NET) and an OAuth service-account flow.
finops:
- has_sources: false
  method: generated
  name: Firebolt Finops
  primary_unit: request
  service_category: API
  slug: firebolt-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/firebolt.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.firebolt.io over HTTP; 3 tools listed.
  name: Firebolt MCP Server
  slug: firebolt
modified: '2026-09-16'
name: Firebolt
nav: Providers
network: true
overview: 'Firebolt publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Auth.v1 API, Aws.v2.credits API, Aws.v2.instance Types API, and 21 more. Tagged areas include Data Warehouse, Cloud, SQL, and Analytics.


  The Firebolt catalog on APIs.io includes 1 Spectral governance ruleset.


  Firebolt''s developer surface includes authentication, developer portal, pricing, engineering blog, and 14 more developer resources.'
plans:
- name: Firebolt Plans Pricing
  plan_count: 3
  slug: firebolt-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 5
  name: Firebolt Rate Limits
  slug: firebolt-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Firebolt API Rules
  rule_count: 38
  severity_counts:
    error: 28
    hint: 0
    info: 3
    warn: 7
  slug: firebolt-rules
score:
  band: thin
  composite: 35.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.15
  coverage:
    artifact_dirs: 21
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 41.4
    developer_ergonomics: 39.5
    discoverability: 66.7
    operational_transparency: 21.4
  previous_composite: 35.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 23
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/firebolt/firebolt-2026-06-20T181231.png
security:
- kind: authentication
  name: Firebolt Authentication
  slug: firebolt-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Firebolt Domain Security
  slug: firebolt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Firebolt Vulnerability Disclosure
  slug: firebolt-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Firebolt Trust Center
  slug: firebolt-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27018, HIPAA, GDPR
slug: firebolt
tags:
- Data Warehouse
- Cloud
- SQL
- Analytics
website: https://www.firebolt.io/
---
