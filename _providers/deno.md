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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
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
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 1
  name: Deno Agentic Access
  operation_count: 43
  slug: deno-agentic-access
  summary_line: 43 operations · 23 acting · 1 human-in-the-loop
api_count: 3
apis:
- description: The Deno Runtime API is the built-in namespace of globals and modules available to all programs running on the Deno JavaScript and TypeScript runtime. It provides access to filesystem operations, netw
  name: Deno Runtime API
  slug: runtime-api
- description: Deno KV is a key-value database built directly into the Deno runtime and available as a globally distributed store on Deno Deploy. It is accessed via the Deno.Kv namespace and supports get, set, delet
  name: Deno KV API
  slug: kv-api
- description: The Deno Standard Library is a collection of audited TypeScript modules maintained by the Deno core team and published on JSR under the @std scope. It provides common utilities including HTTP server h
  name: Deno Standard Library
  slug: standard-library
- baseURL: https://api.deno.com/v2
  baseurl_source: declared
  description: Create, list, retrieve, update, and delete applications. Apps are the top-level containers for deployable code on Deno Deploy v2.
  name: Deno Apps API
  slug: deno-apps-api
- baseURL: https://api.deno.com/v1
  baseurl_source: declared
  description: Create, list, retrieve, redeploy, and delete deployments; access build and app logs
  name: Deno Deployments API
  slug: deno-deployments-api
- baseURL: https://api.deno.com/v1
  baseurl_source: declared
  description: Register and manage custom domains with TLS certificate support
  name: Deno Domains API
  slug: deno-domains-api
- baseURL: https://api.deno.com/v1
  baseurl_source: declared
  description: Create and manage Deno KV databases and backups
  name: Deno KV Databases API
  slug: deno-kv-databases-api
- baseURL: https://api.deno.com/v2
  baseurl_source: declared
  description: Query or stream runtime application logs for apps
  name: Deno Logs API
  slug: deno-logs-api
- baseURL: https://api.deno.com/v1
  baseurl_source: declared
  description: Retrieve organization details and analytics
  name: Deno Organizations API
  slug: deno-organizations-api
- baseURL: https://api.deno.com/v1
  baseurl_source: declared
  description: Create, list, update, and delete Deploy projects
  name: Deno Projects API
  slug: deno-projects-api
- baseURL: https://api.deno.com/v2
  baseurl_source: declared
  description: Deploy new revisions, track build progress, cancel builds, and delete revisions. Revisions are immutable snapshots of deployed code.
  name: Deno Revisions API
  slug: deno-revisions-api
artifact_total: 34
collections:
- collection_type: open
  name: Deno Deploy REST Apps API
  slug: open-deno-apps-api
- collection_type: open
  name: Deno Deploy REST API
  slug: open-deno-deploy-rest-api
- collection_type: open
  name: Deno Deploy API v2
  slug: open-deno-deploy-v2-api
- collection_type: open
  name: Deno Deploy REST Apps Deployments API
  slug: open-deno-deployments-api
- collection_type: open
  name: Deno Deploy REST Apps Domains API
  slug: open-deno-domains-api
- collection_type: open
  name: Deno Deploy REST Apps KV Databases API
  slug: open-deno-kv-databases-api
- collection_type: open
  name: Deno Deploy REST Apps Logs API
  slug: open-deno-logs-api
- collection_type: open
  name: Deno Deploy REST Apps Organizations API
  slug: open-deno-organizations-api
- collection_type: open
  name: Deno Deploy REST Apps Projects API
  slug: open-deno-projects-api
- collection_type: open
  name: Deno Deploy REST Apps Revisions API
  slug: open-deno-revisions-api
- collection_type: open
  name: Deno Subhosting API
  slug: open-deno-subhosting-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/deno/overview
- group: commercial
  href: https://artifacts.apis.io/deno/plans/deno-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/deno-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/deno/rate-limits/deno-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/deno-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/deno/finops/deno-finops.yml
  title: ''
  type: FinOps
  url: finops/deno-finops.yml
- group: other
  href: https://artifacts.apis.io/deno/capabilities/deno-capability-edges.yml
  title: Deno Business Capability Map
  type: CapabilityMap
  url: capabilities/deno-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/deno/agentic-access/deno-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/deno-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/deno/security/deno-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/deno-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/deno/security/deno-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deno-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/deno/authentication/deno-authentication.yml
  title: ''
  type: Authentication
  url: authentication/deno-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/deno
- group: company
  title: ''
  type: Website
  url: https://deno.com
- group: start
  title: ''
  type: Portal
  url: https://dash.deno.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.deno.com
- group: company
  title: ''
  type: Blog
  url: https://deno.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/denoland
- group: start
  title: ''
  type: Login
  url: https://dash.deno.com/signin
- group: design
  href: https://artifacts.apis.io/deno/json-ld/deno-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/deno-context.jsonld
- group: docs
  href: https://artifacts.apis.io/deno/json-schema/deno-deployment-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/deno-deployment-schema.json
- group: docs
  href: https://artifacts.apis.io/deno/json-schema/deno-kv-database-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/deno-kv-database-schema.json
- group: design
  href: https://artifacts.apis.io/deno/vocabulary/deno-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/deno-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/deno/rules/deno-rules.yml
  title: ''
  type: Rules
  url: rules/deno-rules.yml
- group: build
  title: ''
  type: Integrations
  url: https://deno.com/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.deno.com/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/denoland/skills
created: '2026-03-21'
description: Deno is a modern JavaScript and TypeScript runtime built on V8 that emphasizes security, simplicity, and developer productivity. It provides a comprehensive developer platform including the Deno Deploy serverless edge network, a built-in key-value store, and a standard library of audited modules, all designed to run TypeScript natively without additional tooling.
finops:
- has_sources: true
  method: generated
  name: Deno Finops
  primary_unit: varies
  service_category: Edge Compute / Serverless Runtime
  slug: deno-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/deno.png
json_schemas:
- name: Deno Deployment
  property_count: 11
  slug: deno-deployment
- name: Deno KV Database
  property_count: 6
  slug: deno-kv-database
jsonld:
- class_count: 0
  name: Deno Context
  property_count: 9
  slug: deno-context
layout: provider
modified: '2026-05-19'
name: Deno
nav: Providers
network: true
overview: 'Deno publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Apps API, Deployments API, Domains API, and 8 more. Tagged areas include Deployment, Edge, JavaScript, Runtime, and Serverless.


  The Deno catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Deno''s developer surface includes authentication, developer portal, documentation, engineering blog, and 20 more developer resources.'
plans:
- name: Deno Plans Pricing
  plan_count: 4
  slug: deno-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 8
  name: Deno Rate Limits
  slug: deno-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Deno — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: deno-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Deno API Rules
  rule_count: 5
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 3
  slug: deno-rules
score:
  band: developing
  composite: 44.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.88
  coverage:
    artifact_dirs: 24
    catalog_earned: 68.4
    catalog_earned_first_party: 0.0
    catalog_gap: 46.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 27.3
    contract_quality: 70.9
    developer_ergonomics: 40.0
    discoverability: 78.6
    operational_transparency: 21.4
  previous_composite: 44.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/deno/deno-2026-08-17T083117.png
security:
- kind: authentication
  name: Deno Authentication
  slug: deno-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Deno Domain Security
  slug: deno-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Deno Vulnerability Disclosure
  slug: deno-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: deno
tags:
- Deployment
- Edge
- JavaScript
- Runtime
- Serverless
- TypeScript
website: https://deno.com
---
