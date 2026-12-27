---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Medium Agentic Access
  operation_count: 9
  slug: medium-agentic-access
  summary_line: 9 operations · 5 acting
api_count: 2
apis:
- baseURL: https://medium.com/m/oauth
  baseurl_source: contract
  description: Endpoints for initiating the OAuth2 authorization flow by redirecting users to Medium's authorization page.
  name: medium Authorization API
  phrasing_intents:
  - id: authorizeUser
    intent: Start OAuth2 authorization for a user
    question: How do I send a user to Medium to grant my app access?
  phrasing_ops: 1
  slug: medium-authorization-api
- baseURL: https://api.medium.com/v1
  baseurl_source: declared
  description: Operations for uploading images to Medium for use in posts. Supports JPEG, PNG, GIF, and TIFF formats.
  name: medium Images API
  phrasing_intents:
  - id: uploadImage
    intent: Upload an image for posts
    question: How do I upload an image so I can reference it in a Medium post?
  phrasing_ops: 1
  slug: medium-images-api
- baseURL: https://api.medium.com/v1
  baseurl_source: declared
  description: Operations for creating new posts on a user's profile or within a publication, supporting HTML and Markdown content formats.
  name: medium Posts API
  phrasing_intents:
  - id: createUserPost
    intent: Publish a post on a user's own profile
    question: How do I write a new post on my own Medium profile?
  - id: createPublicationPost
    intent: Create a post in a publication
    question: As an editor, how do I post an article into a Medium publication?
  phrasing_ops: 2
  slug: medium-posts-api
- baseURL: https://api.medium.com/v1
  baseurl_source: declared
  description: Operations for listing publications a user is associated with and retrieving contributors for a given publication.
  name: medium Publications API
  phrasing_intents:
  - id: listUserPublications
    intent: List a user's publications
    question: Which Medium publications does a user subscribe to, write for or edit?
  - id: listPublicationContributors
    intent: List contributors to a publication
    question: Who are the editors and writers of a publication?
  phrasing_ops: 2
  slug: medium-publications-api
- baseURL: https://medium.com/m/oauth
  baseurl_source: contract
  description: Endpoints for exchanging authorization codes for access tokens and refreshing expired access tokens.
  name: medium Tokens API
  phrasing_intents:
  - id: exchangeAuthorizationCode
    intent: Exchange an authorization code for tokens
    question: How do I turn the authorization code from the Medium OAuth callback into an access token?
  - id: refreshAccessToken
    intent: Refresh an expired access token
    question: How do I get a new access token once the old one expires?
  phrasing_ops: 2
  slug: medium-tokens-api
- baseURL: https://api.medium.com/v1
  baseurl_source: declared
  description: Operations for retrieving authenticated user profile information including username, name, URL, and avatar image.
  name: medium Users API
  phrasing_intents:
  - id: getAuthenticatedUser
    intent: Get the authenticated user
    question: How do I find my own user ID on Medium after logging in?
  phrasing_ops: 1
  slug: medium-users-api
artifact_total: 28
collections:
- collection_type: open
  name: Medium OAuth2 Authorization API
  slug: open-medium-authorization-api
- collection_type: open
  name: Medium OAuth2 Authorization Images API
  slug: open-medium-images-api
- collection_type: open
  name: Medium OAuth2 API
  slug: open-medium-oauth2
- collection_type: open
  name: Medium OAuth2 Authorization Posts API
  slug: open-medium-posts-api
- collection_type: open
  name: Medium OAuth2 Authorization Publications API
  slug: open-medium-publications-api
- collection_type: open
  name: Medium REST API
  slug: open-medium-rest-api
- collection_type: open
  name: Medium OAuth2 Authorization Tokens API
  slug: open-medium-tokens-api
- collection_type: open
  name: Medium OAuth2 Authorization Users API
  slug: open-medium-users-api
common:
- group: other
  href: https://artifacts.apis.io/medium/capabilities/medium-capability-edges.yml
  title: Medium Business Capability Map
  type: CapabilityMap
  url: capabilities/medium-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/medium/plans/medium-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/medium-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/medium/rate-limits/medium-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/medium-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/medium/finops/medium-finops.yml
  title: ''
  type: FinOps
  url: finops/medium-finops.yml
- group: agent
  href: https://artifacts.apis.io/medium/agentic-access/medium-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/medium-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/medium/security/medium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medium-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/medium/authentication/medium-authentication.yml
  title: ''
  type: Authentication
  url: authentication/medium-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/medium-com
- group: design
  href: https://artifacts.apis.io/medium/json-ld/medium-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/medium-context.jsonld
