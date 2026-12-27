---
access_model:
  confidence: high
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
  - rate-limits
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 32.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 90
  human_in_the_loop: 2
  name: dbt Labs Agentic Access
  operation_count: 172
  slug: dbtlabs-agentic-access
  summary_line: 172 operations · 90 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: dbt Cloud API v3 for programmatic administration of dbt Cloud accounts.
  name: dbt Cloud API
  slug: dbt-cloud-api
- baseURL: https://cloud.getdbt.com/
  baseurl_source: declared
  description: The Accounts API from dbt Labs, for accounts.
  name: dbt Labs Accounts API
  slug: dbtlabs-accounts-api
- baseURL: https://cloud.getdbt.com/
  baseurl_source: declared
  description: The Adapter Schema API from dbt Labs, for adapter schema.
  name: dbt Labs Adapter Schema API
  slug: dbtlabs-adapter-schema-api
- baseURL: https://cloud.getdbt.com/
  baseurl_source: declared
  description: The Adapters API from dbt Labs, for adapters.
  name: dbt Labs Adapters API
  slug: dbtlabs-adapters-api
- baseURL: https://cloud.getdbt.com/
  baseurl_source: declared
  description: The Analytics Credentials API from dbt Labs, for analytics credentials.
  name: dbt Labs Analytics Credentials API
  slug: dbtlabs-analytics-credentials-api
- baseURL: https://cloud.getdbt.com/
  baseurl_source: declared
  description: The Audit Logs API from dbt Labs, for audit logs.
  name: dbt Labs Audit Logs API
  slug: dbtlabs-audit-logs-api
- baseURL: https://cloud.getdbt.com/
  baseurl_source: declared
  description: The Connections API from dbt Labs, for connections.
  name: dbt Labs Connections API
  slug: dbtlabs-connections-api
- baseURL: https://cloud.getdbt.com/
  baseurl_source: declared
  description: The Credentials API from dbt Labs, for credentials.
  name: dbt Labs Credentials API
  slug: dbtlabs-credentials-api
- baseURL: https://cloud.getdbt.com/
  baseurl_source: declared
  description: The Environment Variables API from dbt Labs, for environment variables.
  name: dbt Labs Environment Variables API
  slug: dbtlabs-environment-variables-api
- baseURL: https://cloud.getdbt.com/
  baseurl_source: declared
  description: The Environments API from dbt Labs, for environments.
  name: dbt Labs Environments API
  slug: dbtlabs-environments-api
- baseURL: https://cloud.getdbt.com/
  baseurl_source: declared
  description: The Extended Attributes API from dbt Labs, for extended attributes.
  name: dbt Labs Extended Attributes API
  slug: dbtlabs-extended-attributes-api
- baseURL: https://cloud.getdbt.com/
  baseurl_source: declared
  description: The Favorite Assets API from dbt Labs, for favorite assets.
  name: dbt Labs Favorite Assets API
  slug: dbtlabs-favorite-assets-api
- baseURL: https://cloud.getdbt.com/
  baseurl_source: declared
  description: The Github Applications API from dbt Labs, for github applications.
  name: dbt Labs Github Applications API
  slug: dbtlabs-github-applications-api
- baseURL: https://cloud.getdbt.com/
  baseurl_source: declared
  description: The Groups API from dbt Labs, for groups.
  name: dbt Labs Groups API
  slug: dbtlabs-groups-api
- baseURL: https://cloud.getdbt.com/
  baseurl_source: declared
  description: The Invites API from dbt Labs, for invites.
  name: dbt Labs Invites API
  slug: dbtlabs-invites-api
- baseURL: https://cloud.getdbt.com/
  baseurl_source: declared
  description: The IP Restriction Endpoints API from dbt Labs, for ip restriction endpoints.
  name: dbt Labs IP Restriction Endpoints API
  slug: dbtlabs-ip-restriction-endpoints-api
- baseURL: https://cloud.getdbt.com/
  baseurl_source: declared
  description: The Jobs API from dbt Labs, for jobs.
  name: dbt Labs Jobs API
  slug: dbtlabs-jobs-api
- baseURL: https://cloud.getdbt.com/
  baseurl_source: declared
  description: The License Maps API from dbt Labs, for license maps.
  name: dbt Labs License Maps API
  slug: dbtlabs-license-maps-api
