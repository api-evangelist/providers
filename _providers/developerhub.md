---
access_model:
  confidence: high
  label: Freemium · Self-serve signup · 14-day trial, no card
  onboarding: self-serve
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 62.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 1
  name: DeveloperHub Agentic Access
  operation_count: 25
  slug: developerhub-agentic-access
  summary_line: 25 operations · 11 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: DeveloperHub provides a hosted platform for creating developer documentation including API references auto-generated from OpenAPI specs, user guides with a WYSIWYG editor, versioned documentation, ful
  name: DeveloperHub Documentation Platform
  slug: platform
- baseURL: https://api.developerhub.io/api/v1
  baseurl_source: declared
  description: Lists the documentation sections inside a version of a DeveloperHub project — 1 operation.
  name: DeveloperHub Documentation API
  phrasing_intents:
  - id: list_documentation
    intent: List documentation sections in a version
    question: What documentation sections are in a version?
  phrasing_ops: 1
  slug: developerhub-documentation-api
- baseURL: https://api.developerhub.io/api/v1
  baseurl_source: declared
  description: Project-level operations — export, search, whole-project dump, audit log and users. Export and audit are enterprise-plan only — 5 operations.
  name: DeveloperHub Project API
  phrasing_intents:
  - id: export_project
    intent: Export a project as ZIP
    question: How do I download my documentation as a ZIP of Markdoc or Markdown files?
  - id: search
    intent: Search project content
    question: How do I search through my documentation from my own website?
  - id: all_project
    intent: List all project resources
    question: What pages, documentation and versions does my project have?
  - id: get_audit_log
    intent: Get the project audit log
    question: Who changed what in my project and when?
  - id: get_users
    intent: List project users and roles
    question: Which users have access to my project and what roles do they hold?
  phrasing_ops: 5
  slug: developerhub-project-api
- baseURL: https://api.developerhub.io/api/v1
  baseurl_source: declared
  description: Grants, lists and revokes access for invited readers of a private documentation project, keyed on email address — 3 operations.
  name: DeveloperHub Reader Access API
  phrasing_intents:
  - id: get_reader_access
    intent: List invited readers
    question: Who has been invited to read my project?
  - id: create_reader_access
    intent: Invite a reader
    question: How do I invite a colleague to read my project?
  - id: revoke_reader_access
    intent: Revoke a reader's access
    question: How do I remove someone's reader access?
  phrasing_ops: 3
  slug: developerhub-reader-access-api
- baseURL: https://api.developerhub.io/api/v1
  baseurl_source: declared
  description: Creates and lists changelog posts from Markdoc content, with cursor pagination and named API-key permissions (changelog.edit, changelog.read) — 2 operations.
  name: DeveloperHub Changelog API
  phrasing_intents:
  - id: create_changelog_post
    intent: Write a changelog post
    question: How do I write a changelog post from Markdoc content?
  - id: list_changelog_posts
    intent: List a changelog's posts
    question: What's the latest changelog post for my product?
  phrasing_ops: 2
  slug: developerhub-changelog-api
- description: Two first-party remote MCP servers over Streamable HTTP. The reader server runs at the /mcp route of every customer docs site and exposes one read-only search tool anonymously; the editor server at ai
  name: DeveloperHub MCP Servers
  slug: developerhub-mcp
- baseURL: https://api.developerhub.io/api/v1
  baseurl_source: declared
  description: Operations for creating, reading, updating, publishing, and deleting pages.
  name: DeveloperHub Page API
  phrasing_intents:
  - id: get_page
    intent: Get a page by slug
    question: How do I read a documentation page when I only know its slug?
  - id: read_page
    intent: Read a page by ID
    question: Can I read a page's draft content using its page ID?
  - id: update_page
    intent: Update a page's title, slug or draft
    question: How do I change the title or slug of an existing page?
  - id: delete_page
    intent: Delete a page
    question: How do I delete a page so it's removed from the navigation?
  - id: create_page
    intent: Create a page in a documentation
    question: How do I add a new page to a documentation with draft content?
  - id: publish_page
    intent: Publish a page's draft
    question: How do I publish a page so its draft content goes live?
  phrasing_ops: 6
  slug: developerhub-page-api
- baseURL: https://api.developerhub.io/api/v1
  baseurl_source: declared
  description: Operations for adding, reading, and publishing API reference specifications.
  name: DeveloperHub Reference API
  phrasing_intents:
  - id: add_reference
    intent: Add or update an API reference
    question: How do I add a new API reference to a version?
  - id: read_reference_definition
    intent: Download an API reference
    question: How do I download the raw OpenAPI spec of an API reference?
  - id: publish_reference
    intent: Publish an API reference draft
    question: How do I publish the draft of an API reference?
  phrasing_ops: 3
  slug: developerhub-reference-api
