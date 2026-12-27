---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: uploads.sh Agentic Access
  operation_count: 44
  slug: uploads-sh-agentic-access
  summary_line: 44 operations · 20 acting
api_count: 1
apis:
- baseURL: https://api.uploads.sh
  baseurl_source: declared
  description: Upload files, read and update their metadata, and find them again.
  name: uploads.sh Files API
  slug: uploads-sh-files-api
- baseURL: https://api.uploads.sh
  baseurl_source: declared
  description: An ordered set of media behind one public link, linkable to a pull request or issue.
  name: uploads.sh Galleries API
  slug: uploads-sh-galleries-api
- baseURL: https://api.uploads.sh
  baseurl_source: declared
  description: Pull requests, repositories and the managed PR comment.
  name: uploads.sh GitHub API
  slug: uploads-sh-github-api
- baseURL: https://api.uploads.sh
  baseurl_source: declared
  description: A live, newest-first page of files for one repo or pull request. The API calls a live link a feed.
  name: uploads.sh Live links API
  slug: uploads-sh-live-links-api
- baseURL: https://api.uploads.sh
  baseurl_source: declared
  description: Advanced workspace operations that can scan or delete stored objects.
  name: uploads.sh Maintenance API
  slug: uploads-sh-maintenance-api
- baseURL: https://api.uploads.sh
  baseurl_source: declared
  description: Read public files, galleries and live links without a token.
  name: uploads.sh Public API
  slug: uploads-sh-public-api
- baseURL: https://api.uploads.sh
  baseurl_source: declared
  description: Files held for review because they may contain a secret or sensitive content.
  name: uploads.sh Review API
  slug: uploads-sh-review-api
- baseURL: https://api.uploads.sh
  baseurl_source: declared
  description: Usage counters, limits, and plan for a workspace.
  name: uploads.sh Usage API
  slug: uploads-sh-usage-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/uploads-sh/agentic-access/uploads-sh-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/uploads-sh-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/uploads-sh/plans/uploads-sh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uploads-sh-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/uploads-sh/rules/uploads-sh-rules.yml
  title: ''
  type: Spectral
  url: rules/uploads-sh-rules.yml
- group: design
  href: https://artifacts.apis.io/uploads-sh/json-ld/uploads-sh-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/uploads-sh-context.jsonld
- group: design
  href: https://artifacts.apis.io/uploads-sh/vocabulary/uploads-sh-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/uploads-sh-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/uploads-sh/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/uploads-sh/data-model/uploads-sh-data-model.yml
  title: ''
  type: DataModel
  url: data-model/uploads-sh-data-model.yml
- group: design
  href: https://artifacts.apis.io/uploads-sh/conventions/uploads-sh-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/uploads-sh-conventions.yml
- group: design
  href: https://artifacts.apis.io/uploads-sh/conventions/uploads-sh-conventions.yml
  title: ''
  type: Conventions
  url: conventions/uploads-sh-conventions.yml
- group: auth
  href: https://artifacts.apis.io/uploads-sh/authentication/uploads-sh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uploads-sh-authentication.yml
- group: design
  href: https://artifacts.apis.io/uploads-sh/errors/uploads-sh-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/uploads-sh-problem-types.yml
- group: design
  href: https://artifacts.apis.io/uploads-sh/conformance/uploads-sh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uploads-sh-conformance.yml
- group: agent
  href: https://artifacts.apis.io/uploads-sh/llms/uploads-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uploads-sh-llms.txt
- group: agent
  href: https://artifacts.apis.io/uploads-sh/mcp/uploads-sh-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/uploads-sh-mcp.yml
- group: agent
  href: https://artifacts.apis.io/uploads-sh/well-known/uploads-sh-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uploads-sh-well-known.yml
- group: other
  href: https://artifacts.apis.io/uploads-sh/hosts/uploads-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/uploads-sh-hosts.yml
