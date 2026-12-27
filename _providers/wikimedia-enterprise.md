---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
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
  score: 34.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 1
  name: Wikimedia Enterprise Agentic Access
  operation_count: 79
  slug: wikimedia-enterprise-agentic-access
  summary_line: 79 operations · 7 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Public, read-only remote MCP server (Streamable HTTP, no authentication) that searches the Wikimedia Enterprise guides and OpenAPI definition; tools search, fetch, list_endpoints and get_endpoint. Lis
  name: Wikimedia Enterprise Docs MCP Server
  slug: docs-mcp
- baseURL: https://api.enterprise.wikimedia.com
  baseurl_source: declared
  description: On-demand article lookup.
  name: Wikimedia Enterprise Articles API
  slug: wikimedia-enterprise-articles-api
- baseURL: https://api.enterprise.wikimedia.com
  baseurl_source: declared
  description: Login, token refresh/revoke, and password management. Tokens are JWTs.
  name: Wikimedia Enterprise Authentication API
  slug: wikimedia-enterprise-authentication-api
- baseURL: https://api.enterprise.wikimedia.com
  baseurl_source: declared
  description: Hourly batch files of project updates (Realtime Batch).
  name: Wikimedia Enterprise Batches API
  slug: wikimedia-enterprise-batches-api
- baseURL: https://api.enterprise.wikimedia.com
  baseurl_source: declared
  description: Project code metadata.
  name: Wikimedia Enterprise Codes API
  slug: wikimedia-enterprise-codes-api
- baseURL: https://api.enterprise.wikimedia.com
  baseurl_source: declared
  description: Language metadata.
  name: Wikimedia Enterprise Languages API
  slug: wikimedia-enterprise-languages-api
- baseURL: https://api.enterprise.wikimedia.com
  baseurl_source: declared
  description: Namespace metadata.
  name: Wikimedia Enterprise Namespaces API
  slug: wikimedia-enterprise-namespaces-api
- baseURL: https://api.enterprise.wikimedia.com
  baseurl_source: declared
  description: Project metadata.
  name: Wikimedia Enterprise Projects API
  slug: wikimedia-enterprise-projects-api
- baseURL: https://api.enterprise.wikimedia.com
  baseurl_source: declared
  description: Streaming article updates over SSE / NDJSON.
  name: Wikimedia Enterprise Realtime Articles API
  slug: wikimedia-enterprise-realtime-articles-api
- baseURL: https://api.enterprise.wikimedia.com
  baseurl_source: declared
  description: Streaming Wikidata updates over SSE / NDJSON (Beta).
  name: Wikimedia Enterprise Realtime Wikidata API
  slug: wikimedia-enterprise-realtime-wikidata-api
- baseURL: https://api.enterprise.wikimedia.com
  baseurl_source: declared
  description: Bulk project snapshots (compressed NDJSON) and chunked downloads.
  name: Wikimedia Enterprise Snapshots API
  slug: wikimedia-enterprise-snapshots-api
- baseURL: https://api.enterprise.wikimedia.com
  baseurl_source: declared
  description: On-demand Structured Contents article lookup (Beta).
  name: Wikimedia Enterprise Structured Contents API
  slug: wikimedia-enterprise-structured-contents-api
- baseURL: https://api.enterprise.wikimedia.com
  baseurl_source: declared
  description: Structured Contents snapshots (Beta).
  name: Wikimedia Enterprise Structured Snapshots API
  slug: wikimedia-enterprise-structured-snapshots-api
- baseURL: https://api.enterprise.wikimedia.com
  baseurl_source: declared
  description: On-demand Wikidata item, property, and label lookup (Beta).
  name: Wikimedia Enterprise Wikidata API
  slug: wikimedia-enterprise-wikidata-api
- baseURL: https://api.enterprise.wikimedia.com
  baseurl_source: declared
  description: Hourly batch files of Wikidata item and property updates (Realtime Batch, Beta).
  name: Wikimedia Enterprise Wikidata Batches API
  slug: wikimedia-enterprise-wikidata-batches-api
- baseURL: https://api.enterprise.wikimedia.com
  baseurl_source: declared
  description: Wikidata snapshots (items and properties) and chunked downloads (Beta).
  name: Wikimedia Enterprise Wikidata Snapshots API
  slug: wikimedia-enterprise-wikidata-snapshots-api
