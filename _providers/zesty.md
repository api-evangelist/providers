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
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 2
  name: Zesty Agentic Access
  operation_count: 47
  slug: zesty-agentic-access
  summary_line: 47 operations · 27 acting · 2 human-in-the-loop
api_count: 3
apis:
- baseURL: https://accounts.api.zesty.io/v1
  baseurl_source: spec
  description: The Zesty.io Instances API is a REST API that allows CRUD operations on Zesty.io instances. It provides access to content models, content items, fields, views, stylesheets, scripts, settings, head tag
  name: Zesty Instances API
  slug: instances-api
- baseURL: https://accounts.api.zesty.io/v1
  baseurl_source: spec
  description: Manage registered applications.
  name: Zesty Apps API
  slug: zesty-apps-api
- baseURL: https://auth.api.zesty.io
  baseurl_source: spec
  description: User authentication and session management.
  name: Zesty Authentication API
  slug: zesty-authentication-api
- baseURL: https://media-manager.api.zesty.io
  baseurl_source: spec
  description: Manage media bins (top-level containers).
  name: Zesty Bins API
  slug: zesty-bins-api
- baseURL: https://media-manager.api.zesty.io
  baseurl_source: spec
  description: Manage and upload media files.
  name: Zesty Files API
  slug: zesty-files-api
- baseURL: https://media-manager.api.zesty.io
  baseurl_source: spec
  description: Manage media groups (folders within bins).
  name: Zesty Groups API
  slug: zesty-groups-api
- baseURL: https://auth.api.zesty.io
  baseurl_source: spec
  description: Password management operations.
  name: Zesty Password API
  slug: zesty-password-api
- baseURL: https://media-manager.api.zesty.io
  baseurl_source: spec
  description: Resolve file ZUIDs to CDN URLs.
  name: Zesty Resolver API
  slug: zesty-resolver-api
- baseURL: https://accounts.api.zesty.io/v1
  baseurl_source: spec
  description: Manage roles and permissions.
  name: Zesty Roles API
  slug: zesty-roles-api
- baseURL: https://accounts.api.zesty.io/v1
  baseurl_source: spec
  description: Manage teams.
  name: Zesty Teams API
  slug: zesty-teams-api
- baseURL: https://accounts.api.zesty.io/v1
  baseurl_source: spec
  description: Manage API access tokens.
  name: Zesty Tokens API
  slug: zesty-tokens-api
- baseURL: https://accounts.api.zesty.io/v1
  baseurl_source: spec
  description: Manage user accounts.
  name: Zesty Users API
  slug: zesty-users-api
- baseURL: https://accounts.api.zesty.io/v1
  baseurl_source: spec
  description: Manage webhook subscriptions.
  name: Zesty Webhooks API
  slug: zesty-webhooks-api
artifact_total: 60
collections:
- collection_type: open
  name: Zesty Accounts API
  slug: open-zesty-accounts-api
- collection_type: open
  name: Zesty Accounts Apps API
  slug: open-zesty-apps-api
- collection_type: open
  name: Zesty Accounts Apps Audits API
  slug: open-zesty-audits-api
- collection_type: open
  name: Zesty Auth API
  slug: open-zesty-auth-api
- collection_type: open
  name: Zesty Accounts Apps Authentication API
  slug: open-zesty-authentication-api
- collection_type: open
  name: Zesty Accounts Apps Bins API
  slug: open-zesty-bins-api
- collection_type: open
  name: Zesty Accounts Apps Content Items API
  slug: open-zesty-content-items-api
- collection_type: open
  name: Zesty Accounts Apps Content Models API
  slug: open-zesty-content-models-api
- collection_type: open
  name: Zesty Accounts Apps Fields API
  slug: open-zesty-fields-api
- collection_type: open
  name: Zesty Accounts Apps Files API
  slug: open-zesty-files-api
- collection_type: open
  name: Zesty Accounts Apps Groups API
  slug: open-zesty-groups-api
- collection_type: open
  name: Zesty Accounts Apps Head Tags API
  slug: open-zesty-head-tags-api
- collection_type: open
  name: Zesty Accounts Apps Instances API
  slug: open-zesty-instances-api
- collection_type: open
  name: Zesty Media API
  slug: open-zesty-media-api
- collection_type: open
  name: Zesty Accounts Apps Navigation API
  slug: open-zesty-navigation-api
- collection_type: open
  name: Zesty Accounts Apps Password API
  slug: open-zesty-password-api
- collection_type: open
  name: Zesty Accounts Apps Publishing API
  slug: open-zesty-publishing-api
- collection_type: open
  name: Zesty Accounts Apps Resolver API
  slug: open-zesty-resolver-api
- collection_type: open
  name: Zesty Accounts Apps Roles API
  slug: open-zesty-roles-api
- collection_type: open
  name: Zesty Accounts Apps Scripts API
  slug: open-zesty-scripts-api
