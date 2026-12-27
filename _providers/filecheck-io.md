---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 45
  human_in_the_loop: 0
  name: Filecheck Agentic Access
  operation_count: 68
  slug: filecheck-io-agentic-access
  summary_line: 68 operations · 45 acting
api_count: 1
apis:
- description: Model Context Protocol server (filecheck-mcp, MIT) that lets ChatGPT, Claude, Cursor, Codex and other MCP clients check, fix, validate and optimize print files and set up workflows, rules, profiles, d
  name: Filecheck MCP Server
  slug: filecheck-mcp
- baseURL: https://api.filecheck.io
  baseurl_source: declared
  description: 'Connectors wire a product page to the Element: what the shopper chose (size, page count, sides, finishing) adjusts the rule''s size checks for that upload, and what FileCheck measured in the file (page'
  name: Filecheck Connectors API
  slug: filecheck-io-connectors-api
- baseURL: https://api.filecheck.io
  baseurl_source: declared
  description: 'Where finished files are delivered: SFTP and FTP hotfolders, S3 buckets, webhooks. Workflows list the destinations they deliver to. Secrets are write-only.'
  name: Filecheck Destinations API
  slug: filecheck-io-destinations-api
- baseURL: https://api.filecheck.io
  baseurl_source: declared
  description: Submit files for preflight, fixing, optimization, validation and previews, and read the results.
  name: Filecheck Jobs API
  slug: filecheck-io-jobs-api
- baseURL: https://api.filecheck.io
  baseurl_source: declared
  description: Saved optimize settings (compression, downsampling, colour conversion) that optimize steps can use.
  name: Filecheck Optimize presets API
  slug: filecheck-io-optimize-presets-api
- baseURL: https://api.filecheck.io
  baseurl_source: declared
  description: Attach jobs to commerce orders.
  name: Filecheck Orders API
  slug: filecheck-io-orders-api
- baseURL: https://api.filecheck.io
  baseurl_source: declared
  description: Which workflow each product in your store uses. The storefront Element opens the mapped workflow on the product page.
  name: Filecheck Products API
  slug: filecheck-io-products-api
- baseURL: https://api.filecheck.io
  baseurl_source: declared
  description: 'Preflight profiles: the checks run on a file (size, bleed, resolution, colour, fonts…) with their thresholds, severities and automatic fixes. PDF profiles check PDFs (and vector and office files once '
  name: Filecheck Profiles API
  slug: filecheck-io-profiles-api
- baseURL: https://api.filecheck.io
  baseurl_source: declared
  description: 'Upload rules: which files a product accepts (kinds, MIME types, how many), which preflight profile checks each kind, and what happens when a file fails. A workflow''s intake points at one rule.'
  name: Filecheck Rules API
  slug: filecheck-io-rules-api
- baseURL: https://api.filecheck.io
  baseurl_source: declared
  description: 'How the storefront Element appears on your product pages: where it mounts, the add-to-cart button it guards, display mode and theme.'
  name: Filecheck Settings API
  slug: filecheck-io-settings-api
- baseURL: https://api.filecheck.io
  baseurl_source: declared
  description: Presigned credentials to upload large files directly.
  name: Filecheck Uploads API
  slug: filecheck-io-uploads-api
- baseURL: https://api.filecheck.io
  baseurl_source: declared
  description: HTTP callbacks for job, proof, account and billing events, signed with X-FileCheck-Signature.
  name: Filecheck Webhooks API
  slug: filecheck-io-webhooks-api
- baseURL: https://api.filecheck.io
  baseurl_source: declared
  description: 'What happens to a customer''s files for a product: the intake rule that checks them on upload, the processing streams, proofing, merging and delivery. Products in your store map to a workflow.'
  name: Filecheck Workflows API
  slug: filecheck-io-workflows-api
artifact_total: 31
common:
- group: agent
  href: https://artifacts.apis.io/filecheck-io/agentic-access/filecheck-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/filecheck-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/filecheck-io/rate-limits/filecheck-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/filecheck-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/filecheck-io/plans/filecheck-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/filecheck-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/filecheck-io/rules/filecheck-io-rules.yml
  title: ''
  type: Spectral
  url: rules/filecheck-io-rules.yml
- group: design
  href: https://artifacts.apis.io/filecheck-io/json-ld/filecheck-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/filecheck-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/filecheck-io/vocabulary/filecheck-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/filecheck-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/filecheck-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/filecheck-io/data-model/filecheck-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/filecheck-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/filecheck-io/components/filecheck-io-components.yml
  title: ''
  type: Components
  url: components/filecheck-io-components.yml
- group: operate
  href: https://artifacts.apis.io/filecheck-io/changelog/filecheck-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/filecheck-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/filecheck-io/conventions/filecheck-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/filecheck-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/filecheck-io/sandbox/filecheck-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/filecheck-io-sandbox.yml
- group: design
  href: https://artifacts.apis.io/filecheck-io/lifecycle/filecheck-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/filecheck-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/filecheck-io/errors/filecheck-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/filecheck-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/filecheck-io/conformance/filecheck-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/filecheck-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/filecheck-io/overlays/filecheck-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/filecheck-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/filecheck-io/llms/filecheck-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/filecheck-io-llms.txt
