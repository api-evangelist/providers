---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 25.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://filetourl.org
  baseurl_source: declared
  description: 'FileToUrl.org API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: FileToUrl.org API
  slug: filetourl-org-api
artifact_total: 10
common:
- group: operate
  href: https://artifacts.apis.io/filetourl-org/rate-limits/filetourl-org-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/filetourl-org-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/filetourl-org/plans/filetourl-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/filetourl-org-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/filetourl-org/rules/filetourl-org-rules.yml
  title: ''
  type: Spectral
  url: rules/filetourl-org-rules.yml
- group: design
  href: https://artifacts.apis.io/filetourl-org/json-ld/filetourl-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/filetourl-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/filetourl-org/vocabulary/filetourl-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/filetourl-org-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/filetourl-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/filetourl-org/data-model/filetourl-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/filetourl-org-data-model.yml
- group: design
  href: https://artifacts.apis.io/filetourl-org/conventions/filetourl-org-conventions.yml
  title: ''
  type: Conventions
  url: conventions/filetourl-org-conventions.yml
- group: auth
  href: https://artifacts.apis.io/filetourl-org/authentication/filetourl-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/filetourl-org-authentication.yml
- group: design
  href: https://artifacts.apis.io/filetourl-org/errors/filetourl-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/filetourl-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/filetourl-org/conformance/filetourl-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/filetourl-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/filetourl-org/llms/filetourl-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/filetourl-org-llms.txt
- group: build
  href: https://artifacts.apis.io/filetourl-org/mcp/filetourl-org-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/filetourl-org-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/filetourl-org/mcp/filetourl-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/filetourl-org-mcp.yml
- group: other
  href: https://artifacts.apis.io/filetourl-org/hosts/filetourl-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/filetourl-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/filetourl-org/vendors/filetourl-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/filetourl-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/filetourl-org/security/filetourl-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/filetourl-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://filetourl.org/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://filetourl.org/developers
- group: docs
  title: ''
  type: APIReference
  url: https://filetourl.org/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://filetourl.org/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://filetourl.org/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://filetourl.org/terms
created: '2026-11-07'
description: FileToUrl.org is a file-hosting service operated by Vertuvel LLP (UK) that turns any uploaded file into a clean, shareable public URL. Free uploads support files up to 49MB with links that last 30 days, no account required; a Pro subscription (£24/yr) provides unlimited uploads and permanent links. The service handles PDFs, Word documents, spreadsheets, PowerPoint decks, images, video, ZIP archives and any other file type, and exposes a Developer API for programmatic uploads along with a Chrome extension.
image: https://filetourl.org/assets/og-default-qSPXxlM2.jpg
json_schemas:
- name: PostApiPublicV1UploadResponse
  property_count: 3
  slug: filetourl-org-post-api-public-v1-upload-response
jsonld:
- class_count: 1
  name: Filetourl Org Context
  property_count: 3
  slug: filetourl-org-context
layout: provider
mcp_servers:
- description: 'Official hosted MCP server for FileToUrl.org, exposing file-hosting operations (create_upload_url, confirm_upload, upload_file, get_file_status, start_upload, upload_chunk, finish_upload) that turn a '
  name: FileToUrl.org MCP Server
  slug: filetourl-org-mcp-server
modified: '2026-11-07'
name: FileToUrl.org
nav: Providers
network: true
overview: 'FileToUrl.org is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, File Sharing, File Hosting, File Conversion, and URL Shortening.


  The FileToUrl.org catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FileToUrl.org''s developer surface includes authentication, API reference, pricing, and 20 more developer resources.'
plans:
- name: FileToUrl.org Plans Pricing
  plan_count: 3
  slug: filetourl-org-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 2
  name: FileToUrl.org Rate Limits
  slug: filetourl-org-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: FileToUrl.org API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: filetourl-org-rules
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 27.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.75
  coverage:
    artifact_dirs: 23
    catalog_earned: 73.2
    catalog_earned_first_party: 20.0
    catalog_gap: 41.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 35.6
    contract_quality: 21.2
    developer_ergonomics: 13.4
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 26.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: FileToUrl.org Authentication
  slug: filetourl-org-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: FileToUrl.org Domain Security
  slug: filetourl-org-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: filetourl-org-upload-and-share
  slug: filetourl-org-upload-and-share
  url: https://artifacts.apis.io/filetourl-org/skills/filetourl-org-upload-and-share.md
slug: filetourl-org
tags:
- Company
- File Sharing
- File Hosting
- File Conversion
- URL Shortening
- Developer API
- Cloud Storage
- Document Sharing
website: https://filetourl.org/
---
