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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Demarker Agentic Access
  operation_count: 15
  slug: demarker-io-agentic-access
  summary_line: 15 operations · 8 acting
api_count: 2
apis:
- baseURL: https://demarker.io/api/v1
  baseurl_source: declared
  description: Balance and prices
  name: Demarker Account API
  slug: demarker-io-account-api
- baseURL: https://demarker.io/api/v1
  baseurl_source: declared
  description: Identify, process, fetch and delete
  name: Demarker Jobs API
  slug: demarker-io-jobs-api
- baseURL: https://demarker.io/api/v1
  baseurl_source: declared
  description: Keyless identify, no API key
  name: Demarker Scan API
  slug: demarker-io-scan-api
- baseURL: https://demarker.io/api/v1
  baseurl_source: declared
  description: Presigned image upload
  name: Demarker Upload API
  slug: demarker-io-upload-api
- baseURL: https://demarker.io/api/v1
  baseurl_source: declared
  description: Event notifications
  name: Demarker Webhooks API
  slug: demarker-io-webhooks-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/demarker-io/agentic-access/demarker-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/demarker-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/demarker-io/rate-limits/demarker-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/demarker-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/demarker-io/plans/demarker-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/demarker-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/demarker-io/rules/demarker-io-rules.yml
  title: ''
  type: Spectral
  url: rules/demarker-io-rules.yml
- group: design
  href: https://artifacts.apis.io/demarker-io/json-ld/demarker-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/demarker-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/demarker-io/vocabulary/demarker-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/demarker-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/demarker-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/demarker-io/data-model/demarker-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/demarker-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/demarker-io/cli/demarker-io-cli.yml
  title: ''
  type: CLI
  url: cli/demarker-io-cli.yml
- group: design
  href: https://artifacts.apis.io/demarker-io/conventions/demarker-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/demarker-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/demarker-io/conventions/demarker-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/demarker-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/demarker-io/lifecycle/demarker-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/demarker-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/demarker-io/errors/demarker-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/demarker-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/demarker-io/errors/demarker-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/demarker-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/demarker-io/conformance/demarker-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/demarker-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/demarker-io/overlays/demarker-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/demarker-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/demarker-io/llms/demarker-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/demarker-io-llms.txt
- group: build
  href: https://artifacts.apis.io/demarker-io/mcp/demarker-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/demarker-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/demarker-io/mcp/demarker-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/demarker-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/demarker-io/well-known/demarker-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/demarker-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/demarker-io/hosts/demarker-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/demarker-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/demarker-io/vendors/demarker-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/demarker-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/demarker-io/packages/demarker-io-packages.yml
  title: ''
  type: SDKs
  url: packages/demarker-io-packages.yml
- group: build
  href: https://artifacts.apis.io/demarker-io/packages/demarker-io-packages.yml
  title: ''
  type: Packages
  url: packages/demarker-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/demarker-io/authentication/demarker-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/demarker-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/demarker-io/security/demarker-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/demarker-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://demarker.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://demarker.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://demarker.io/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://demarker.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://demarker.io/contact
- group: company
  title: ''
  type: About
  url: https://demarker.io/about
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/removeaiwatermark
- group: start
  title: ''
  type: Login
  url: https://demarker.io/auth/login
- group: start
  title: ''
  type: SignUp
  url: https://demarker.io/auth/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://demarker.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://demarker.io/legal/privacy-policy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://demarker.io/llms.txt
created: '2026-12-24'
description: 'Demarker (demarker.io) is an AI image provenance cleanup service for images you own. A free scan shows what an image carries in three layers: visible marks, AI metadata and C2PA data, and hidden watermarks such as SynthID, decoded where a public decoder exists and inferred where not. A free quick clean removes allowlisted visible marks and strips AI provenance metadata while keeping author and copyright fields, and a credit-based GPU pass regenerates the image to try to disrupt hidden watermarks. Demarker publishes a REST API with an OpenAPI description, a keyless scan endpoint, a CLI (npx demarker), an MCP server (@demarker/mcp, registry name io.demarker/mcp) and an agent skill.'
image: https://demarker.io/images/og-image.png?v=4
json_schemas:
- name: Job
  property_count: 15
  slug: demarker-io-job
jsonld:
- class_count: 1
  name: Demarker Io Context
  property_count: 15
  slug: demarker-io-context
layout: provider
mcp_servers:
- description: Identify what an AI-generated image carries (visible marks, AI metadata, inferred hidden watermarks), then clean it. Scan is free and keyless; cleaning spends credits.
  name: Demarker MCP Server
  slug: io-demarker-mcp
modified: '2026-12-24'
name: Demarker
nav: Providers
network: true
overview: 'Demarker publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Jobs API, Scan API, and 2 more. Tagged areas include Company, Artificial Intelligence, Image Processing, Watermark Removal, and Metadata.


  The Demarker catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Demarker''s developer surface includes CLI, authentication, documentation, pricing, support, signup flow, and 32 more developer resources.'
plans:
- name: Demarker Plans Pricing
  plan_count: 5
  slug: demarker-io-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 1
  name: Demarker Rate Limits
  slug: demarker-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Demarker API Rules
  rule_count: 50
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 2
  slug: demarker-io-rules
score:
  band: developing
  composite: 53.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.72
  coverage:
    artifact_dirs: 31
    catalog_earned: 76.2
    catalog_earned_first_party: 20.0
    catalog_gap: 38.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 65.9
    developer_ergonomics: 52.9
    discoverability: 71.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Demarker Authentication
  slug: demarker-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Demarker Domain Security
  slug: demarker-io-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 5
skills:
- name: demarker-account-status
  slug: demarker-io-account-status
  url: https://artifacts.apis.io/demarker-io/skills/demarker-io-account-status.md
- name: demarker
  slug: demarker-io-demarker-SKILL
  url: https://artifacts.apis.io/demarker-io/skills/demarker-io-demarker-SKILL.md
- name: demarker-identify-and-clean
  slug: demarker-io-identify-and-clean
  url: https://artifacts.apis.io/demarker-io/skills/demarker-io-identify-and-clean.md
- name: demarker-keyless-scan
  slug: demarker-io-keyless-scan
  url: https://artifacts.apis.io/demarker-io/skills/demarker-io-keyless-scan.md
- name: demarker-webhooks
  slug: demarker-io-webhooks
  url: https://artifacts.apis.io/demarker-io/skills/demarker-io-webhooks.md
slug: demarker-io
tags:
- Company
- Artificial Intelligence
- Image Processing
- Watermark Removal
- Metadata
- Content Provenance
- MCP
website: https://demarker.io/
---