artifact_total: 33
common:
- group: other
  href: https://artifacts.apis.io/wikimedia-enterprise/capabilities/wikimedia-enterprise-capability-edges.yml
  title: Wikimedia Enterprise Business Capability Map
  type: CapabilityMap
  url: capabilities/wikimedia-enterprise-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/wikimedia-enterprise/agentic-access/wikimedia-enterprise-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wikimedia-enterprise-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/wikimedia-enterprise/rate-limits/wikimedia-enterprise-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wikimedia-enterprise-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wikimedia-enterprise/plans/wikimedia-enterprise-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wikimedia-enterprise-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/wikimedia-enterprise/rules/wikimedia-enterprise-rules.yml
  title: ''
  type: Spectral
  url: rules/wikimedia-enterprise-rules.yml
- group: design
  href: https://artifacts.apis.io/wikimedia-enterprise/json-ld/wikimedia-enterprise-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wikimedia-enterprise-context.jsonld
- group: design
  href: https://artifacts.apis.io/wikimedia-enterprise/vocabulary/wikimedia-enterprise-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wikimedia-enterprise-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/wikimedia-enterprise/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wikimedia-enterprise/data-model/wikimedia-enterprise-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wikimedia-enterprise-data-model.yml
- group: operate
  href: https://artifacts.apis.io/wikimedia-enterprise/changelog/wikimedia-enterprise-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/wikimedia-enterprise-changelog.yml
- group: design
  href: https://artifacts.apis.io/wikimedia-enterprise/conventions/wikimedia-enterprise-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wikimedia-enterprise-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://www.mediawiki.org/wiki/Reporting_security_bugs
- group: design
  href: https://artifacts.apis.io/wikimedia-enterprise/lifecycle/wikimedia-enterprise-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wikimedia-enterprise-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wikimedia-enterprise/errors/wikimedia-enterprise-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wikimedia-enterprise-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wikimedia-enterprise/conformance/wikimedia-enterprise-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wikimedia-enterprise-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wikimedia-enterprise/llms/wikimedia-enterprise-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wikimedia-enterprise-llms.txt
- group: build
  href: https://artifacts.apis.io/wikimedia-enterprise/mcp/wikimedia-enterprise-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/wikimedia-enterprise-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/wikimedia-enterprise/mcp/wikimedia-enterprise-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wikimedia-enterprise-mcp.yml
- group: auth
  href: https://artifacts.apis.io/wikimedia-enterprise/well-known/wikimedia-enterprise-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wikimedia-enterprise-security.txt
- group: agent
  href: https://artifacts.apis.io/wikimedia-enterprise/well-known/wikimedia-enterprise-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wikimedia-enterprise-well-known.yml
- group: other
  href: https://artifacts.apis.io/wikimedia-enterprise/hosts/wikimedia-enterprise-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wikimedia-enterprise-hosts.yml
- group: other
  href: https://artifacts.apis.io/wikimedia-enterprise/vendors/wikimedia-enterprise-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wikimedia-enterprise-vendors.yml
- group: build
  href: https://artifacts.apis.io/wikimedia-enterprise/packages/wikimedia-enterprise-packages.yml
  title: ''
  type: SDKs
  url: packages/wikimedia-enterprise-packages.yml
- group: build
  href: https://artifacts.apis.io/wikimedia-enterprise/packages/wikimedia-enterprise-packages.yml
  title: ''
  type: Packages
  url: packages/wikimedia-enterprise-packages.yml
- group: auth
  href: https://artifacts.apis.io/wikimedia-enterprise/security/wikimedia-enterprise-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wikimedia-enterprise-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wikimedia-enterprise/security/wikimedia-enterprise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wikimedia-enterprise-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wikimedia-enterprise/authentication/wikimedia-enterprise-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wikimedia-enterprise-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://enterprise.wikimedia.com/
- group: docs
  title: ''
  type: Documentation
  url: https://enterprise.wikimedia.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://enterprise.wikimedia.com/docs/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://enterprise.wikimedia.com/docs/
- group: auth
  title: ''
  type: Authentication
  url: https://enterprise.wikimedia.com/docs/authentication/
- group: commercial
  title: ''
  type: Pricing
  url: https://enterprise.wikimedia.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.enterprise.wikimedia.com/signup/
- group: operate
  title: ''
  type: Support
  url: https://helpcenter.enterprise.wikimedia.com/
- group: operate
  title: ''
  type: Contact
  url: https://enterprise.wikimedia.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://enterprise.wikimedia.com/blog/