- group: other
  href: https://artifacts.apis.io/uploads-sh/vendors/uploads-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/uploads-sh-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://uploads.sh/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.uploads.sh</code
- group: docs
  title: ''
  type: APIReference
  url: https://uploads.sh/docs/api/reference
- group: auth
  href: https://artifacts.apis.io/uploads-sh/scopes/uploads-sh-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/uploads-sh-scopes.yml
- group: auth
  href: https://artifacts.apis.io/uploads-sh/security/uploads-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uploads-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://uploads.sh/
- group: docs
  title: ''
  type: Documentation
  url: https://uploads.sh/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://uploads.sh/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://uploads.sh/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uploads.sh/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.uploads.sh/
created: '2026-11-27'
description: Uploads.sh provides a tool for coding agents to capture, host, and attach screenshots, recordings, and reports directly within pull requests and CI workflows. It offers a CLI and a GitHub App integration, enabling agents like Claude Code, Codex, and others to automatically upload visual artifacts without needing traditional GitHub attachment APIs. The service supports custom buckets, redaction of sensitive data, and seamless promotion of screenshots in PR comments, enhancing code review transparency and automation.
image: https://uploads.sh/og/home.png
json_schemas:
- name: GalleryItem
  property_count: 17
  slug: uploads-sh-gallery-item
- name: PublicFeedItemPage
  property_count: 7
  slug: uploads-sh-public-feed-item-page
- name: PublicFeed
  property_count: 11
  slug: uploads-sh-public-feed
- name: PublicFile
  property_count: 14
  slug: uploads-sh-public-file
- name: ScopeFiles
  property_count: 7
  slug: uploads-sh-scope-files
- name: Usage
  property_count: 16
  slug: uploads-sh-usage
jsonld:
- class_count: 36
  name: Uploads Sh Context
  property_count: 103
  slug: uploads-sh-context
layout: provider
mcp_servers:
- description: Remote MCP server at agents.uploads.sh requiring OAuth.
  name: uploads.sh MCP Server
  slug: uploads-sh-mcp-yml
modified: '2026-11-27'
name: uploads.sh
nav: Providers
network: true
overview: 'uploads.sh publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Files API, Galleries API, GitHub API, and 5 more. Tagged areas include Company, Developer Tools, CI, Automation, and Screenshots.


  The uploads.sh catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  uploads.sh''s developer surface includes authentication, changelog, API reference, documentation, pricing, and 23 more developer resources.'
plans:
- name: uploads.sh Plans Pricing
  plan_count: 4
  slug: uploads-sh-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: uploads.sh API Rules
  rule_count: 67
  severity_counts:
    error: 60
    hint: 0
    info: 3
    warn: 4
  slug: uploads-sh-rules
scopes:
- name: uploads.sh Scopes
  scope_count: 3
  slug: uploads-sh-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: developing
  composite: 50.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.59
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 72.1
    developer_ergonomics: 34.3
    discoverability: 85.0
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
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
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: uploads.sh Authentication
  slug: uploads-sh-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: uploads.sh Domain Security
  slug: uploads-sh-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 4
skills:
- name: uploads-sh-create-gallery-with-items
  slug: uploads-sh-create-gallery-with-items
  url: https://artifacts.apis.io/uploads-sh/skills/uploads-sh-create-gallery-with-items.md
- name: uploads-sh-manage-live-links
  slug: uploads-sh-manage-live-links
  url: https://artifacts.apis.io/uploads-sh/skills/uploads-sh-manage-live-links.md
- name: uploads-sh-review-file
  slug: uploads-sh-review-file
  url: https://artifacts.apis.io/uploads-sh/skills/uploads-sh-review-file.md
- name: uploads-sh-upload-file
  slug: uploads-sh-upload-file
  url: https://artifacts.apis.io/uploads-sh/skills/uploads-sh-upload-file.md
slug: uploads-sh
tags:
- Company
- Developer Tools
- CI
- Automation
- Screenshots
website: https://uploads.sh/
---