- baseURL: https://cloud.getdbt.com/
  baseurl_source: declared
  description: The Lineage Integrations API from dbt Labs, for lineage integrations.
  name: dbt Labs Lineage Integrations API
  slug: dbtlabs-lineage-integrations-api
- baseURL: https://cloud.getdbt.com/
  baseurl_source: declared
  description: The Mantle Migration API from dbt Labs, for mantle migration.
  name: dbt Labs Mantle Migration API
  slug: dbtlabs-mantle-migration-api
- baseURL: https://cloud.getdbt.com/
  baseurl_source: declared
  description: The Migration Inventory API from dbt Labs, for migration inventory.
  name: dbt Labs Migration Inventory API
  slug: dbtlabs-migration-inventory-api
- baseURL: https://cloud.getdbt.com/
  baseurl_source: declared
  description: The OAuth Configurations API from dbt Labs, for oauth configurations.
  name: dbt Labs OAuth Configurations API
  slug: dbtlabs-oauth-configurations-api
- baseURL: https://cloud.getdbt.com/
  baseurl_source: declared
  description: The Private Endpoints API from dbt Labs, for private endpoints.
  name: dbt Labs Private Endpoints API
  slug: dbtlabs-private-endpoints-api
- baseURL: https://cloud.getdbt.com/
  baseurl_source: declared
  description: The Profiles API from dbt Labs, for profiles.
  name: dbt Labs Profiles API
  slug: dbtlabs-profiles-api
- baseURL: https://cloud.getdbt.com/
  baseurl_source: declared
  description: The Projects API from dbt Labs, for projects.
  name: dbt Labs Projects API
  slug: dbtlabs-projects-api
- baseURL: https://cloud.getdbt.com/
  baseurl_source: declared
  description: The Projects Managed Repositories API from dbt Labs, for projects managed repositories.
  name: dbt Labs Projects Managed Repositories API
  slug: dbtlabs-projects-managed-repositories-api
- baseURL: https://cloud.getdbt.com/
  baseurl_source: declared
  description: The Repositories API from dbt Labs, for repositories.
  name: dbt Labs Repositories API
  slug: dbtlabs-repositories-api
- baseURL: https://cloud.getdbt.com/
  baseurl_source: declared
  description: The SCIM Endpoints API from dbt Labs, for scim endpoints.
  name: dbt Labs SCIM Endpoints API
  slug: dbtlabs-scim-endpoints-api
- baseURL: https://cloud.getdbt.com/
  baseurl_source: declared
  description: The Semantic Layer Credentials API from dbt Labs, for semantic layer credentials.
  name: dbt Labs Semantic Layer Credentials API
  slug: dbtlabs-semantic-layer-credentials-api
- baseURL: https://cloud.getdbt.com/
  baseurl_source: declared
  description: The Service Tokens API from dbt Labs, for service tokens.
  name: dbt Labs Service Tokens API
  slug: dbtlabs-service-tokens-api
- baseURL: https://cloud.getdbt.com/
  baseurl_source: declared
  description: The Users API from dbt Labs, for users.
  name: dbt Labs Users API
  slug: dbtlabs-users-api
- baseURL: https://cloud.getdbt.com/
  baseurl_source: declared
  description: The Webhooks API from dbt Labs, for webhooks.
  name: dbt Labs Webhooks API
  slug: dbtlabs-webhooks-api
artifact_total: 44
asyncapis:
- description: ''
  name: Dbtlabs Webhooks
  slug: dbtlabs-webhooks
common:
- group: other
  href: https://artifacts.apis.io/dbtlabs/capabilities/dbtlabs-capability-edges.yml
  title: dbt Labs Business Capability Map
  type: CapabilityMap
  url: capabilities/dbtlabs-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/dbtlabs/agentic-access/dbtlabs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dbtlabs-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/dbtlabs/rate-limits/dbtlabs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dbtlabs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dbtlabs/plans/dbtlabs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dbtlabs-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dbtlabs/rules/dbtlabs-rules.yml
  title: ''
  type: Spectral
  url: rules/dbtlabs-rules.yml
- group: design
  href: https://artifacts.apis.io/dbtlabs/json-ld/dbtlabs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dbtlabs-context.jsonld
