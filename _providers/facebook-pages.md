---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Facebook Pages API Agentic Access
  operation_count: 18
  slug: facebook-pages-agentic-access
  summary_line: 18 operations · 7 acting
api_count: 1
apis:
- description: Graph API endpoints for reading and managing Facebook Pages, including publishing posts and stories, retrieving Page insights, managing comments and conversations, and configuring Page metadata. Authe
  name: Meta Graph API - Pages
  slug: graph-pages-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Comments API from Facebook Pages API — 1 operation(s) for comments.
  name: Facebook Pages API Comments API
  slug: facebook-pages-comments-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Conversations API from Facebook Pages API — 1 operation(s) for conversations.
  name: Facebook Pages API Conversations API
  slug: facebook-pages-conversations-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Feed API from Facebook Pages API — 1 operation(s) for feed.
  name: Facebook Pages API Feed API
  slug: facebook-pages-feed-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Insights API from Facebook Pages API — 1 operation(s) for insights.
  name: Facebook Pages API Insights API
  slug: facebook-pages-insights-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Me API from Facebook Pages API — 1 operation(s) for me.
  name: Facebook Pages API Me API
  slug: facebook-pages-me-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Meta Graph API Pages API from Facebook Pages API — 2 operation(s) for meta graph api pages.
  name: Facebook Pages API Meta Graph API Pages API
  slug: facebook-pages-meta-graph-api-pages-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Photos API from Facebook Pages API — 1 operation(s) for photos.
  name: Facebook Pages API Photos API
  slug: facebook-pages-photos-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Posts API from Facebook Pages API — 1 operation(s) for posts.
  name: Facebook Pages API Posts API
  slug: facebook-pages-posts-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Settings API from Facebook Pages API — 1 operation(s) for settings.
  name: Facebook Pages API Settings API
  slug: facebook-pages-settings-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Subscribed Apps API from Facebook Pages API — 1 operation(s) for subscribed apps.
  name: Facebook Pages API Subscribed Apps API
  slug: facebook-pages-subscribed-apps-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Tagged API from Facebook Pages API — 1 operation(s) for tagged.
  name: Facebook Pages API Tagged API
  slug: facebook-pages-tagged-api
artifact_total: 34
collections:
- collection_type: open
  name: Meta Graph API - Pages Comments API
  slug: open-facebook-pages-comments-api
- collection_type: open
  name: Meta Graph API - Pages Comments Conversations API
  slug: open-facebook-pages-conversations-api
- collection_type: open
  name: Meta Graph API - Pages Comments Feed API
  slug: open-facebook-pages-feed-api
- collection_type: open
  name: Meta Graph API - Pages Comments Insights API
  slug: open-facebook-pages-insights-api
- collection_type: open
  name: Meta Graph API - Pages Comments Me API
  slug: open-facebook-pages-me-api
- collection_type: open
  name: Meta Graph API - Pages Comments Meta Graph API Pages API
  slug: open-facebook-pages-meta-graph-api-pages-api
- collection_type: open
  name: Meta Graph API - Pages Comments Photos API
  slug: open-facebook-pages-photos-api
- collection_type: open
  name: Meta Graph API - Pages Comments Posts API
  slug: open-facebook-pages-posts-api
- collection_type: open
  name: Meta Graph API - Pages Comments Settings API
  slug: open-facebook-pages-settings-api
- collection_type: open
  name: Meta Graph API - Pages Comments Subscribed Apps API
  slug: open-facebook-pages-subscribed-apps-api
- collection_type: open
  name: Meta Graph API - Pages Comments Tagged API
  slug: open-facebook-pages-tagged-api
- collection_type: open
  name: Meta Graph API - Pages
  slug: open-facebook-pages
common:
- group: build
  href: https://artifacts.apis.io/facebook-pages/packages/facebook-pages-packages.yml
  title: ''
  type: SDKs
  url: packages/facebook-pages-packages.yml
- group: build
  href: https://artifacts.apis.io/facebook-pages/packages/facebook-pages-packages.yml
  title: ''
  type: Packages
  url: packages/facebook-pages-packages.yml
- group: design
  href: https://artifacts.apis.io/facebook-pages/rules/facebook-pages-rules.yml
  title: ''
  type: Spectral
  url: rules/facebook-pages-rules.yml
- group: design
  href: https://artifacts.apis.io/facebook-pages/json-ld/facebook-pages-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/facebook-pages-context.jsonld
