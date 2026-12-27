---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 0
  name: Revdoku Agentic Access
  operation_count: 54
  slug: revdoku-com-agentic-access
  summary_line: 54 operations · 26 acting
api_count: 1
apis:
- baseURL: https://api.revdoku.com
  baseurl_source: declared
  description: Connection status, granted accounts and limits.
  name: Revdoku Accounts API
  slug: revdoku-com-accounts-api
- baseURL: https://api.revdoku.com
  baseurl_source: declared
  description: Sign-in helpers for the CLI and AI agents. Backend applications use an API key from the dashboard.
  name: Revdoku Authentication API
  slug: revdoku-com-authentication-api
- baseURL: https://api.revdoku.com
  baseurl_source: declared
  description: Create, read, archive and delete buckets. A bucket is the project of one docs site (the dashboard calls it a site).
  name: Revdoku Buckets API
  slug: revdoku-com-buckets-api
- baseURL: https://api.revdoku.com
  baseurl_source: declared
  description: 'Ticket events of every channel: one signed webhook per bucket and live WebSocket subscriptions.'
  name: Revdoku Events API
  slug: revdoku-com-events-api
- baseURL: https://api.revdoku.com
  baseurl_source: declared
  description: 'Read the files that Revdoku copied from the bucket''s GitHub repository. Revdoku only reads a repository: change the files on GitHub.'
  name: Revdoku Files API
  slug: revdoku-com-files-api
- baseURL: https://api.revdoku.com
  baseurl_source: declared
  description: 'Connect a GitHub repository to a bucket: its files become a copy of one branch, and each push updates them.'
  name: Revdoku GitHub API
  slug: revdoku-com-github-api
- baseURL: https://api.revdoku.com
  baseurl_source: declared
  description: 'A bucket''s site: publish its files, preview them for 24 hours, or take the site down.'
  name: Revdoku Publications API
  slug: revdoku-com-publications-api
- baseURL: https://api.revdoku.com
  baseurl_source: declared
  description: 'Support tickets: each conversation that someone started with the bucket, by email or a message left on the docs site. Read them, reply to the requester, solve and label them. Page feedback comments sh'
  name: Revdoku Tickets API
  slug: revdoku-com-tickets-api
artifact_total: 27
asyncapis:
- description: ''
  name: Revdoku Com Webhooks
  slug: revdoku-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/revdoku-com/capabilities/revdoku-com-capability-edges.yml
  title: Revdoku Business Capability Map
  type: CapabilityMap
  url: capabilities/revdoku-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/revdoku-com/agentic-access/revdoku-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/revdoku-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/revdoku-com/rules/revdoku-com-rules.yml
  title: ''
  type: Spectral
  url: rules/revdoku-com-rules.yml
- group: design
  href: https://artifacts.apis.io/revdoku-com/json-ld/revdoku-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/revdoku-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/revdoku-com/vocabulary/revdoku-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/revdoku-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/revdoku-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/revdoku-com/asyncapi/revdoku-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/revdoku-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/revdoku-com/data-model/revdoku-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/revdoku-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/revdoku-com/cli/revdoku-com-cli.yml
  title: ''
  type: CLI
  url: cli/revdoku-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/revdoku-com/changelog/revdoku-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/revdoku-com-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://revdoku.com/security/
- group: auth
  href: https://artifacts.apis.io/revdoku-com/authentication/revdoku-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/revdoku-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/revdoku-com/errors/revdoku-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/revdoku-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/revdoku-com/conformance/revdoku-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/revdoku-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/revdoku-com/llms/revdoku-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/revdoku-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/revdoku-com/mcp/revdoku-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/revdoku-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/revdoku-com/well-known/revdoku-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/revdoku-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/revdoku-com/well-known/revdoku-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/revdoku-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/revdoku-com/hosts/revdoku-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/revdoku-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/revdoku-com/vendors/revdoku-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/revdoku-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://revdoku.com/terms
