---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 35
  human_in_the_loop: 0
  name: Physna Agentic Access
  operation_count: 72
  slug: physna-agentic-access
  summary_line: 72 operations · 35 acting
api_count: 1
apis:
- baseURL: https://api.physna.com/v2
  baseurl_source: declared
  description: The Collections API from Physna — 13 operation(s) for collections.
  name: Physna Collections API
  slug: physna-collections-api
- baseURL: https://api.physna.com/v2
  baseurl_source: declared
  description: The Deprecated API from Physna — 8 operation(s) for deprecated.
  name: Physna Deprecated API
  slug: physna-deprecated-api
- baseURL: https://api.physna.com/v2
  baseurl_source: declared
  description: The Folders API from Physna — 3 operation(s) for folders.
  name: Physna Folders API
  slug: physna-folders-api
- baseURL: https://api.physna.com/v2
  baseurl_source: declared
  description: The Image Search API from Physna — 2 operation(s) for image search.
  name: Physna Image Search API
  slug: physna-image-search-api
- baseURL: https://api.physna.com/v2
  baseurl_source: declared
  description: The Metadata API from Physna — 6 operation(s) for metadata.
  name: Physna Metadata API
  slug: physna-metadata-api
- baseURL: https://api.physna.com/v2
  baseurl_source: declared
  description: The Models API from Physna — 16 operation(s) for models.
  name: Physna Models API
  slug: physna-models-api
- baseURL: https://api.physna.com/v2
  baseurl_source: declared
  description: The Users API from Physna — 4 operation(s) for users.
  name: Physna Users API
  slug: physna-users-api
- baseURL: https://api.physna.com/v2
  baseurl_source: declared
  description: The Client Credentials API from Physna — 2 operation(s) for client credentials.
  name: Physna Client Credentials API
  slug: physna-client-credentials-api
artifact_total: 24
collections:
- collection_type: open
  name: Physna Public ClientCredentials API
  slug: open-physna-clientcredentials-api
- collection_type: open
  name: Physna Public ClientCredentials Collections API
  slug: open-physna-collections-api
- collection_type: open
  name: Physna Public ClientCredentials Deprecated API
  slug: open-physna-deprecated-api
- collection_type: open
  name: Physna Public ClientCredentials Folders API
  slug: open-physna-folders-api
- collection_type: open
  name: Physna Public ClientCredentials Image Search API
  slug: open-physna-image-search-api
- collection_type: open
  name: Physna Public ClientCredentials Metadata API
  slug: open-physna-metadata-api
- collection_type: open
  name: Physna Public ClientCredentials Models API
  slug: open-physna-models-api
- collection_type: open
  name: Physna Public ClientCredentials Users API
  slug: open-physna-users-api
common:
- group: agent
  href: https://artifacts.apis.io/physna/mcp/physna-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/physna-mcp.yml
- group: agent
  href: https://artifacts.apis.io/physna/llms/physna-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/physna-llms.txt
- group: other
  href: https://artifacts.apis.io/physna/overlays/physna-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/physna-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/physna/conformance/physna-conformance.yml
  title: ''
  type: Conformance
  url: conformance/physna-conformance.yml
- group: design
  href: https://artifacts.apis.io/physna/errors/physna-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/physna-problem-types.yml
- group: design
  href: https://artifacts.apis.io/physna/lifecycle/physna-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/physna-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/physna/conventions/physna-conventions.yml
  title: ''
  type: Conventions
  url: conventions/physna-conventions.yml
- group: design
  href: https://artifacts.apis.io/physna/data-model/physna-data-model.yml
  title: ''
  type: DataModel
  url: data-model/physna-data-model.yml
- group: agent
  href: https://artifacts.apis.io/physna/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/physna/security/physna-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/physna-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/physna/agentic-access/physna-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/physna-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/physna/scopes/physna-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/physna-scopes.yml
- group: auth
  href: https://artifacts.apis.io/physna/authentication/physna-authentication.yml
  title: ''
  type: Authentication
  url: authentication/physna-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.physna.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://physna.github.io/public-api-guide/
- group: docs
  title: ''
  type: Documentation
  url: https://physna.github.io/public-api-guide/
- group: docs
  title: ''
  type: APIReference
  url: https://api.physna.com/v2/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://physna.github.io/public-api-guide/guides/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/physna
- group: company
  title: ''
  type: Blog
  url: https://physna.com/blog
- group: operate
  title: ''
  type: Support
  url: https://physna.com/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://physna.com/request-trial
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://physna.com/privacy-policy
- group: other
  href: https://artifacts.apis.io/physna/privacy/physna-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/physna-privacy-policy.yml
created: '2026-07-17'
description: Physna is a geometric search and 3D deep-learning platform that lets you search, compare, analyze, and organize 3D models and physical parts by their actual geometry rather than by filename or metadata. Its public REST API (v2, OpenAPI 3.0) exposes model ingestion and reprocessing, geometric search (part-to-part, part-in-part, part, scan, visual, and geo-related matches), image-based search, collections and folders, model/collection metadata and metadata keys, assembly-tree traversal, match reports, user management, and client-credential provisioning. The API is JSON over HTTPS, is authenticated with OAuth 2.0 through Physna's Okta authorization server, and is used to detect duplicate designs, discover alternative components, and organize design inventory across manufacturing, engineering, and AI training use cases.
image: https://physna.com/assets/vectors/logo-p.svg
layout: provider
modified: '2026-07-20'
name: Physna
nav: Providers
network: true
overview: 'Physna publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Collections API, Deprecated API, Folders API, and 5 more. Tagged areas include Company, Artificial Intelligence, 3D, Geometric Search, and Manufacturing.


  The Physna catalog on APIs.io includes 1 Spectral governance ruleset.


  Physna''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, support, signup flow, and 17 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Physna API Rules
  rule_count: 55
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 9
  slug: physna-rules
scopes:
- name: Physna Scopes
  scope_count: 6
  slug: physna-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: developing
  composite: 43.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 40.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.04
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 55.7
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 43.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/physna/physna-2026-09-02T151410.png
security:
- kind: authentication
  name: Physna Authentication
  slug: physna-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Physna Domain Security
  slug: physna-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Find 3D models from a 2D image
  slug: physna-image-to-3d-search
  url: https://artifacts.apis.io/physna/skills/physna-image-to-3d-search.md
- name: Ingest a 3D model and find geometric matches
  slug: physna-ingest-and-search
  url: https://artifacts.apis.io/physna/skills/physna-ingest-and-search.md
- name: Organize models into collections and search within them
  slug: physna-organize-collections
  url: https://artifacts.apis.io/physna/skills/physna-organize-collections.md
slug: physna
tags:
- Company
- Artificial Intelligence
- 3D
- Geometric Search
- Manufacturing
- Engineering
- Machine Learning
- Search
- Computer Vision
- Product Development
website: https://www.physna.com
---