- group: design
  href: https://artifacts.apis.io/facebook-pages/vocabulary/facebook-pages-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/facebook-pages-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/facebook-pages/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/facebook-pages/data-model/facebook-pages-data-model.yml
  title: ''
  type: DataModel
  url: data-model/facebook-pages-data-model.yml
- group: design
  href: https://artifacts.apis.io/facebook-pages/conformance/facebook-pages-conformance.yml
  title: ''
  type: Conformance
  url: conformance/facebook-pages-conformance.yml
- group: other
  href: https://artifacts.apis.io/facebook-pages/hosts/facebook-pages-hosts.yml
  title: ''
  type: Hosts
  url: hosts/facebook-pages-hosts.yml
- group: build
  href: https://artifacts.apis.io/facebook-pages/integrations/facebook-pages-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/facebook-pages-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/facebook-pages/capabilities/facebook-pages-capability-edges.yml
  title: Facebook Pages API Business Capability Map
  type: CapabilityMap
  url: capabilities/facebook-pages-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/facebook-pages/agentic-access/facebook-pages-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/facebook-pages-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/facebook-pages/authentication/facebook-pages-authentication.yml
  title: ''
  type: Authentication
  url: authentication/facebook-pages-authentication.yml
- group: auth
  href: https://artifacts.apis.io/facebook-pages/scopes/facebook-pages-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/facebook-pages-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://developers.facebook.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.facebook.com/docs/pages-api
- group: commercial
  title: ''
  type: Pricing
  url: https://developers.facebook.com/docs/graph-api/overview/rate-limiting
- group: start
  title: ''
  type: Signup
  url: https://developers.facebook.com/async/registration
- group: other
  title: ''
  type: App Dashboard
  url: https://developers.facebook.com/apps
- group: operate
  title: ''
  type: Support
  url: https://developers.facebook.com/support
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.facebook.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://developers.facebook.com/blog/
created: '2026-05-11'
description: The Facebook Pages API is part of the Meta Graph API and allows applications to manage Facebook Pages, including posting content, reading insights, moderating comments, managing tabs and settings, and receiving real-time webhook updates for Page events. Access is granted via OAuth 2.0 Page access tokens with permission scopes such as pages_manage_posts, pages_read_engagement, and pages_messaging.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/facebook-pages.png
json_schemas:
- name: GraphCollection
  property_count: 2
  slug: facebook-pages-graph-collection
- name: Page
  property_count: 6
  slug: facebook-pages-page
jsonld:
- class_count: 2
  name: Facebook Pages Context
  property_count: 8
  slug: facebook-pages-context
layout: provider
modified: '2026-05-11'
name: Facebook Pages API
nav: Providers
network: true
overview: 'Facebook Pages API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Comments API, Conversations API, Feed API, and 9 more. Tagged areas include Social Media, Facebook, Meta Graph API, Pages, and Content Publishing.


  The Facebook Pages API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Facebook Pages API''s developer surface includes authentication, documentation, pricing, signup flow, support, engineering blog, and 16 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Facebook Pages API API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: facebook-pages-rules
scopes:
- name: Facebook Pages API Scopes
  scope_count: 7
  slug: facebook-pages-scopes
  summary_line: 7 scopes · authorizationCode
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 15.1
      score: 20.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.52
  coverage:
    artifact_dirs: 25
    catalog_earned: 53.2
    catalog_earned_first_party: 0.0
    catalog_gap: 61.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 53.5
    developer_ergonomics: 36.6
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 35.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/facebook-pages/facebook-pages-2026-06-20T181006.png
security:
- kind: authentication
  name: Facebook Pages API Authentication
  slug: facebook-pages-authentication
  summary_line: oauth2 · 1 scheme
skill_count: 3
skills:
- name: facebook-pages-feed-manage
  slug: facebook-pages-feed-manage
  url: https://artifacts.apis.io/facebook-pages/skills/facebook-pages-feed-manage.md
- name: facebook-pages-manage-page
  slug: facebook-pages-manage-page
  url: https://artifacts.apis.io/facebook-pages/skills/facebook-pages-manage-page.md
- name: facebook-pages-manage-subscribed-apps
  slug: facebook-pages-manage-subscribed-apps
  url: https://artifacts.apis.io/facebook-pages/skills/facebook-pages-manage-subscribed-apps.md
slug: facebook-pages
tags:
- Social Media
- Facebook
- Meta Graph API
- Pages
- Content Publishing
- Social Insights
website: https://developers.facebook.com
---
