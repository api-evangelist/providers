---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - finops
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: templated
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Drupal Agentic Access
  operation_count: 33
  slug: drupal-agentic-access
  summary_line: 33 operations · 17 acting
api_count: 2
apis:
- description: The read-only REST API the Drupal Association operates on drupal.org itself, exposing Drupal.org’s own nodes, users, comments and taxonomy terms as JSON or XML. This is the only Drupal API served from
  name: Drupal.org REST API
  slug: drupalorg-api
- description: The Drupal GraphQL module is a contributed module that enables developers to craft and expose a GraphQL schema for Drupal 10 and 11, allowing client applications to query Drupal content and entities u
  name: Drupal GraphQL API
  slug: graphql
- baseURL: https://example.com
  baseurl_source: declared
  description: Comment resources for reading and managing comments attached to content entities in Drupal.
  name: drupal Comments API
  phrasing_intents:
  - id: getComment
    intent: Get a comment by ID
    question: How do I read a single comment by its numeric ID?
  - id: updateComment
    intent: Edit an existing comment
    question: How do I edit a comment I already posted?
  - id: deleteComment
    intent: Delete a comment by ID
    question: How do I permanently delete a comment?
  - id: createComment
    intent: Post a comment on an entity
    question: How do I post a comment on a node or other entity?
  phrasing_ops: 4
  slug: drupal-comments-api
- baseURL: https://example.com
  baseurl_source: declared
  description: JSON:API endpoints for file entities and file upload operations.
  name: drupal Files API
  phrasing_intents:
  - id: listFiles
    intent: List uploaded files
    question: Which files have been uploaded to my Drupal site?
  - id: getFile
    intent: Get a file by UUID
    question: How do I fetch a file's metadata using its UUID?
  - id: deleteFile
    intent: Delete a file by UUID
    question: Can I permanently delete a file from storage using its UUID?
  - id: getFileById
    intent: Get a Drupal file entity by ID
    question: How do I get metadata about a file I uploaded to Drupal?
  - id: deleteFileById
    intent: Delete a file entity permanently
    question: Can I permanently remove a file entity from the file system?
  phrasing_ops: 5
  slug: drupal-files-api
- baseURL: https://example.com
  baseurl_source: declared
  description: JSON:API endpoints for article content nodes. The bundle slug varies by Drupal installation; article is shown as an example bundle name.
  name: drupal Node Articles API
  phrasing_intents:
  - id: listNodeArticles
    intent: List articles
    question: How do I list all articles on my Drupal site?
  - id: createNodeArticle
    intent: Create an article
    question: How do I publish a new article through the JSON:API?
  - id: getNodeArticle
    intent: Get an article
    question: How do I fetch one article by its UUID?
  - id: updateNodeArticle
    intent: Update an article
    question: How do I edit an existing article's title or body?
  - id: deleteNodeArticle
    intent: Delete an article
    question: How do I permanently remove an article?
  phrasing_ops: 5
  slug: drupal-node-articles-api
- baseURL: https://example.com
  baseurl_source: declared
  description: JSON:API endpoints for basic page content nodes. The bundle slug varies by Drupal installation.
  name: drupal Node Pages API
  phrasing_intents:
  - id: listNodePages
    intent: List basic page nodes
    question: Which basic pages are published on my site?
  - id: getNodePage
    intent: Get a basic page node
    question: How do I fetch one basic page by its UUID?
  phrasing_ops: 2
  slug: drupal-node-pages-api
- baseURL: https://example.com
  baseurl_source: declared
  description: Content node resources representing structured content items of any type (article, page, etc.) stored in Drupal's content management system.
  name: drupal Nodes API
  phrasing_intents:
  - id: getNode
    intent: Get a content node
    question: How do I fetch a Drupal article or page by its ID?
  - id: updateNode
    intent: Update a content node
    question: How do I edit an existing article's body or title?
  - id: deleteNode
    intent: Delete a content node
    question: How do I permanently remove a Drupal article?
  - id: createNode
    intent: Create a content node
    question: How do I add a new article or page to Drupal?
  phrasing_ops: 4
  slug: drupal-nodes-api
