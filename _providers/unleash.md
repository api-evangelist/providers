---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: verified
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: most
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
  score: 37.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 196
  human_in_the_loop: 8
  name: Unleash Agentic Access
  operation_count: 352
  slug: unleash-agentic-access
  summary_line: 352 operations · 196 acting · 8 human-in-the-loop
api_count: 2
apis:
- description: API endpoint consumed by backend Unleash SDKs to fetch complete feature flag configurations including all activation strategies. Supports server-side flag evaluation with zero additional latency after
  name: Unleash Client API
  slug: client-api
- baseURL: https://app.unleash-instance.example.com
  baseurl_source: declared
  description: Configuration for the Unleash Admin UI. These endpoints should not be relied upon and can change at any point without prior notice.
  name: Unleash Admin UI API
  slug: unleash-admin-ui-api
- baseURL: https://app.unleash-instance.example.com
  baseurl_source: declared
  description: Create, update, and delete [Unleash API tokens](https://docs.getunleash.io/concepts/api-tokens-and-client-keys).
  name: Unleash API tokens API
  slug: unleash-api-tokens-api
- baseURL: https://app.unleash-instance.example.com
  baseurl_source: declared
  description: Revive or permanently delete [archived feature flags](https://docs.getunleash.io/advanced/archived_toggles).
  name: Unleash Archive API
  slug: unleash-archive-api
- baseURL: https://app.unleash-instance.example.com
  baseurl_source: declared
  description: Manage logins, passwords, etc.
  name: Unleash Auth API
  slug: unleash-auth-api
- baseURL: https://app.unleash-instance.example.com
  baseurl_source: declared
  description: Create, update, flag, and delete [banners](https://docs.getunleash.io/concepts/banners).
  name: Unleash Banners API
  slug: unleash-banners-api
- baseURL: https://app.unleash-instance.example.com
  baseurl_source: declared
  description: API for managing [change requests](https://docs.getunleash.io/concepts/change-requests).
  name: Unleash Change Requests API
  slug: unleash-change-requests-api
- baseURL: https://app.unleash-instance.example.com
  baseurl_source: declared
  description: Create, update, and delete [context fields](https://docs.getunleash.io/concepts/unleash-context) that Unleash is aware of.
  name: Unleash Context API
  slug: unleash-context-api
- baseURL: https://app.unleash-instance.example.com
  baseurl_source: declared
  description: Manage feature dependencies.
  name: Unleash Dependencies API
  slug: unleash-dependencies-api
- baseURL: https://app.unleash-instance.example.com
  baseurl_source: declared
  description: Create, update, delete, enable or disable [environments](https://docs.getunleash.io/concepts/environments) for this Unleash instance.
  name: Unleash Environments API
  slug: unleash-environments-api
- baseURL: https://app.unleash-instance.example.com
  baseurl_source: declared
  description: Read events from this Unleash instance.
  name: Unleash Events API
  slug: unleash-events-api
- baseURL: https://app.unleash-instance.example.com
  baseurl_source: declared
  description: Manage [feature flag types](https://docs.getunleash.io/concepts/feature-flags#feature-flag-types).
  name: Unleash Feature Types API
  slug: unleash-feature-types-api
- baseURL: https://app.unleash-instance.example.com
  baseurl_source: declared
  description: Create, update, and delete [feature flags](https://docs.getunleash.io/concepts/feature-flags).
  name: Unleash Features API
  slug: unleash-features-api
- baseURL: https://app.unleash-instance.example.com
  baseurl_source: declared
  description: The [Frontend API](https://docs.getunleash.io/concepts/front-end-api) is used for connecting client-side (frontend) applications to Unleash.
  name: Unleash Frontend API
  slug: unleash-frontend-api-api
- baseURL: https://app.unleash-instance.example.com
  baseurl_source: declared
  description: '[Import and export](https://docs.getunleash.io/concepts/import-export) the state of your Unleash instance.'
  name: Unleash Import/Export API
  slug: unleash-import-export-api
- baseURL: https://app.unleash-instance.example.com
  baseurl_source: declared
  description: Instance admin endpoints used to manage the Unleash instance itself.
  name: Unleash Instance Admin API
  slug: unleash-instance-admin-api
- baseURL: https://app.unleash-instance.example.com
  baseurl_source: declared
  description: Enable/disable the maintenance mode of Unleash.
  name: Unleash Maintenance API
  slug: unleash-maintenance-api
- baseURL: https://app.unleash-instance.example.com
  baseurl_source: declared
  description: Register, read, or delete metrics recorded by Unleash.
  name: Unleash Metrics API
  slug: unleash-metrics-api
- baseURL: https://app.unleash-instance.example.com
  baseurl_source: declared
  description: API for managing [notifications](https://docs.getunleash.io/concepts/notifications).
  name: Unleash Notifications API
  slug: unleash-notifications-api
- baseURL: https://app.unleash-instance.example.com
  baseurl_source: declared
  description: Endpoints related to the operational status of this Unleash instance.
  name: Unleash Operational API
  slug: unleash-operational-api
- baseURL: https://app.unleash-instance.example.com
  baseurl_source: declared
  description: Create, update, and delete [Personal access tokens](https://docs.getunleash.io/concepts/api-tokens-and-client-keys#personal-access-tokens).
  name: Unleash Personal access tokens API
  slug: unleash-personal-access-tokens-api
- baseURL: https://app.unleash-instance.example.com
  baseurl_source: declared
  description: Evaluate an Unleash context against your feature flags.
  name: Unleash Playground API
  slug: unleash-playground-api
- baseURL: https://app.unleash-instance.example.com
  baseurl_source: declared
  description: Create, update, and delete [Unleash projects](https://docs.getunleash.io/concepts/projects).
  name: Unleash Projects API
  slug: unleash-projects-api
- baseURL: https://app.unleash-instance.example.com
  baseurl_source: declared
  description: Create, update, and delete [Unleash Public Signup tokens](https://docs.getunleash.io/concepts/public-signup-tokens).
  name: Unleash Public signup tokens API
  slug: unleash-public-signup-tokens-api
- baseURL: https://app.unleash-instance.example.com
  baseurl_source: declared
  description: API for managing [release templates](https://docs.getunleash.io/concepts/release-templates).
  name: Unleash Release Templates API
  slug: unleash-release-templates-api
- baseURL: https://app.unleash-instance.example.com
  baseurl_source: declared
  description: Search for features.
  name: Unleash Search API
  slug: unleash-search-api
- baseURL: https://app.unleash-instance.example.com
  baseurl_source: declared
  description: Create, update, delete, and manage [segments](https://docs.getunleash.io/concepts/segments).
  name: Unleash Segments API
  slug: unleash-segments-api
- baseURL: https://app.unleash-instance.example.com
  baseurl_source: declared
  description: Endpoints for managing [Service Accounts](https://docs.getunleash.io/concepts/service-accounts), which enable programmatic access to the Unleash API.
  name: Unleash Service Accounts API
  slug: unleash-service-accounts-api
- baseURL: https://app.unleash-instance.example.com
  baseurl_source: declared
  description: Create, update, delete, manage [custom strategies](https://docs.getunleash.io/concepts/activation-strategies#custom-strategies).
  name: Unleash Strategies API
  slug: unleash-strategies-api
- baseURL: https://app.unleash-instance.example.com
  baseurl_source: declared
  description: Create, update, and delete [tags and tag types](https://docs.getunleash.io/concepts/feature-flags#tags).
  name: Unleash Tags API
  slug: unleash-tags-api
- baseURL: https://app.unleash-instance.example.com
  baseurl_source: declared
  description: API for information about telemetry collection
  name: Unleash Telemetry API
  slug: unleash-telemetry-api
- baseURL: https://app.unleash-instance.example.com
  baseurl_source: declared
  description: Endpoints related to unknown flags.
  name: Unleash Unknown Flags API
  slug: unleash-unknown-flags-api
- baseURL: https://app.unleash-instance.example.com
  baseurl_source: declared
  description: Endpoints related to [Unleash Edge](https://docs.getunleash.io/unleash-edge).
  name: Unleash Edge API
  slug: unleash-unleash-edge-api
- baseURL: https://app.unleash-instance.example.com
  baseurl_source: declared
  description: Experimental endpoints that may change or disappear at any time.
  name: Unleash Unstable API
  slug: unleash-unstable-api
- baseURL: https://app.unleash-instance.example.com
  baseurl_source: declared
  description: Manage users and passwords.
  name: Unleash Users API
  slug: unleash-users-api
- baseURL: https://app.unleash-instance.example.com
  baseurl_source: declared
  description: Create, update, and delete Unleash addons.
  name: Unleash Add Ons API
  slug: unleash-add-ons-api
artifact_total: 89
collections:
- collection_type: open
  name: Unleash Admin Addons API
  slug: open-unleash-addons-api
- collection_type: open
  name: Unleash Admin API
  slug: open-unleash-admin-api
- collection_type: open
  name: Unleash Admin Addons Admin UI API
  slug: open-unleash-admin-ui-api
- collection_type: open
  name: Unleash Admin Addons API tokens API
  slug: open-unleash-api-tokens-api
- collection_type: open
  name: Unleash Admin Addons Archive API
  slug: open-unleash-archive-api
- collection_type: open
  name: Unleash Admin Addons Auth API
  slug: open-unleash-auth-api
- collection_type: open
  name: Unleash Admin Addons Banners API
  slug: open-unleash-banners-api
- collection_type: open
  name: Unleash Admin Addons Change Requests API
  slug: open-unleash-change-requests-api
- collection_type: open
  name: Unleash Admin Addons Client API
  slug: open-unleash-client-api
- collection_type: open
  name: Unleash Admin Addons Context API
  slug: open-unleash-context-api
- collection_type: open
  name: Unleash Admin Addons Dependencies API
  slug: open-unleash-dependencies-api
- collection_type: open
  name: Unleash Admin Addons Environments API
  slug: open-unleash-environments-api
- collection_type: open
  name: Unleash Admin Addons Events API
  slug: open-unleash-events-api
- collection_type: open
  name: Unleash Admin Addons Feature Types API
  slug: open-unleash-feature-types-api
- collection_type: open
  name: Unleash Admin Addons Features API
  slug: open-unleash-features-api
- collection_type: open
  name: Unleash Admin Addons Frontend API API
  slug: open-unleash-frontend-api-api
- collection_type: open
  name: Unleash Frontend API
  slug: open-unleash-frontend-api
- collection_type: open
  name: Unleash Admin Addons Import/Export API
  slug: open-unleash-import-export-api
- collection_type: open
  name: Unleash Admin Addons Instance Admin API
  slug: open-unleash-instance-admin-api
- collection_type: open
  name: Unleash Admin Addons Maintenance API
  slug: open-unleash-maintenance-api
- collection_type: open
  name: Unleash Admin Addons Metrics API
  slug: open-unleash-metrics-api
- collection_type: open
  name: Unleash Admin Addons Notifications API
  slug: open-unleash-notifications-api
- collection_type: open
  name: Unleash Admin Addons Operational API
  slug: open-unleash-operational-api
- collection_type: open
  name: Unleash Admin Addons Personal access tokens API
  slug: open-unleash-personal-access-tokens-api
- collection_type: open
  name: Unleash Admin Addons Playground API
  slug: open-unleash-playground-api
- collection_type: open
  name: Unleash Admin Addons Projects API
  slug: open-unleash-projects-api
- collection_type: open
  name: Unleash Admin Addons Public signup tokens API
  slug: open-unleash-public-signup-tokens-api
- collection_type: open
  name: Unleash Admin Addons Release Templates API
  slug: open-unleash-release-templates-api
- collection_type: open
  name: Unleash Admin Addons Search API
  slug: open-unleash-search-api
- collection_type: open
  name: Unleash Admin Addons Segments API
  slug: open-unleash-segments-api
- collection_type: open
  name: Unleash Admin Addons Service Accounts API
  slug: open-unleash-service-accounts-api
- collection_type: open
  name: Unleash Admin Addons Strategies API
  slug: open-unleash-strategies-api
- collection_type: open
  name: Unleash Admin Addons Tags API
  slug: open-unleash-tags-api
- collection_type: open
  name: Unleash Admin Addons Telemetry API
  slug: open-unleash-telemetry-api
- collection_type: open
  name: Unleash Admin Addons Unknown Flags API
  slug: open-unleash-unknown-flags-api
- collection_type: open
  name: Unleash Admin Addons Unleash Edge API
  slug: open-unleash-unleash-edge-api
- collection_type: open
  name: Unleash Admin Addons Unstable API
  slug: open-unleash-unstable-api
- collection_type: open
  name: Unleash Admin Addons Users API
  slug: open-unleash-users-api
common:
- group: operate
  href: https://artifacts.apis.io/unleash/rate-limits/unleash-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/unleash-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/unleash/finops/unleash-finops.yml
  title: ''
  type: FinOps
  url: finops/unleash-finops.yml
- group: commercial
  href: https://artifacts.apis.io/unleash/plans/unleash-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unleash-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/unleash/capabilities/unleash-capability-edges.yml
  title: Unleash Business Capability Map
  type: CapabilityMap
  url: capabilities/unleash-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/unleash/agentic-access/unleash-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/unleash-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/unleash/security/unleash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unleash-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/unleash/authentication/unleash-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unleash-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getunleash
- group: company
  title: ''
  type: Website
  url: https://www.getunleash.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getunleash.io
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Unleash/unleash
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getunleash.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.getunleash.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/Unleash/unleash/releases
- group: build
  title: ''
  type: SDKs
  url: https://docs.getunleash.io/reference/sdks
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/unleash/refs/heads/main/vocabulary/unleash-vocabulary.yml
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/unleash/refs/heads/main/json-ld/unleash-context.jsonld
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/unleash/refs/heads/main/json-schema/unleash-feature-flag-schema.json
- group: build
  title: ''
  type: Integrations
  url: https://www.getunleash.io/partners
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.getunleash.io/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/unleash/unleash-claude-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/unleash/unleash-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/unleash/workshop-featureops-for-platform-engineers
created: '2026-03-16'
description: Unleash is the open-source feature management platform enabling progressive delivery, A/B testing, and canary releases through feature flags (feature toggles). Teams use Unleash to decouple code deployments from feature releases, control rollouts by user segment, run experiments with variants, and maintain kill switches for rapid incident response. Available as open-source (self-hosted) and as Unleash Cloud (managed).
examples:
- key_count: 2
  name: Unleash Client Features Example
  slug: unleash-client-features-example
- key_count: 2
  name: Unleash Create Feature Flag Example
  slug: unleash-create-feature-flag-example
- key_count: 2
  name: Unleash Toggle Feature Example
  slug: unleash-toggle-feature-example
finops:
- has_sources: true
  method: derived
  name: Unleash Finops
  primary_unit: seat
  service_category: ''
  slug: unleash-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/unleash.png
json_schemas:
- name: Unleash Feature Flag
  property_count: 13
  slug: unleash-feature-flag
json_structures:
- name: Unleash Feature Flag Structure
  property_count: 0
  slug: unleash-feature-flag-structure
jsonld:
- class_count: 11
  name: Unleash Context
  property_count: 27
  slug: unleash-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.getunleash.io over HTTP.
  name: Unleash MCP Server
  slug: unleash
modified: '2026-09-16'
name: Unleash
nav: Providers
network: true
overview: 'Unleash publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 36 APIs, including Client API, Admin UI API, API tokens API, and 33 more. Tagged areas include Feature Flags, Feature Management, Progressive Delivery, A/B Testing, and Open Source.


  The Unleash catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Unleash''s developer surface includes authentication, documentation, GitHub presence, pricing, engineering blog, changelog, and 17 more developer resources.'
plans:
- name: Unleash Plans Pricing
  plan_count: 2
  slug: unleash-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: Unleash Rate Limits
  slug: unleash-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Unleash — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: unleash-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Unleash API Rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 3
    warn: 4
  slug: unleash-rules
score:
  band: developing
  composite: 44.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 15.1
      score: 14.6
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 41.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.13
  coverage:
    artifact_dirs: 29
    catalog_earned: 65.5
    catalog_earned_first_party: 8.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 13.6
    contract_quality: 62.7
    developer_ergonomics: 36.5
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 44.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 2.8
      total: 36
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/unleash/unleash-2026-06-20T200436.png
security:
- kind: authentication
  name: Unleash Authentication
  slug: unleash-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Unleash Domain Security
  slug: unleash-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: unleash
tags:
- Feature Flags
- Feature Management
- Progressive Delivery
- A/B Testing
- Open Source
- Developer Tools
website: https://www.getunleash.io
---
