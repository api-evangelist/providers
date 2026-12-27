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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Contentful Agentic Access
  operation_count: 10
  slug: contentful-agentic-access
  summary_line: 10 operations
api_count: 8
apis:
- description: Contentful's Content Management API (CMA) helps you manage content in your spaces. To learn more about how to model your content, read our modeling guide.
  name: Contentful Content Management API
  slug: contentful-content-management-api
- description: In addition to the Content Delivery API (CDA) for published content, is the Preview API for previewing both published and unpublished content. It maintains the same behaviour and parameters as the CDA
  name: Contentful Preview API
  slug: contentful-preview-api
- description: The Contentful Images API allows the retrieval and manipulation of image files referenced from assets.
  name: Contentful Images API
  slug: contentful-images-api
- description: 'The GraphQL Content API provides a GraphQL API interface to the content from Contentful. Each Contentful space comes with a GraphQL schema based on its content model. This GraphQL schema is generated '
  name: Contentful GraphQL Content API
  slug: contentful-graphql-content-api
- description: Contentful's User Management API helps organizations programmatically manage their organizations, organization memberships, teams, space memberships and more.
  name: Contentful User Management API
  slug: contentful-user-management-api
- description: System for Cross-domain Identity Management, or SCIM, is an API specification created to facilitate the management of people and groups of people in cloud-based applications and services.
  name: Contentful SCIM API
  slug: contentful-scim-api