- baseURL: https://api.developerhub.io/api/v1
  baseurl_source: declared
  description: Operations for listing, updating, cloning, and reporting on project versions.
  name: DeveloperHub Version API
  phrasing_intents:
  - id: list_versions
    intent: List all project versions
    question: Which versions of our documentation project exist?
  - id: update_version
    intent: Publish or unpublish a version
    question: How do I publish a version so readers can see it?
  - id: clone_version
    intent: Clone a version
    question: How do I copy an existing version to a new one?
  - id: get_version_report
    intent: Report every page in a version
    question: Who created each page in a version, and when?
  - id: get_version_broken_links
    intent: Report broken links in a version
    question: What broken or risky links are in a version?
  phrasing_ops: 5
  slug: developerhub-version-api
artifact_total: 32
collections:
- collection_type: open
  name: DeveloperHub.io Documentation API
  slug: open-developerhub-documentation-api
- collection_type: open
  name: DeveloperHub.io Documentation Pages API
  slug: open-developerhub-pages-api
- collection_type: open
  name: DeveloperHub.io Documentation Project API
  slug: open-developerhub-project-api
- collection_type: open
  name: DeveloperHub.io Documentation Reader Access API
  slug: open-developerhub-reader-access-api
- collection_type: open
  name: DeveloperHub.io Documentation References API
  slug: open-developerhub-references-api
- collection_type: open
  name: DeveloperHub.io Documentation Versions API
  slug: open-developerhub-versions-api
- collection_type: open
  name: DeveloperHub.io API
  slug: open-developerhub
common:
- group: other
  href: https://artifacts.apis.io/developerhub/capabilities/developerhub-capability-edges.yml
  title: DeveloperHub Business Capability Map
  type: CapabilityMap
  url: capabilities/developerhub-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/developerhub/vendor-facets/developerhub-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/developerhub-vendor-facets.yml
- group: other
  href: https://artifacts.apis.io/developerhub/overlays/developerhub-pages-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/developerhub-pages-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/developerhub/overlays/developerhub-references-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/developerhub-references-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/developerhub/overlays/developerhub-versions-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/developerhub-versions-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/developerhub/agentic-access/developerhub-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/developerhub-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/developerhub/security/developerhub-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/developerhub-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/developerhub/security/developerhub-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/developerhub-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/developerhub/security/developerhub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/developerhub-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/developerhub/authentication/developerhub-authentication.yml
  title: ''
  type: Authentication
  url: authentication/developerhub-authentication.yml
- group: auth
  href: https://artifacts.apis.io/developerhub/scopes/developerhub-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/developerhub-scopes.yml
- group: agent
  href: https://artifacts.apis.io/developerhub/mcp/developerhub-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/developerhub-mcp.yml
- group: build
  href: https://artifacts.apis.io/developerhub/mcp/developerhub-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/developerhub-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/developerhub/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/developerhub/packages/developerhub-packages.yml
  title: ''
  type: Packages
  url: packages/developerhub-packages.yml
- group: agent
  href: https://artifacts.apis.io/developerhub/well-known/developerhub-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/developerhub-well-known.yml
- group: design
  href: https://artifacts.apis.io/developerhub/conventions/developerhub-conventions.yml
  title: ''
  type: Conventions
  url: conventions/developerhub-conventions.yml
- group: design
  href: https://artifacts.apis.io/developerhub/conventions/developerhub-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/developerhub-conventions.yml
- group: design
  href: https://artifacts.apis.io/developerhub/errors/developerhub-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/developerhub-problem-types.yml
- group: design
  href: https://artifacts.apis.io/developerhub/conformance/developerhub-conformance.yml
  title: ''
  type: Conformance
  url: conformance/developerhub-conformance.yml
- group: design
  href: https://artifacts.apis.io/developerhub/lifecycle/developerhub-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/developerhub-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/developerhub/changelog/developerhub-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/developerhub-changelog.yml
- group: design
  href: https://artifacts.apis.io/developerhub/data-model/developerhub-data-model.yml
  title: ''
  type: DataModel
  url: data-model/developerhub-data-model.yml
- group: start
  href: https://artifacts.apis.io/developerhub/sandbox/developerhub-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/developerhub-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/developerhub/plans/developerhub-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/developerhub-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/developerhub/rate-limits/developerhub-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/developerhub-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/developerhub/finops/developerhub-finops.yml
  title: ''
  type: FinOps
  url: finops/developerhub-finops.yml
- group: agent
  href: https://artifacts.apis.io/developerhub/llms/developerhub-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/developerhub-llms.txt
- group: operate
  title: ''
  type: StatusPage
  url: https://status.developerhub.io
- group: operate
  title: ''
  type: Roadmap
  url: https://docs.developerhub.io/support-center/upcoming-features
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/developerhub-io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/developer-hub
- group: company
  title: ''
  type: Website
  url: https://developerhub.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.developerhub.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.developerhub.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.developerhub.io/api/ref
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.developerhub.io/support-center/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://developerhub.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://developerhub.io/blog
- group: start
  title: ''
  type: Login
  url: https://app.developerhub.io
