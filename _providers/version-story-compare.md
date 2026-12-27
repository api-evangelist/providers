---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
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
    cli: na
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
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Version Story Agentic Access
  operation_count: 30
  slug: version-story-compare-agentic-access
  summary_line: 30 operations · 18 acting
api_count: 2
apis:
- description: Hosted remote MCP server that puts Version Story document comparison, edits as tracked changes, merges and version histories inside Claude, ChatGPT and Grok. Connected by URL with OAuth sign-in to a V
  name: Version Story MCP Connector
  slug: version-story-mcp-connector
- baseURL: https://api.versionstory.com
  baseurl_source: declared
  description: The Api Keys API from Version Story, for api keys.
  name: Version Story Api Keys API
  slug: version-story-compare-api-keys-api
- baseURL: https://api.versionstory.com
  baseurl_source: declared
  description: The Compare API from Version Story, for compare.
  name: Version Story Compare API
  slug: version-story-compare-compare-api
- baseURL: https://api.versionstory.com
  baseurl_source: declared
  description: The Create API from Version Story, for create.
  name: Version Story Create API
  slug: version-story-compare-create-api
- baseURL: https://api.versionstory.com
  baseurl_source: declared
  description: The documents API from Version Story, for documents.
  name: Version Story Documents API
  slug: version-story-compare-documents-api
- baseURL: https://api.versionstory.com
  baseurl_source: declared
  description: The Edit API from Version Story, for edit.
  name: Version Story Edit API
  slug: version-story-compare-edit-api
- baseURL: https://api.versionstory.com
  baseurl_source: declared
  description: The Files API from Version Story, for files.
  name: Version Story Files API
  slug: version-story-compare-files-api
- baseURL: https://api.versionstory.com
  baseurl_source: declared
  description: The Health API from Version Story, for health.
  name: Version Story Health API
  slug: version-story-compare-health-api
- baseURL: https://api.versionstory.com
  baseurl_source: declared
  description: The Merge API from Version Story, for merge.
  name: Version Story Merge API
  slug: version-story-compare-merge-api
- baseURL: https://api.versionstory.com
  baseurl_source: declared
  description: The Reference API from Version Story, for reference.
  name: Version Story Reference API
  slug: version-story-compare-reference-api
artifact_total: 30
common:
- group: agent
  href: https://artifacts.apis.io/version-story-compare/mcp/version-story-compare-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/version-story-compare-mcp.yml
- group: agent
  href: https://artifacts.apis.io/version-story-compare/agentic-access/version-story-compare-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/version-story-compare-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/version-story-compare/rate-limits/version-story-compare-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/version-story-compare-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/version-story-compare/rules/version-story-compare-rules.yml
  title: ''
  type: Spectral
  url: rules/version-story-compare-rules.yml
- group: design
  href: https://artifacts.apis.io/version-story-compare/json-ld/version-story-compare-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/version-story-compare-context.jsonld
- group: design
  href: https://artifacts.apis.io/version-story-compare/vocabulary/version-story-compare-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/version-story-compare-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/version-story-compare/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/version-story-compare/data-model/version-story-compare-data-model.yml
  title: ''
  type: DataModel
  url: data-model/version-story-compare-data-model.yml
- group: design
  href: https://artifacts.apis.io/version-story-compare/conventions/version-story-compare-conventions.yml
  title: ''
  type: Conventions
  url: conventions/version-story-compare-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.versionstory.com/security
- group: operate
  href: https://artifacts.apis.io/version-story-compare/lifecycle/version-story-compare-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/version-story-compare-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/version-story-compare/lifecycle/version-story-compare-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/version-story-compare-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/version-story-compare/errors/version-story-compare-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/version-story-compare-problem-types.yml
- group: design
  href: https://artifacts.apis.io/version-story-compare/conformance/version-story-compare-conformance.yml
  title: ''
  type: Conformance
  url: conformance/version-story-compare-conformance.yml
- group: other
  href: https://artifacts.apis.io/version-story-compare/overlays/version-story-compare-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/version-story-compare-public-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/version-story-compare/llms/version-story-compare-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/version-story-compare-llms.txt
- group: auth
  href: https://artifacts.apis.io/version-story-compare/well-known/version-story-compare-versionstory-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/version-story-compare-versionstory-security.txt
- group: auth
  href: https://artifacts.apis.io/version-story-compare/well-known/version-story-compare-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/version-story-compare-security.txt
- group: agent
  href: https://artifacts.apis.io/version-story-compare/well-known/version-story-compare-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/version-story-compare-well-known.yml
- group: other
  href: https://artifacts.apis.io/version-story-compare/hosts/version-story-compare-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/version-story-compare-hosts.yml
