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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: SourceForge Agentic Access
  operation_count: 28
  slug: sourceforge-agentic-access
  summary_line: 28 operations · 12 acting
api_count: 1
apis:
- baseURL: https://sourceforge.net
  baseurl_source: spec
  description: Administrative operations including exports, tool installation, and webhooks
  name: SourceForge Admin API
  slug: sourceforge-admin-api
- baseURL: https://sourceforge.net
  baseurl_source: spec
  description: Project blog post management
  name: SourceForge Blog API
  slug: sourceforge-blog-api
- baseURL: https://sourceforge.net
  baseurl_source: spec
  description: Forum and discussion thread management
  name: SourceForge Discussion API
  slug: sourceforge-discussion-api
- baseURL: https://sourceforge.net
  baseurl_source: spec
  description: Project creation, retrieval, and permission management
  name: SourceForge Projects API
  slug: sourceforge-projects-api
- baseURL: https://sourceforge.net
  baseurl_source: spec
  description: Issue and ticket tracking
  name: SourceForge Tracker API
  slug: sourceforge-tracker-api
- baseURL: https://sourceforge.net
  baseurl_source: spec
  description: User profile and authentication
  name: SourceForge Users API
  slug: sourceforge-users-api
- baseURL: https://sourceforge.net
  baseurl_source: spec
  description: Project wiki page management
  name: SourceForge Wikis API
  slug: sourceforge-wikis-api
artifact_total: 37
collections:
- collection_type: postman
  name: SourceForge Allura Admin API
  slug: postman-sourceforge-admin-api
- collection_type: postman
  name: SourceForge Allura Admin Blog API
  slug: postman-sourceforge-blog-api
- collection_type: postman
  name: SourceForge Allura Admin Discussion API
  slug: postman-sourceforge-discussion-api
- collection_type: postman
  name: SourceForge Allura Admin Projects API
  slug: postman-sourceforge-projects-api
- collection_type: postman
  name: SourceForge Allura Admin Tracker API
  slug: postman-sourceforge-tracker-api
- collection_type: postman
  name: SourceForge Allura Admin Users API
  slug: postman-sourceforge-users-api
- collection_type: postman
  name: SourceForge Allura Admin Wikis API
  slug: postman-sourceforge-wikis-api
- collection_type: open
  name: SourceForge Allura Admin API
  slug: open-sourceforge-admin-api
- collection_type: open
  name: SourceForge Allura API
  slug: open-sourceforge-allura
- collection_type: open
  name: SourceForge Allura Admin Blog API
  slug: open-sourceforge-blog-api
- collection_type: open
  name: SourceForge Allura Admin Discussion API
  slug: open-sourceforge-discussion-api
- collection_type: open
  name: SourceForge Allura Admin Projects API
  slug: open-sourceforge-projects-api
- collection_type: open
  name: SourceForge Allura Admin Tracker API
  slug: open-sourceforge-tracker-api
- collection_type: open
  name: SourceForge Allura Admin Users API
  slug: open-sourceforge-users-api
- collection_type: open
  name: SourceForge Allura Admin Wikis API
  slug: open-sourceforge-wikis-api
common:
- group: commercial
  href: https://artifacts.apis.io/sourceforge/plans/sourceforge-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sourceforge-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sourceforge/rate-limits/sourceforge-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sourceforge-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sourceforge/finops/sourceforge-finops.yml
  title: ''
  type: FinOps
  url: finops/sourceforge-finops.yml
- group: other
  href: https://artifacts.apis.io/sourceforge/capabilities/sourceforge-capability-edges.yml
  title: SourceForge Business Capability Map
  type: CapabilityMap
  url: capabilities/sourceforge-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/sourceforge/overview
- group: agent
  href: https://artifacts.apis.io/sourceforge/agentic-access/sourceforge-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sourceforge-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sourceforge/security/sourceforge-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sourceforge-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sourceforge/security/sourceforge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sourceforge-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sourceforge/authentication/sourceforge-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sourceforge-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sourceforge-net