- baseURL: https://example.com
  baseurl_source: declared
  description: JSON:API endpoints for taxonomy term entities across all configured vocabularies.
  name: drupal Taxonomy Terms API
  phrasing_intents:
  - id: listTaxonomyTerms
    intent: List terms in a vocabulary
    question: How do I list all tags in a vocabulary?
  - id: getTaxonomyTerm
    intent: Get a taxonomy term by UUID
    question: How do I fetch a taxonomy term when I have its UUID?
  - id: getTaxonomyTermById
    intent: Get a taxonomy term by numeric ID
    question: How do I fetch a taxonomy term when I only have its numeric ID?
  - id: updateTaxonomyTerm
    intent: Update a taxonomy term
    question: How do I rename an existing taxonomy term?
  - id: deleteTaxonomyTerm
    intent: Delete a taxonomy term
    question: How do I permanently remove a taxonomy term?
  - id: createTaxonomyTerm
    intent: Create a taxonomy term
    question: How do I add a new tag to a vocabulary?
  phrasing_ops: 6
  slug: drupal-taxonomy-terms-api
- baseURL: https://example.com
  baseurl_source: declared
  description: Taxonomy vocabulary resources representing the container configurations that organize sets of taxonomy terms.
  name: drupal Taxonomy Vocabularies API
  phrasing_intents:
  - id: getTaxonomyVocabulary
    intent: Get a taxonomy vocabulary
    question: How do I look up a taxonomy vocabulary by its machine name?
  phrasing_ops: 1
  slug: drupal-taxonomy-vocabularies-api
- baseURL: https://example.com
  baseurl_source: declared
  description: JSON:API endpoints for Drupal user entities. Config entities are read-only via JSON:API and require authentication.
  name: drupal Users API
  phrasing_intents:
  - id: listUsers
    intent: List users
    question: Who are the users in my Drupal site?
  - id: getUser
    intent: Get a user by UUID
    question: How do I look up a user when I only have their UUID?
  - id: updateUser
    intent: Update a user by UUID
    question: How do I change a user's email address using their UUID?
  - id: getUserById
    intent: Retrieve a user by numeric ID
    question: How do I look up a Drupal user account from its numeric ID?
  - id: patchUserById
    intent: Update a user by numeric ID
    question: How do I deactivate a user account by its numeric ID?
  - id: deleteUser
    intent: Delete a user by numeric ID
    question: How do I permanently remove a user account?
  phrasing_ops: 6
  slug: drupal-users-api
artifact_total: 38
collections:
- collection_type: open
  name: 'Drupal JSON: Comments API'
  slug: open-drupal-comments-api
- collection_type: open
  name: 'Drupal JSON: Comments Files API'
  slug: open-drupal-files-api
- collection_type: open
  name: Drupal JSON:API
  slug: open-drupal-jsonapi
- collection_type: open
  name: 'Drupal JSON: Comments Node Articles API'
  slug: open-drupal-node-articles-api
- collection_type: open
  name: 'Drupal JSON: Comments Node Pages API'
  slug: open-drupal-node-pages-api
- collection_type: open
  name: 'Drupal JSON: Comments Nodes API'
  slug: open-drupal-nodes-api
- collection_type: open
  name: Drupal REST API
  slug: open-drupal-rest-api
- collection_type: open
  name: 'Drupal JSON: Comments Taxonomy Terms API'
  slug: open-drupal-taxonomy-terms-api
- collection_type: open
  name: 'Drupal JSON: Comments Taxonomy Vocabularies API'
  slug: open-drupal-taxonomy-vocabularies-api
- collection_type: open
  name: 'Drupal JSON: Comments Users API'
  slug: open-drupal-users-api