- group: start
  title: ''
  type: SignUp
  url: https://app.developerhub.io/signup
- group: operate
  title: ''
  type: Support
  url: https://docs.developerhub.io/support-center/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://talk.developerhub.io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://developerhub.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developerhub.io/terms
- group: commercial
  href: https://artifacts.apis.io/developerhub/terms/developerhub-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/developerhub-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/developerhub/privacy/developerhub-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/developerhub-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/developerhub/eligibility/developerhub-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/developerhub-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/developerhub/ai-preferences/developerhub-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/developerhub-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/developerhub/data-license/developerhub-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/developerhub-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/developerhub-io/dh-skills
created: '2026-03-25'
description: 'DeveloperHub is a hosted developer documentation platform that enables teams to create beautiful API references, user guides, and knowledge bases. It features auto-generated API documentation from OpenAPI specifications, built-in versioning, full-text search, custom domains, and a WYSIWYG editor. DeveloperHub provides a complete developer portal solution with support for multiple documentation projects, custom branding, and SEO optimization. The platform is itself programmable: a published OpenAPI 3.2 contract covers 25 operations for pages, versions, documentation sections, API references, reader access, project export and changelog posts, and two first-party remote MCP servers expose the same surface to agents — a read-only reader server on every customer''s docs site and an OAuth-protected editor server.'
finops:
- has_sources: true
  method: derived
  name: DeveloperHub Finops
  primary_unit: project
  service_category: ''
  slug: developerhub-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/developerhub.png
layout: provider
mcp_servers:
- description: DeveloperHub ships TWO first-party remote MCP servers over Streamable HTTP. The Reader MCP server runs on every customer's documentation site at the /mcp route of that site's docs URL and is read-only
  name: DeveloperHub MCP Server
  slug: developerhub-mcp-yml
modified: '2026-09-06'
name: DeveloperHub
nav: Providers
network: true
overview: 'DeveloperHub publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Documentation API, Project API, Reader Access API, and 6 more. Tagged areas include API Reference, Developer Portal, Documentation, Knowledge Base, and OpenAPI.


  The DeveloperHub catalog on APIs.io includes 1 Spectral governance ruleset.


  DeveloperHub''s developer surface includes authentication, changelog, sandbox, documentation, API reference, getting-started guide, pricing, and 44 more developer resources.'
plans:
- name: DeveloperHub Plans Pricing
  plan_count: 7
  slug: developerhub-plans-pricing
- name: DeveloperHub Price Estimates
  plan_count: 0
  slug: developerhub-price-estimates
random_paper: 5
rate_limits:
- limit_count: 25
  name: DeveloperHub Rate Limits
  slug: developerhub-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: DeveloperHub API Rules
  rule_count: 68
  severity_counts:
    error: 59
    hint: 0
    info: 3
    warn: 6
  slug: developerhub-rules
scopes:
- name: DeveloperHub Scopes
  scope_count: 1
  slug: developerhub-scopes
  summary_line: 1 scope
score:
  band: exemplar
  composite: 69.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 65.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.3
  coverage:
    artifact_dirs: 42
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 31.8
    contract_quality: 62.5
    developer_ergonomics: 69.1
    discoverability: 75.0
    operational_transparency: 76.2
  previous_composite: 69.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/developerhub/developerhub-2026-06-20T175947.png
security:
- kind: authentication
  name: DeveloperHub Authentication
  slug: developerhub-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: DeveloperHub Domain Security
  slug: developerhub-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: DeveloperHub Vulnerability Disclosure
  slug: developerhub-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 5
skills:
- name: organize-docs-repo
  slug: developerhub-organize-docs-repo
  url: https://artifacts.apis.io/developerhub/skills/developerhub-organize-docs-repo.md
- name: developerhub-publish-api-reference
  slug: developerhub-publish-api-reference
  url: https://artifacts.apis.io/developerhub/skills/developerhub-publish-api-reference.md
- name: developerhub-publish-documentation-page
  slug: developerhub-publish-documentation-page
  url: https://artifacts.apis.io/developerhub/skills/developerhub-publish-documentation-page.md
- name: developerhub-release-a-docs-version
  slug: developerhub-release-a-docs-version
  url: https://artifacts.apis.io/developerhub/skills/developerhub-release-a-docs-version.md
- name: write-markdoc
  slug: developerhub-write-markdoc
  url: https://artifacts.apis.io/developerhub/skills/developerhub-write-markdoc.md
slug: developerhub
tags:
- API Reference
- Developer Portal
- Documentation
- Knowledge Base
- OpenAPI
- Docs as Code
- MCP
- Agent Skills
website: https://developerhub.io
---