- group: start
  title: ''
  type: Portal
  url: https://sourceforge.net/p/forge/documentation/API/
- group: docs
  title: ''
  type: Documentation
  url: https://sourceforge.net/p/forge/documentation/
- group: company
  title: ''
  type: Website
  url: https://sourceforge.net/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/apache/allura
- group: docs
  title: ''
  type: API Documentation
  url: https://sourceforge.net/api-docs/
- group: start
  title: ''
  type: OAuth Portal
  url: https://sourceforge.net/auth/oauth/
- group: docs
  title: ''
  type: Webhooks Documentation
  url: https://forge-allura.apache.org/p/allura/wiki/Webhooks/
- group: operate
  title: ''
  type: Support
  url: https://sourceforge.net/p/forge/site-support/
- group: company
  title: ''
  type: Blog
  url: https://sourceforge.net/blog/
- group: operate
  title: ''
  type: StatusPage
  url: https://sourceforge.net/p/forge/site-support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sourceforge.net/p/forge/documentation/Terms%20of%20Use/
- group: agent
  title: ''
  type: LlmsText
  url: https://sourceforge.net/llms.txt
created: '2026-03-16'
description: SourceForge is a web-based platform for hosting, managing, and distributing open source software projects. Built on the Apache Allura platform, SourceForge provides project management tools including wiki, issue tracking, discussion forums, blogs, file releases, code repositories (Git, SVN, Mercurial), and a REST API for programmatic access to all project resources.
examples:
- key_count: 2
  name: SourceForge List Tickets Example
  slug: sourceforge-list-tickets-example
finops:
- has_sources: false
  method: generated
  name: SourceForge Finops
  primary_unit: request
  service_category: API
  slug: sourceforge-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sourceforge.png
json_schemas:
- name: SourceForge Project
  property_count: 6
  slug: sourceforge-project
- name: SourceForge Ticket
  property_count: 9
  slug: sourceforge-ticket
json_structures:
- name: SourceForge Ticket Structure
  property_count: 0
  slug: sourceforge-ticket-structure
jsonld:
- class_count: 6
  name: Sourceforge Context
  property_count: 12
  slug: sourceforge-context
layout: provider
mcp_servers:
- description: Remote MCP server at sourceforge.net over HTTP.
  name: SourceForge MCP Server
  slug: sourceforge
modified: '2026-05-19'
name: SourceForge
nav: Providers
network: true
overview: 'SourceForge publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Admin API, Blog API, Discussion API, and 4 more. Tagged areas include Open Source, Developer Tools, Project Management, Code Hosting, and Collaboration.


  The SourceForge catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  SourceForge''s developer surface includes authentication, developer portal, documentation, support, engineering blog, and 17 more developer resources.'
plans:
- name: SourceForge Plans Pricing
  plan_count: 3
  slug: sourceforge-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: SourceForge Rate Limits
  slug: sourceforge-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SourceForge — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: sourceforge-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: SourceForge API Rules
  rule_count: 12
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 7
  slug: sourceforge-rules
score:
  band: developing
  composite: 42.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 38.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.06
  coverage:
    artifact_dirs: 27
    catalog_earned: 53.5
    catalog_earned_first_party: 0.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 62.7
    developer_ergonomics: 45.3
    discoverability: 66.7
    operational_transparency: 35.7
  previous_composite: 42.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/sourceforge/sourceforge-2026-06-20T194221.png
security:
- kind: authentication
  name: SourceForge Authentication
  slug: sourceforge-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: SourceForge Domain Security
  slug: sourceforge-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SourceForge Vulnerability Disclosure
  slug: sourceforge-vulnerability-disclosure
  summary_line: no policy recorded
slug: sourceforge
tags:
- Open Source
- Developer Tools
- Project Management
- Code Hosting
- Collaboration
website: https://sourceforge.net/
---