- collection_type: open
  name: Zesty Accounts Apps Search API
  slug: open-zesty-search-api
- collection_type: open
  name: Zesty Accounts Apps Settings API
  slug: open-zesty-settings-api
- collection_type: open
  name: Zesty Accounts Apps Stylesheets API
  slug: open-zesty-stylesheets-api
- collection_type: open
  name: Zesty Accounts Apps Teams API
  slug: open-zesty-teams-api
- collection_type: open
  name: Zesty Accounts Apps Tokens API
  slug: open-zesty-tokens-api
- collection_type: open
  name: Zesty Accounts Apps Users API
  slug: open-zesty-users-api
- collection_type: open
  name: Zesty Accounts Apps Views API
  slug: open-zesty-views-api
- collection_type: open
  name: Zesty Accounts Apps Webhooks API
  slug: open-zesty-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/zesty/plans/zesty-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zesty-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zesty/rate-limits/zesty-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zesty-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zesty/finops/zesty-finops.yml
  title: ''
  type: FinOps
  url: finops/zesty-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.zesty.io/
- group: agent
  href: https://artifacts.apis.io/zesty/agentic-access/zesty-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zesty-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zesty/security/zesty-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zesty-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zesty/authentication/zesty-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zesty-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zesty-io
- group: docs
  title: Documentation
  type: Documentation
  url: https://www.zesty.io/docs/
- group: docs
  title: API Reference
  type: Documentation
  url: https://docs.zesty.io/
- group: company
  title: Blog
  type: Blog
  url: https://www.zesty.io/mindshare/
- group: operate
  title: Contact
  type: Support
  url: https://www.zesty.io/contact/
- group: build
  title: GitHub Organization
  type: GitHub
  url: https://github.com/zesty-io
- group: build
  title: Node.js SDK
  type: SDKs
  url: https://github.com/zesty-io/node-sdk
- group: build
  title: Fetch Wrapper
  type: SDKs
  url: https://github.com/zesty-io/fetch-wrapper
- group: build
  title: ''
  type: Integrations
  url: https://www.zesty.io/integrations/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.zesty.io/llms.txt
created: '2025-02-17'
description: Zesty.io is a composable, data-driven, headless CMS platform that provides REST APIs for authentication, account management, instance content management, and media file management. All resources are identified by ZUIDs (Zesty Universal Identifiers). The platform supports WebEngine for traditional CMS, headless API architecture, GraphQL, and JamStack implementations. Built on Google Cloud Platform with Fastly edge caching.
finops:
- has_sources: true
  method: generated
  name: Zesty Finops
  primary_unit: ''
  service_category: Headless CMS
  slug: zesty-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zesty.png
json_schemas:
- name: Zesty Content Item
  property_count: 6
  slug: content-item
- name: Zesty Content Model
  property_count: 9
  slug: content-model
- name: Zesty Field
  property_count: 11
  slug: field
- name: Zesty Instance
  property_count: 7
  slug: instance
- name: Zesty Media Bin
  property_count: 4
  slug: media-bin
- name: Zesty Media File
  property_count: 9
  slug: media-file
- name: Zesty Media Group
  property_count: 6
  slug: media-group
- name: Zesty Role
  property_count: 6
  slug: role
- name: Zesty Team
  property_count: 5
  slug: team
- name: Zesty Token
  property_count: 5
  slug: token
- name: Zesty User
  property_count: 6
  slug: user
jsonld:
- class_count: 0
  name: Zesty Context
  property_count: 11
  slug: zesty-context
layout: provider
modified: '2026-05-19'
name: Zesty
nav: Providers
network: true
overview: 'Zesty publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Instances API, Apps API, Authentication API, and 10 more. Tagged areas include CMS, Composable, Content Management, GraphQL, and Headless CMS.


  The Zesty catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zesty''s developer surface includes authentication, documentation, engineering blog, support, GitHub presence, and 12 more developer resources.'
plans:
- name: Zesty Plans Pricing
  plan_count: 4
  slug: zesty-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 5
  name: Zesty Rate Limits
  slug: zesty-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Zesty — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: zesty-jsonschema-spectral-rules
score:
  band: thin
  composite: 35.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.17
  coverage:
    artifact_dirs: 18
    catalog_earned: 61.3
    catalog_earned_first_party: 0.0
    catalog_gap: 53.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 74.0
    developer_ergonomics: 34.9
    discoverability: 69.6
    operational_transparency: 11.9
  previous_composite: 35.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zesty/zesty-2026-06-20T201845.png
security:
- kind: authentication
  name: Zesty Authentication
  slug: zesty-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Zesty Domain Security
  slug: zesty-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: zesty
tags:
- CMS
- Composable
- Content Management
- GraphQL
- Headless CMS
- Media
website: https://www.zesty.io/
---
