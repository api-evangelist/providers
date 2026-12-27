---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 0
  name: PigmentaLab Agentic Access
  operation_count: 39
  slug: pigmentalab-io-agentic-access
  summary_line: 39 operations · 31 acting
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server that lets Claude, ChatGPT, Cursor, VS Code, Gemini CLI and other MCP clients inspect images for print, remove backgrounds, upscale, knock out colors, make halftones a
  name: PigmentaLab MCP Server
  slug: mcp-server
- baseURL: https://api.pigmentalab.io
  baseurl_source: declared
  description: The dev-v1 API from PigmentaLab, for dev-v1.
  name: PigmentaLab Dev V1 API
  slug: pigmentalab-io-dev-v1-api
- baseURL: https://api.pigmentalab.io
  baseurl_source: declared
  description: The dev-v1-extractor API from PigmentaLab, for dev-v1-extractor.
  name: PigmentaLab Dev V1 Extractor API
  slug: pigmentalab-io-dev-v1-extractor-api
- baseURL: https://api.pigmentalab.io
  baseurl_source: declared
  description: The dev-v1-mas API from PigmentaLab, for dev-v1-mas.
  name: PigmentaLab Dev V1 Mas API
  slug: pigmentalab-io-dev-v1-mas-api
- baseURL: https://api.pigmentalab.io
  baseurl_source: declared
  description: The dev-v1-trabajos API from PigmentaLab, for dev-v1-trabajos.
  name: PigmentaLab Dev V1 Trabajos API
  slug: pigmentalab-io-dev-v1-trabajos-api
artifact_total: 24
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.pigmentalab.io/
- group: agent
  href: https://artifacts.apis.io/pigmentalab-io/agentic-access/pigmentalab-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pigmentalab-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pigmentalab-io/plans/pigmentalab-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pigmentalab-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pigmentalab-io/rules/pigmentalab-io-rules.yml
  title: ''
  type: Spectral
  url: rules/pigmentalab-io-rules.yml
- group: design
  href: https://artifacts.apis.io/pigmentalab-io/json-ld/pigmentalab-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pigmentalab-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/pigmentalab-io/vocabulary/pigmentalab-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pigmentalab-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pigmentalab-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pigmentalab-io/data-model/pigmentalab-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pigmentalab-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/pigmentalab-io/conventions/pigmentalab-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pigmentalab-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pigmentalab-io/security/pigmentalab-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/pigmentalab-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pigmentalab-io/scopes/pigmentalab-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pigmentalab-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/pigmentalab-io/lifecycle/pigmentalab-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pigmentalab-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pigmentalab-io/errors/pigmentalab-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/pigmentalab-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/pigmentalab-io/errors/pigmentalab-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pigmentalab-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pigmentalab-io/conformance/pigmentalab-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pigmentalab-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pigmentalab-io/llms/pigmentalab-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pigmentalab-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/pigmentalab-io/well-known/pigmentalab-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pigmentalab-io-security.txt
- group: agent
  href: https://artifacts.apis.io/pigmentalab-io/well-known/pigmentalab-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pigmentalab-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/pigmentalab-io/hosts/pigmentalab-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pigmentalab-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/pigmentalab-io/integrations/pigmentalab-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pigmentalab-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pigmentalab-io/vendors/pigmentalab-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pigmentalab-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/pigmentalab-io/packages/pigmentalab-io-packages.yml
  title: ''
  type: SDKs
  url: packages/pigmentalab-io-packages.yml
- group: build
  href: https://artifacts.apis.io/pigmentalab-io/packages/pigmentalab-io-packages.yml
  title: ''
  type: Packages
  url: packages/pigmentalab-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/pigmentalab-io/authentication/pigmentalab-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pigmentalab-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pigmentalab-io/security/pigmentalab-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pigmentalab-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pigmentalab-io/security/pigmentalab-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pigmentalab-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pigmentalab.io/
- group: docs
  title: ''
  type: Documentation
  url: https://pigmentalab.io/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://pigmentalab.io/en/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pigmentalab.io/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pigmentalab.io/en/privacy
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/bykarlos/pigmentalab-mcp
- group: start
  title: ''
  type: Login
  url: https://pigmentalab.io/app
- group: company
  title: ''
  type: About
  url: https://pigmentalab.io/en/sobre-pigmentalab