common:
- group: other
  href: https://artifacts.apis.io/drupal/capabilities/drupal-capability-edges.yml
  title: Drupal Business Capability Map
  type: CapabilityMap
  url: capabilities/drupal-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/drupal/plans/drupal-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/drupal-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.drupal.org/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.drupal.org/section-blog/2603760/feed
- group: company
  title: ''
  type: Website
  url: https://drupal.org
- group: agent
  href: https://artifacts.apis.io/drupal/agentic-access/drupal-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/drupal-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/drupal/security/drupal-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/drupal-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/drupal/security/drupal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/drupal-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/drupal/authentication/drupal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/drupal-authentication.yml
- group: auth
  href: https://artifacts.apis.io/drupal/scopes/drupal-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/drupal-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/drupal
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/drupal-project
- group: design
  href: https://artifacts.apis.io/drupal/json-ld/drupal-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/drupal-context.jsonld
- group: docs
  href: https://artifacts.apis.io/drupal/json-schema/drupal-node-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/drupal-node-schema.json
- group: company
  title: ''
  type: Blog
  url: https://www.drupal.org/planet/rss.xml
- group: docs
  title: ''
  type: Documentation
  url: https://www.drupal.org/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.drupal.org/docs/develop
- group: docs
  title: ''
  type: APIReference
  url: https://www.drupal.org/docs/develop/drupal-apis
- group: start
  title: ''
  type: GettingStarted
  url: https://www.drupal.org/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://www.drupal.org/community
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.drupal.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.drupal.org/privacy
- group: start
  title: ''
  type: SignUp
  url: https://www.drupal.org/user/register
- group: auth
  title: ''
  type: Security
  url: https://www.drupal.org/security
- group: build
  href: https://artifacts.apis.io/drupal/packages/drupal-packages.yml
  title: ''
  type: Packages
  url: packages/drupal-packages.yml
- group: build
  href: https://artifacts.apis.io/drupal/cli/drupal-cli.yml
  title: ''
  type: CLI
  url: cli/drupal-cli.yml
- group: agent
  href: https://artifacts.apis.io/drupal/mcp/drupal-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/drupal-mcp.yml
- group: build
  href: https://artifacts.apis.io/drupal/mcp/drupal-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/drupal-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/drupal/llms/drupal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/drupal-llms.txt
- group: design
  href: https://artifacts.apis.io/drupal/conformance/drupal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/drupal-conformance.yml
- group: design
  href: https://artifacts.apis.io/drupal/errors/drupal-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/drupal-problem-types.yml
- group: design
  href: https://artifacts.apis.io/drupal/lifecycle/drupal-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/drupal-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.drupal.org/about/core/policies/core-change-policies/drupal-deprecation-policy
- group: operate
  href: https://artifacts.apis.io/drupal/changelog/drupal-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/drupal-changelog.yml
- group: design
  href: https://artifacts.apis.io/drupal/conventions/drupal-conventions.yml
  title: ''
  type: Conventions
  url: conventions/drupal-conventions.yml
- group: design
  href: https://artifacts.apis.io/drupal/data-model/drupal-data-model.yml
  title: ''
  type: DataModel
  url: data-model/drupal-data-model.yml
- group: agent
  href: https://artifacts.apis.io/drupal/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/drupal/well-known/drupal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/drupal-well-known.yml
- group: operate
  href: https://artifacts.apis.io/drupal/rate-limits/drupal-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/drupal-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/drupal/rules/drupal-jsonschema-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/drupal-jsonschema-spectral-rules.yml
- group: commercial
  href: https://artifacts.apis.io/drupal/finops/drupal-finops.yml
  title: ''
  type: FinOps
  url: finops/drupal-finops.yml
- group: other
  href: https://artifacts.apis.io/drupal/overlays/drupal-node-articles-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/drupal-node-articles-api-overlay.yaml