- group: build
  href: https://artifacts.apis.io/version-story-compare/integrations/version-story-compare-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/version-story-compare-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/version-story-compare/vendors/version-story-compare-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/version-story-compare-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.versionstory.com/security
- group: auth
  href: https://artifacts.apis.io/version-story-compare/authentication/version-story-compare-authentication.yml
  title: ''
  type: Authentication
  url: authentication/version-story-compare-authentication.yml
- group: auth
  href: https://artifacts.apis.io/version-story-compare/security/version-story-compare-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/version-story-compare-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/version-story-compare/security/version-story-compare-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/version-story-compare-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/version-story-compare/security/version-story-compare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/version-story-compare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://versionstory.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.versionstory.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.versionstory.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.versionstory.com/developers/rest/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.versionstory.com/developers/quickstart
- group: operate
  title: ''
  type: Support
  url: https://www.versionstory.com/resources/help
- group: company
  title: ''
  type: Blog
  url: https://www.versionstory.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/VersionStory
- group: start
  title: ''
  type: SignUp
  url: https://app.versionstory.com/register
- group: start
  title: ''
  type: Login
  url: https://app.versionstory.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.versionstory.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.versionstory.com/legal/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/version-story
- group: operate
  title: ''
  type: Contact
  url: https://www.versionstory.com/resources/demo
- group: other
  title: ''
  type: DataResidency
  url: https://www.versionstory.com/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.versionstory.com/legal/privacy
created: '2026-12-24'
description: Version Story is a deterministic document comparison and redlining company for legal teams. It compares two versions of a Word or PDF document and produces an exact redline - Word tracked changes, PDF, interactive HTML, Markdown or JSON - and exposes that engine as a REST API at api.versionstory.com (compare, selective compare, merge parallel revisions, apply edit sets, create Word documents, and keep version histories as Documents) and as a hosted, OAuth-protected MCP connector for Claude, ChatGPT and Grok. Backed by Y Combinator.
image: https://www.versionstory.com/apple-icon.png?apple-icon.1210fygbn_gdg.png
json_schemas:
- name: Body_create_document_file_v1_create_post
  property_count: 9
  slug: version-story-compare-body-create-document-file-v1-create-post
- name: Body_create_edit_v1_edit_post
  property_count: 16
  slug: version-story-compare-body-create-edit-v1-edit-post
- name: CreateRequest
  property_count: 7
  slug: version-story-compare-create-request
- name: EditRequest
  property_count: 14
  slug: version-story-compare-edit-request
- name: FileReadResponse
  property_count: 13
  slug: version-story-compare-file-read-response
- name: Version
  property_count: 11
  slug: version-story-compare-version
jsonld:
- class_count: 120
  name: Version Story Compare Context
  property_count: 235
  slug: version-story-compare-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp-compare.versionstory.com requiring OAuth.
  name: Version Story MCP Connector
  slug: version-story-mcp-connector
modified: '2026-12-24'
name: Version Story
nav: Providers
network: true
overview: 'Version Story publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Api Keys API, Compare API, Create API, and 7 more. Tagged areas include Company, Document-Comparison, Redlining, Legal Tech, and Microsoft Word.


  The Version Story catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Version Story''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, signup flow, and 36 more developer resources.'
plans:
- name: Version Story Plans Pricing
  plan_count: 0
  slug: version-story-compare-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 8
  name: Version Story Rate Limits
  slug: version-story-compare-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Version Story API Rules
  rule_count: 54
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 15
  slug: version-story-compare-rules
score:
  band: strong
  composite: 60.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.35
      facet: regulatory
      mean: 15.1
      score: 44.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.36
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 77.9
    developer_ergonomics: 57.6
    discoverability: 85.0
    operational_transparency: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Version Story Authentication
  slug: version-story-compare-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Version Story Domain Security
  slug: version-story-compare-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Version Story Vulnerability Disclosure
  slug: version-story-compare-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Version Story Trust Center
  slug: version-story-compare-trust-center
  summary_line: SOC 2
skill_count: 4
skills:
- name: compare-documents
  slug: version-story-compare-compare-documents
  url: https://artifacts.apis.io/version-story-compare/skills/version-story-compare-compare-documents.md
- name: document-version-history
  slug: version-story-compare-document-version-history
  url: https://artifacts.apis.io/version-story-compare/skills/version-story-compare-document-version-history.md
- name: edit-document
  slug: version-story-compare-edit-document
  url: https://artifacts.apis.io/version-story-compare/skills/version-story-compare-edit-document.md
- name: merge-revisions
  slug: version-story-compare-merge-revisions
  url: https://artifacts.apis.io/version-story-compare/skills/version-story-compare-merge-revisions.md
slug: version-story-compare
tags:
- Company
- Document-Comparison
- Redlining
- Legal Tech
- Microsoft Word
- PDF
- Version Control
- MCP
website: https://versionstory.com/
---