- group: other
  title: ''
  type: APICatalog
  url: https://pigmentalab.io/.well-known/api-catalog
created: '2026-12-25'
description: PigmentaLab is an Argentine pre-press engine for DTF (direct-to-film) and textile printing, founded in March 2025, running on its own GPUs. Print shops and designers use it to check whether an image will print well at a given size, remove backgrounds, upscale artwork to 300 dpi, knock out colors, make halftones, vectorize logos and nest designs on gang sheets. It exposes a credit-metered REST Developer API (OpenAPI 3.1) and a remote OAuth-protected MCP server listed in the official MCP Registry as io.pigmentalab/mcp, plus a published agent skill, llms.txt, auth.md and an RFC 9727 API catalog.
image: https://pigmentalab.io/android-chrome-512x512.png
json_schemas:
- name: Body_v1_effects_retroprint_v1_effects_retroprint_post
  property_count: 14
  slug: pigmentalab-io-body-v1-effects-retroprint-v1-effects-retroprint-post
- name: Body_v1_halftone_export_v1_halftone_export_post
  property_count: 14
  slug: pigmentalab-io-body-v1-halftone-export-v1-halftone-export-post
- name: Body_v1_knockout_v1_cutout_knockout_post
  property_count: 10
  slug: pigmentalab-io-body-v1-knockout-v1-cutout-knockout-post
- name: Body_v1_nesting_sheet_v1_nesting_sheet_post
  property_count: 9
  slug: pigmentalab-io-body-v1-nesting-sheet-v1-nesting-sheet-post
- name: Body_v1_print_prepare_v1_print_prepare_post
  property_count: 8
  slug: pigmentalab-io-body-v1-print-prepare-v1-print-prepare-post
- name: Body_v1_zones_apply_v1_halftone_zones_apply_post
  property_count: 28
  slug: pigmentalab-io-body-v1-zones-apply-v1-halftone-zones-apply-post
jsonld:
- class_count: 32
  name: Pigmentalab Io Context
  property_count: 113
  slug: pigmentalab-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.pigmentalab.io over streamable HTTP requiring OAuth; 14 tools listed.
  name: PigmentaLab MCP server
  slug: pigmentalab-mcp-server
modified: '2026-12-25'
name: PigmentaLab
nav: Providers
network: true
overview: 'PigmentaLab publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Dev V1 API, Dev V1 Extractor API, Dev V1 Mas API, and 2 more. Tagged areas include Company, DTF Printing, Textile Printing, Image Processing, and Background Removal.


  The PigmentaLab catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PigmentaLab''s developer surface includes authentication, documentation, pricing, and 32 more developer resources.'
plans:
- name: PigmentaLab Plans Pricing
  plan_count: 3
  slug: pigmentalab-io-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: PigmentaLab Rate Limits
  slug: pigmentalab-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: PigmentaLab API Rules
  rule_count: 53
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 5
  slug: pigmentalab-io-rules
scopes:
- name: PigmentaLab Scopes
  scope_count: 1
  slug: pigmentalab-io-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 54.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.34
      facet: regulatory
      mean: 15.1
      score: 37.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.72
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 71.6
    developer_ergonomics: 44.2
    discoverability: 85.0
    operational_transparency: 14.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PigmentaLab Authentication
  slug: pigmentalab-io-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: PigmentaLab Domain Security
  slug: pigmentalab-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: PigmentaLab Vulnerability Disclosure
  slug: pigmentalab-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: build-gang-sheet
  slug: pigmentalab-io-build-gang-sheet
  url: https://artifacts.apis.io/pigmentalab-io/skills/pigmentalab-io-build-gang-sheet.md
- name: pigmentalab
  slug: pigmentalab-io-pigmentalab
  url: https://artifacts.apis.io/pigmentalab-io/skills/pigmentalab-io-pigmentalab.md
- name: prepare-dtf-file
  slug: pigmentalab-io-prepare-dtf-file
  url: https://artifacts.apis.io/pigmentalab-io/skills/pigmentalab-io-prepare-dtf-file.md
slug: pigmentalab-io
tags:
- Company
- DTF Printing
- Textile Printing
- Image Processing
- Background Removal
- Image Upscaling
- Print on Demand
- MCP
- Artificial Intelligence
- Pre-Press
website: https://pigmentalab.io/
---