- description: Contentful webhooks are HTTP callbacks that notify subscriber endpoints when content events (ContentType, Entry, Asset, Task, Comment, Release, Workflow, Template Installation) and action events (Rele
  name: Contentful Webhooks
  slug: contentful-webhooks
- baseURL: https://cdn.contentful.com
  baseurl_source: declared
  description: The Spaces API from Contentful — 10 operation(s) for spaces.
  name: Contentful Spaces API
  phrasing_intents:
  - id: getSpace
    intent: Get a Contentful space
    question: What are the details of a Contentful space?
  - id: getContentTypes
    intent: List content types in an environment
    question: What content types are defined in a Contentful environment?
  - id: getContentType
    intent: Get one content type
    question: How do I fetch a single content type by ID?
  - id: getEntries
    intent: List entries in an environment
    question: How do I fetch all entries in a Contentful environment?
  - id: getEntry
    intent: Get one entry
    question: How do I fetch a single entry by ID?
  - id: getAssets
    intent: List assets in an environment
    question: How do I list all assets in a Contentful environment?
  - id: getAsset
    intent: Get one asset
    question: How do I fetch a single asset by ID?
  - id: getLocales
    intent: List locales in an environment
    question: Which locales are available in a Contentful environment?
  phrasing_ops: 10
  slug: contentful-spaces-api
artifact_total: 34
collections:
- collection_type: open
  name: Contentful Content Delivery Spaces API
  slug: open-contentful-spaces-api
- collection_type: open
  name: Contentful Webhooks
  slug: open-contentful-webhooks-asyncapi
- collection_type: open
  name: Contentful Content Delivery API
  slug: open-contentful
common:
- group: other
  href: https://artifacts.apis.io/contentful/capabilities/contentful-capability-edges.yml
  title: Contentful Business Capability Map
  type: CapabilityMap
  url: capabilities/contentful-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/contentful/rate-limits/contentful-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/contentful-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/contentful/finops/contentful-finops.yml
  title: ''
  type: FinOps
  url: finops/contentful-finops.yml
- group: agent
  href: https://artifacts.apis.io/contentful/agentic-access/contentful-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/contentful-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/contentful/security/contentful-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/contentful-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/contentful/security/contentful-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/contentful-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/contentful/security/contentful-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/contentful-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/contentful/authentication/contentful-authentication.yml
  title: ''
  type: Authentication
  url: authentication/contentful-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/contentful
- group: start
  title: ''
  type: Portal
  url: https://www.contentful.com/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://www.contentful.com/developers/docs/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.contentful.com/developers/changelog/
- group: company
  title: ''
  type: Blog
  url: https://www.contentful.com/blog/category/guides/
- group: commercial
  title: ''
  type: Plans
  url: https://www.contentful.com/pricing/
- group: start
  title: ''
  type: Signup
  url: https://www.contentful.com/sign-up/#small
- group: start
  title: ''
  type: Login
  url: https://be.contentful.com/login
- group: design
  title: ''
  type: Webhooks
  url: https://www.contentful.com/faq/webhooks/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.contentful.com/developers/changelog/
- group: build
  title: ''
  type: Code of Conduct
  url: https://www.contentful.com/developers/code-of-conduct/
- group: operate
  title: ''
  type: Support
  url: https://www.contentful.com/support/
- group: operate
  title: ''
  type: StackOverflow
  url: http://stackoverflow.com/questions/tagged/contentful?sort=newest
- group: auth
  title: ''
  type: Security
  url: https://www.contentful.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.contentful.com/legal/privacy-at-contentful/privacy-notice/
- group: company
  title: ''
  type: Website
  url: https://www.contentful.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/contentful
- group: auth
  title: ''
  type: Authentication
  url: https://www.contentful.com/developers/docs/references/authentication/
- group: build
  title: ''
  type: Integrations
  url: https://www.contentful.com/marketplace/
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/contentful/contentful-mcp-server
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/contentful/skill-kit
- group: other
  href: https://artifacts.apis.io/contentful/privacy/contentful-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/contentful-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/contentful/compliance/contentful-compliance.yml
  title: ''
  type: Attestations
  url: compliance/contentful-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/contentful/skills
created: 2023/11/20
description: Contentful is a content management platform that allows businesses to create, manage, and deliver digital content across various channels and devices. By using Contentful, companies can streamline their content creation process, collaborate with team members, and ensure a consistent and cohesive brand message.
finops:
- has_sources: false
  method: generated
  name: Contentful Finops
  primary_unit: request
  service_category: API
  slug: contentful-finops
  template: true
graphqls:
- description: 'The GraphQL Content API provides a GraphQL API interface to the content from Contentful. Each Contentful space comes with a GraphQL schema based on its content model. This GraphQL schema is generated '
  name: Contentful GraphQL API
  slug: contentful-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/contentful.png
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
- description: Remote MCP server at mcp.contentful.com over HTTP.
  name: Contentful MCP Server
  slug: contentful
modified: '2026-05-30'
name: Contentful
nav: Providers
network: true
overview: 'Contentful is listed with 8 APIs on the [APIs.io](https://apis.io/) network, including Webhooks, Spaces API, and 6 more. Tagged areas include CMS, Content, Content Management, and Headless CMS.


  The Contentful catalog on APIs.io includes 1 Spectral governance ruleset.


  Contentful''s developer surface includes authentication, developer portal, documentation, changelog, engineering blog, signup flow, support, and 25 more developer resources.'
plans:
- name: Contentful Plans Pricing
  plan_count: 3
  slug: contentful-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 5
  name: Contentful Rate Limits
  slug: contentful-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Contentful API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: contentful-rules
score:
  band: developing
  composite: 44.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    base: 42.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.81
  coverage:
    artifact_dirs: 28
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 13.6
    contract_quality: 57.1
    developer_ergonomics: 38.8
    discoverability: 56.7
    operational_transparency: 42.9
  previous_composite: 44.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/contentful/contentful-2026-06-20T174923.png
security:
- kind: authentication
  name: Contentful Authentication
  slug: contentful-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Contentful Domain Security
  slug: contentful-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Contentful Vulnerability Disclosure
  slug: contentful-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Contentful Trust Center
  slug: contentful-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 11
skills:
- name: contentful-help
  slug: contentful-help-2
- name: contentful-help
  slug: contentful-help-3
- name: contentful-help
  slug: contentful-help
- name: game-jam
  slug: game-jam
- name: get-to-know-you
  slug: get-to-know-you-2
- name: get-to-know-you
  slug: get-to-know-you-3
- name: get-to-know-you
  slug: get-to-know-you
- name: primitives-showcase
  slug: primitives-showcase
- name: ts-patterns
  slug: ts-patterns-2
- name: ts-patterns
  slug: ts-patterns-3
- name: ts-patterns
  slug: ts-patterns
slug: contentful
tags:
- CMS
- Content
- Content Management
- Headless CMS
website: https://www.contentful.com/
---