- group: docs
  href: https://artifacts.apis.io/medium/json-schema/medium-post-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/medium-post-schema.json
- group: docs
  href: https://artifacts.apis.io/medium/json-schema/medium-user-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/medium-user-schema.json
- group: docs
  href: https://artifacts.apis.io/medium/json-schema/medium-publication-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/medium-publication-schema.json
- group: company
  title: ''
  type: Blog
  url: https://medium.com/feed/blog
- group: company
  title: ''
  type: Website
  url: https://medium.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Medium
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/Medium/medium-api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/Medium/medium-api-docs#3-resources
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/Medium/medium-api-docs#2-authentication
- group: operate
  title: ''
  type: Support
  url: https://help.medium.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.medium.com/
- group: design
  href: https://artifacts.apis.io/medium/lifecycle/medium-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/medium-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/medium/packages/medium-packages.yml
  title: ''
  type: Packages
  url: packages/medium-packages.yml
- group: build
  href: https://artifacts.apis.io/medium/packages/medium-packages.yml
  title: ''
  type: SDKs
  url: packages/medium-packages.yml
- group: auth
  href: https://artifacts.apis.io/medium/scopes/medium-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/medium-scopes.yml
- group: design
  href: https://artifacts.apis.io/medium/conventions/medium-conventions.yml
  title: ''
  type: Conventions
  url: conventions/medium-conventions.yml
- group: design
  href: https://artifacts.apis.io/medium/errors/medium-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/medium-problem-types.yml
- group: design
  href: https://artifacts.apis.io/medium/conformance/medium-conformance.yml
  title: ''
  type: Conformance
  url: conformance/medium-conformance.yml
- group: design
  href: https://artifacts.apis.io/medium/data-model/medium-data-model.yml
  title: ''
  type: DataModel
  url: data-model/medium-data-model.yml
- group: agent
  href: https://artifacts.apis.io/medium/llms/medium-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/medium-llms.txt
- group: agent
  href: https://artifacts.apis.io/medium/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/medium/tk-daily-note-plugin
created: '2026-05-04'
description: 'Medium is an online publishing platform where writers publish stories and readers follow topics, publications and authors. Its developer surface is a small OAuth2 REST API at api.medium.com/v1 that lets an integration read the authenticated user''s profile, list the publications they write to or edit, upload images, and publish posts to a profile or into a publication. Medium states the API is no longer supported and does not accept new integrations: existing tokens continue to work, but new integration tokens have not been issued since 2023 and the documentation repository was archived in 2023.'
finops:
- has_sources: false
  method: generated
  name: Medium Finops
  primary_unit: request
  service_category: API
  slug: medium-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/medium.png
json_schemas:
- name: Medium Post
  property_count: 14
  slug: medium-post
- name: Medium Publication
  property_count: 6
  slug: medium-publication
- name: Medium User
  property_count: 5
  slug: medium-user
jsonld:
- class_count: 0
  name: Medium Context
  property_count: 5
  slug: medium-context
layout: provider
modified: '2026-09-17'
name: Medium
nav: Providers
network: true
overview: 'Medium publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Authorization API, Images API, Posts API, and 3 more. Tagged areas include Publishing, Content, Blogging, Media, and Social.


  The Medium catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Medium''s developer surface includes authentication, engineering blog, documentation, API reference, getting-started guide, support, and 25 more developer resources.'
plans:
- name: Medium Plans Pricing
  plan_count: 0
  slug: medium-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Medium Rate Limits
  slug: medium-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Medium — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: medium-jsonschema-spectral-rules
scopes:
- name: Medium Scopes
  scope_count: 4
  slug: medium-scopes
  summary_line: 4 scopes · authorization_code
score:
  band: thin
  composite: 37.7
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
    base: 37.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.7
  coverage:
    artifact_dirs: 31
    catalog_earned: 45.3
    catalog_earned_first_party: 0.0
    catalog_gap: 69.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 14.4
    contract_quality: 59.1
    developer_ergonomics: 55.2
    discoverability: 66.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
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
screenshot: https://apis.io/screenshots/medium/medium-2026-06-20T185123.png
security:
- kind: authentication
  name: Medium Authentication
  slug: medium-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Medium Domain Security
  slug: medium-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: medium-publish-post
  slug: medium-publish-post
  url: https://artifacts.apis.io/medium/skills/medium-publish-post.md
- name: medium-publish-to-publication
  slug: medium-publish-to-publication
  url: https://artifacts.apis.io/medium/skills/medium-publish-to-publication.md
slug: medium
tags:
- Publishing
- Content
- Blogging
- Media
- Social
- Writing
- OAuth
- Deprecated API
- Authentication
website: https://medium.com
---