- group: operate
  title: ''
  type: Support
  url: https://revdoku.com/cases/category/support/
- group: auth
  title: ''
  type: Security
  url: https://revdoku.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://revdoku.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/revdoku
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.revdoku.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://revdoku.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.revdoku.com/quickstart/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.revdoku.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.revdoku.com/api-reference/
- group: auth
  href: https://artifacts.apis.io/revdoku-com/security/revdoku-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/revdoku-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/revdoku-com/security/revdoku-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/revdoku-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/revdoku-com/security/revdoku-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/revdoku-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://revdoku.com/
created: '2026-11-23'
description: Revdoku provides a docs portal platform that lets product teams publish API and product documentation with built‑in search, AI‑driven Ask‑AI, an interactive API console, and support ticketing. The site automatically generates an MCP server and llms.txt files for AI agents to consume. It supports custom domains, integrates with GitHub, and stores data on AWS in the United States.
image: https://revdoku.com/assets/social/revdoku-docs-og.png
json_schemas:
- name: AccountLimits
  property_count: 20
  slug: revdoku-com-account-limits
- name: BucketAnalytics
  property_count: 18
  slug: revdoku-com-bucket-analytics
- name: Bucket
  property_count: 20
  slug: revdoku-com-bucket
- name: GithubSync
  property_count: 21
  slug: revdoku-com-github-sync
- name: Publication
  property_count: 13
  slug: revdoku-com-publication
- name: Ticket
  property_count: 15
  slug: revdoku-com-ticket
jsonld:
- class_count: 67
  name: Revdoku Com Context
  property_count: 284
  slug: revdoku-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.revdoku.com requiring OAuth.
  name: Revdoku MCP Server
  slug: revdoku-com-mcp-yml
modified: '2026-11-23'
name: Revdoku
nav: Providers
network: true
overview: 'Revdoku publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Accounts API, Authentication API, Buckets API, and 5 more. Tagged areas include Documentation, Artificial Intelligence, API Portal, OpenAPI, and Developer Tools.


  The Revdoku catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Revdoku''s developer surface includes CLI, changelog, authentication, support, engineering blog, getting-started guide, documentation, and 27 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Revdoku API Rules
  rule_count: 58
  severity_counts:
    error: 49
    hint: 0
    info: 3
    warn: 6
  slug: revdoku-com-rules
score:
  band: strong
  composite: 57.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.55
      facet: regulatory
      mean: 15.1
      score: 32.1
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 51.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.37
  coverage:
    artifact_dirs: 26
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 73.5
    developer_ergonomics: 57.6
    discoverability: 85.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Revdoku Authentication
  slug: revdoku-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Revdoku Domain Security
  slug: revdoku-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Revdoku Vulnerability Disclosure
  slug: revdoku-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Revdoku Trust Center
  slug: revdoku-com-trust-center
  summary_line: HIPAA, GDPR
skill_count: 4
skills:
- name: revdoku-com-create-and-retrieve-account
  slug: revdoku-com-create-and-retrieve-account
  url: https://artifacts.apis.io/revdoku-com/skills/revdoku-com-create-and-retrieve-account.md
- name: revdoku-com-create-and-retrieve-bucket
  slug: revdoku-com-create-and-retrieve-bucket
  url: https://artifacts.apis.io/revdoku-com/skills/revdoku-com-create-and-retrieve-bucket.md
- name: revdoku-com-publish-site
  slug: revdoku-com-publish-site
  url: https://artifacts.apis.io/revdoku-com/skills/revdoku-com-publish-site.md
- name: revdoku-com-upload-file
  slug: revdoku-com-upload-file
  url: https://artifacts.apis.io/revdoku-com/skills/revdoku-com-upload-file.md
slug: revdoku-com
tags:
- Documentation
- Artificial Intelligence
- API Portal
- OpenAPI
- Developer Tools
website: https://revdoku.com/
---