- group: other
  href: https://artifacts.apis.io/filecheck-io/a2a/filecheck-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/filecheck-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/filecheck-io/mcp/filecheck-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/filecheck-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/filecheck-io/mcp/filecheck-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/filecheck-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/filecheck-io/well-known/filecheck-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/filecheck-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/filecheck-io/hosts/filecheck-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/filecheck-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/filecheck-io/integrations/filecheck-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/filecheck-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/filecheck-io/vendors/filecheck-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/filecheck-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/filecheck-io/packages/filecheck-io-packages.yml
  title: ''
  type: Packages
  url: packages/filecheck-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://filecheck.io/security
- group: auth
  href: https://artifacts.apis.io/filecheck-io/authentication/filecheck-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/filecheck-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/filecheck-io/security/filecheck-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/filecheck-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/filecheck-io/security/filecheck-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/filecheck-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://filecheck.io/
- group: docs
  title: ''
  type: Documentation
  url: https://filecheck.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://filecheck.io/docs/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://filecheck.io/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://filecheck.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://filecheck.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://filecheck.io/company/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://filecheck.io/company/privacy
- group: operate
  title: ''
  type: Support
  url: https://filecheck.io/contact
- group: start
  title: ''
  type: Login
  url: https://admin.filecheck.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PrintApp
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/PrintApp/filecheck-integrations
- group: build
  title: ''
  type: Integrations
  url: https://filecheck.io/integrations
- group: operate
  title: ''
  type: ChangeLog
  url: https://filecheck.io/docs/reference/changelog
- group: design
  title: ''
  type: Webhooks
  url: https://filecheck.io/docs/server/webhooks
- group: build
  title: ''
  type: SDKs
  url: https://filecheck.io/docs/integrations/libraries
- group: other
  title: ''
  type: Subprocessors
  url: https://filecheck.io/company/dpa
- group: other
  title: ''
  type: DataResidency
  url: https://filecheck.io/company/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://filecheck.io/company/dpa
created: '2026-12-25'
description: Filecheck is automatic print-file preflight software from Print.App for online print shops and developers. It checks, fixes and validates PDFs and images as customers upload them (bleed, colour, fonts, DPI, PDF/A and PDF/UA), renders soft proofs and 3D proofs, and delivers print-ready files to hotfolders, S3 or webhooks. It ships a REST API, an embeddable upload Element, server SDKs for Node.js and PHP, e-commerce plugins and an MCP server for AI agents.
image: https://filecheck.io/opengraph.png
json_schemas:
- name: Connector
  property_count: 6
  slug: filecheck-io-connector
- name: Destination
  property_count: 7
  slug: filecheck-io-destination
- name: POST /jobs/optimize
  property_count: 4
  slug: filecheck-io-jobs-optimize-post
- name: Optimize preset
  property_count: 15
  slug: filecheck-io-optimize-preset
- name: Profile
  property_count: 7
  slug: filecheck-io-profile
- name: Workflow
  property_count: 13
  slug: filecheck-io-workflow
jsonld:
- class_count: 38
  name: Filecheck Io Context
  property_count: 138
  slug: filecheck-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.filecheck.io requiring OAuth; 24 tools listed.
  name: Filecheck MCP Server
  slug: filecheck-mcp
modified: '2026-12-25'
name: Filecheck
nav: Providers
network: true
overview: 'Filecheck publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Connectors API, Destinations API, Jobs API, and 10 more. Tagged areas include Company, Printing, Preflight, PDF, and File Validation.


  The Filecheck catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Filecheck''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, and 41 more developer resources.'
plans:
- name: Filecheck Plans Pricing
  plan_count: 5
  slug: filecheck-io-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 1
  name: Filecheck Rate Limits
  slug: filecheck-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Filecheck API Rules
  rule_count: 57
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 10
  slug: filecheck-io-rules
score:
  band: strong
  composite: 63.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.87
      facet: regulatory
      mean: 15.1
      score: 40.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.76
  coverage:
    artifact_dirs: 30
    catalog_earned: 79.2
    catalog_earned_first_party: 20.0
    catalog_gap: 35.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 70.2
    developer_ergonomics: 62.2
    discoverability: 85.0
    operational_transparency: 54.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Filecheck Authentication
  slug: filecheck-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Filecheck Domain Security
  slug: filecheck-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Filecheck Vulnerability Disclosure
  slug: filecheck-io-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: filecheck-io-configure-delivery
  slug: filecheck-io-configure-delivery
  url: https://artifacts.apis.io/filecheck-io/skills/filecheck-io-configure-delivery.md
- name: filecheck-io-configure-webhooks
  slug: filecheck-io-configure-webhooks
  url: https://artifacts.apis.io/filecheck-io/skills/filecheck-io-configure-webhooks.md
- name: filecheck-io-set-up-product-workflow
  slug: filecheck-io-set-up-product-workflow
  url: https://artifacts.apis.io/filecheck-io/skills/filecheck-io-set-up-product-workflow.md
slug: filecheck-io
tags:
- Company
- Printing
- Preflight
- PDF
- File Validation
- E-Commerce
- MCP
- Web-to-Print
website: https://filecheck.io/
---