- group: design
  href: https://artifacts.apis.io/dbtlabs/vocabulary/dbtlabs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dbtlabs-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dbtlabs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dbtlabs/asyncapi/dbtlabs-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/dbtlabs-webhooks.yml
- group: design
  href: https://artifacts.apis.io/dbtlabs/data-model/dbtlabs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dbtlabs-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.getdbt.com/
- group: design
  href: https://artifacts.apis.io/dbtlabs/errors/dbtlabs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dbtlabs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dbtlabs/conformance/dbtlabs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dbtlabs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dbtlabs/llms/dbtlabs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dbtlabs-llms.txt
- group: other
  href: https://artifacts.apis.io/dbtlabs/hosts/dbtlabs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dbtlabs-hosts.yml
- group: other
  href: https://artifacts.apis.io/dbtlabs/vendors/dbtlabs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dbtlabs-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getdbt.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.getdbt.com/signup
- group: auth
  title: ''
  type: Security
  url: https://www.getdbt.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.getdbt.com/press
- group: company
  title: ''
  type: Blog
  url: https://www.getdbt.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getdbt.com/best-practices/how-we-build-our-metrics/semantic-layer-2-setup
- group: auth
  href: https://artifacts.apis.io/dbtlabs/authentication/dbtlabs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dbtlabs-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dbtlabs/security/dbtlabs-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/dbtlabs-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/dbtlabs/security/dbtlabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dbtlabs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getdbt.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getdbt.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.getdbt.com/docs/dbt-apis/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getdbt.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getdbt.com/terms
created: '2026-11-30'
description: dbt Labs (formerly dbt Labs, Inc.) provides an open‑source data transformation tool and a cloud platform that enables analytics engineers to write modular SQL, test data pipelines, and deploy them with version control. The company focuses on modern, AI‑ready data workflows, offering dbt Core, dbt Cloud, and a catalog for data observability. It serves thousands of teams across industries, helping them build reliable, maintainable data models and accelerate analytics delivery.
image: https://www.getdbt.com/img/site-meta/facebook.png
jsonld:
- class_count: 120
  name: Dbtlabs Context
  property_count: 226
  slug: dbtlabs-context
layout: provider
modified: '2026-11-30'
name: dbt Labs
nav: Providers
network: true
overview: 'dbt Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Accounts API, Adapter Schema API, Adapters API, and 29 more. Tagged areas include Data, Analytics, Open Source, and Cloud.


  The dbt Labs catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  dbt Labs'' developer surface includes signup flow, engineering blog, getting-started guide, authentication, documentation, API reference, pricing, and 23 more developer resources.'
plans:
- name: dbt Labs Plans Pricing
  plan_count: 5
  slug: dbtlabs-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 4
  name: dbt Labs Rate Limits
  slug: dbtlabs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: dbt Labs API Rules
  rule_count: 51
  severity_counts:
    error: 39
    hint: 0
    info: 3
    warn: 9
  slug: dbtlabs-rules
score:
  band: developing
  composite: 54.1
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
    base: 53.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.1
  coverage:
    artifact_dirs: 25
    catalog_earned: 72.8
    catalog_earned_first_party: 24.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 64.1
    developer_ergonomics: 43.6
    discoverability: 66.1
    operational_transparency: 59.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 31
    mcp: derived
    skills: derived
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
security:
- kind: authentication
  name: dbt Labs Authentication
  slug: dbtlabs-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: dbt Labs Domain Security
  slug: dbtlabs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: dbt Labs Trust Center
  slug: dbtlabs-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, FedRAMP, GDPR
skill_count: 3
skills:
- name: dbtlabs-create-and-retrieve-connection
  slug: dbtlabs-create-and-retrieve-connection
  url: https://artifacts.apis.io/dbtlabs/skills/dbtlabs-create-and-retrieve-connection.md
- name: dbtlabs-create-and-test-webhook-subscription
  slug: dbtlabs-create-and-test-webhook-subscription
  url: https://artifacts.apis.io/dbtlabs/skills/dbtlabs-create-and-test-webhook-subscription.md
- name: dbtlabs-manage-user-credentials
  slug: dbtlabs-manage-user-credentials
  url: https://artifacts.apis.io/dbtlabs/skills/dbtlabs-manage-user-credentials.md
slug: dbtlabs
tags:
- Data
- Analytics
- Open Source
- Cloud
website: https://www.getdbt.com
---