- group: company
  title: ''
  type: BlogFeed
  url: https://enterprise.wikimedia.com/blog/rss.xml
- group: operate
  title: ''
  type: ChangeLog
  url: https://enterprise.wikimedia.com/docs/changelog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wikimedia-enterprise
- group: commercial
  title: ''
  type: TermsOfService
  url: https://enterprise.wikimedia.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://enterprise.wikimedia.com/privacy/
- group: company
  title: ''
  type: About
  url: https://enterprise.wikimedia.com/about/
- group: commercial
  title: CC-BY-SA-4.0
  type: License
  url: https://creativecommons.org/licenses/by-sa/4.0/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/wikimedia-enterprise/agent-skills
created: '2026-11-19'
description: Wikimedia Enterprise is the commercial API service of the Wikimedia Foundation, delivering Wikipedia, Wikidata and every other Wikimedia project as enterprise-grade, machine-readable data. Its authenticated APIs - Snapshot (bulk compressed NDJSON dumps), On-demand (single-article lookup), Realtime (SSE/NDJSON streaming and hourly batches), Structured Contents (Beta) and Metadata - share one OpenAPI 3.1 definition, a JWT login flow and a free account tier. Content is licensed CC-BY-SA-4.0. This profile covers ONLY the Enterprise APIs; the Foundation's public APIs remain on the wikimedia provider.
image: https://enterprise.wikimedia.com/_astro/social-default.d0U8cLPp.png
json_schemas:
- name: article
  property_count: 24
  slug: wikimedia-enterprise-article
- name: batch
  property_count: 8
  slug: wikimedia-enterprise-batch
- name: RealtimeArticle
  property_count: 24
  slug: wikimedia-enterprise-realtime-article
- name: snapshot
  property_count: 9
  slug: wikimedia-enterprise-snapshot
- name: structured_content
  property_count: 20
  slug: wikimedia-enterprise-structured-content
- name: wikidata_article
  property_count: 16
  slug: wikimedia-enterprise-wikidata-article
jsonld:
- class_count: 41
  name: Wikimedia Enterprise Context
  property_count: 95
  slug: wikimedia-enterprise-context
layout: provider
mcp_servers:
- description: Remote MCP server at enterprise.wikimedia.com; 4 tools listed.
  name: Wikimedia Enterprise docs MCP server
  slug: wikimedia-enterprise-docs-mcp-server
modified: '2026-11-19'
name: Wikimedia Enterprise
nav: Providers
network: true
overview: 'Wikimedia Enterprise publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Articles API, Authentication API, Batches API, and 13 more. Tagged areas include Company, Wikipedia, wikidata, Open Knowledge, and Datasets.


  The Wikimedia Enterprise catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Wikimedia Enterprise''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 38 more developer resources.'
plans:
- name: Wikimedia Enterprise Plans Pricing
  plan_count: 2
  slug: wikimedia-enterprise-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 3
  name: Wikimedia Enterprise Rate Limits
  slug: wikimedia-enterprise-rate-limits
rules:
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: Wikimedia Enterprise API Rules
  rule_count: 74
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 12
  slug: wikimedia-enterprise-rules
score:
  band: strong
  composite: 58.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.15
  coverage:
    artifact_dirs: 29
    catalog_earned: 79.2
    catalog_earned_first_party: 20.0
    catalog_gap: 35.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 74.1
    developer_ergonomics: 55.2
    discoverability: 85.0
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Wikimedia Enterprise Authentication
  slug: wikimedia-enterprise-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Wikimedia Enterprise Domain Security
  slug: wikimedia-enterprise-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Wikimedia Enterprise Vulnerability Disclosure
  slug: wikimedia-enterprise-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: download-project-snapshot
  slug: wikimedia-enterprise-download-snapshot
  url: https://artifacts.apis.io/wikimedia-enterprise/skills/wikimedia-enterprise-download-snapshot.md
- name: lookup-article
  slug: wikimedia-enterprise-lookup-article
  url: https://artifacts.apis.io/wikimedia-enterprise/skills/wikimedia-enterprise-lookup-article.md
slug: wikimedia-enterprise
tags:
- Company
- Wikipedia
- wikidata
- Open Knowledge
- Datasets
- Content
- Knowledge Graph
- Streaming
- AI Training Data
website: https://enterprise.wikimedia.com/
---