- group: commercial
  title: GPL-2.0
  type: License
  url: https://www.drupal.org/about/licensing
created: '2026-05-04'
description: 'Drupal is an open-source content management system written in PHP, used to build websites, applications and digital experiences for individuals, organizations, governments and enterprises worldwide. It is self-hosted software rather than a hosted service: Drupal core ships a JSON:API v1.0 surface and a RESTful Web Services surface that run on the operator’s own domain, and contributed modules add GraphQL and an MCP server. The Drupal Association itself operates one public read-only API, the Drupal.org REST API at https://www.drupal.org/api-d7, alongside a machine-readable release-history feed and a Composer package repository.'
finops:
- has_sources: true
  method: searched
  name: Drupal Finops
  primary_unit: request
  service_category: API
  slug: drupal-finops
  template: false
graphqls:
- description: The Drupal GraphQL module is a contributed module that enables developers to craft and expose a GraphQL schema for Drupal 10 and 11, allowing client applications to query Drupal content and entities u
  name: drupal GraphQL API
  slug: drupal-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/drupal.png
json_schemas:
- name: Drupal JSON:API Resource
  property_count: 6
  slug: drupal-jsonapi-resource
- name: Drupal Node
  property_count: 22
  slug: drupal-node
jsonld:
- class_count: 0
  name: Drupal Context
  property_count: 8
  slug: drupal-context
layout: provider
mcp_servers:
- description: Drupal publishes a first-party contributed module, drupal/mcp_server, that turns an installed Drupal site into an MCP server. Because Drupal is self-hosted software the endpoint lives on the operator’
  name: Drupal MCP Server
  slug: drupal-mcp-server
modified: '2026-10-06'
name: Drupal
nav: Providers
network: true
overview: 'Drupal publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Comments API, Files API, Node Articles API, and 7 more. Tagged areas include Content Management, CMS, Open Source, JSON:API, and GraphQL.


  The Drupal catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Drupal''s developer surface includes engineering blog, authentication, documentation, API reference, getting-started guide, support, signup flow, and 36 more developer resources.'
plans:
- name: Drupal Plans Pricing
  plan_count: 0
  slug: drupal-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 2
  name: Drupal Rate Limits
  slug: drupal-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Drupal — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: drupal-jsonschema-spectral-rules
scopes:
- name: Drupal Scopes
  scope_count: 2
  slug: drupal-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: strong
  composite: 56.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.17
  coverage:
    artifact_dirs: 37
    catalog_earned: 61.7
    catalog_earned_first_party: 8.0
    catalog_gap: 53.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 14.4
    contract_quality: 69.0
    developer_ergonomics: 66.9
    discoverability: 68.3
    operational_transparency: 54.8
  previous_composite: 56.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/drupal/drupal-2026-06-20T180306.png
security:
- kind: authentication
  name: Drupal Authentication
  slug: drupal-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Drupal Domain Security
  slug: drupal-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Drupal Vulnerability Disclosure
  slug: drupal-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 4
skills:
- name: drupal-moderate-comments
  slug: drupal-moderate-comments
  url: https://artifacts.apis.io/drupal/skills/drupal-moderate-comments.md
- name: drupal-publish-article
  slug: drupal-publish-article
  url: https://artifacts.apis.io/drupal/skills/drupal-publish-article.md
- name: drupal-retire-content-safely
  slug: drupal-retire-content-safely
  url: https://artifacts.apis.io/drupal/skills/drupal-retire-content-safely.md
- name: drupal-tag-content
  slug: drupal-tag-content
  url: https://artifacts.apis.io/drupal/skills/drupal-tag-content.md
slug: drupal
tags:
- Content Management
- CMS
- Open Source
- JSON:API
- GraphQL
- Headless
- PHP
- Self-Hosted
- Publishing
- Digital Experience
- Headless CMS
website: https://drupal.org
---
