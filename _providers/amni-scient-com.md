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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: templated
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
  score: 28.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: http://127.0.0.1:41800
  baseurl_source: declared
  description: The Amni-CAD engine without the editor, run as the amnicad command and as a local HTTP API on the user's own computer. Scripts and build servers can build parts from Amni-CAD JSON documents or STEP/BR
  name: Amni-CAD Headless API
  slug: amni-cad-headless-api
- description: 'A remote Streamable HTTP MCP server, published in the official MCP registry as com.amni-scient/cad, that lets AI assistants drive the Amni-CAD tab open in the user''s browser: inspect and edit the para'
  name: Amni-CAD MCP Server
  slug: amni-cad-mcp-server
artifact_total: 18
common:
- group: build
  href: https://artifacts.apis.io/amni-scient-com/integrations/amni-scient-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/amni-scient-com-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/amni-scient-com/plans/amni-scient-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amni-scient-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/amni-scient-com/rules/amni-scient-com-rules.yml
  title: ''
  type: Spectral
  url: rules/amni-scient-com-rules.yml
- group: design
  href: https://artifacts.apis.io/amni-scient-com/json-ld/amni-scient-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amni-scient-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/amni-scient-com/vocabulary/amni-scient-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amni-scient-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amni-scient-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amni-scient-com/data-model/amni-scient-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amni-scient-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/amni-scient-com/cli/amni-scient-com-cli.yml
  title: ''
  type: CLI
  url: cli/amni-scient-com-cli.yml
- group: design
  href: https://artifacts.apis.io/amni-scient-com/conventions/amni-scient-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amni-scient-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/amni-scient-com/authentication/amni-scient-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amni-scient-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/amni-scient-com/lifecycle/amni-scient-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amni-scient-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amni-scient-com/conformance/amni-scient-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amni-scient-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amni-scient-com/llms/amni-scient-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amni-scient-com-llms.txt
- group: build
  href: https://artifacts.apis.io/amni-scient-com/mcp/amni-scient-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/amni-scient-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/amni-scient-com/mcp/amni-scient-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amni-scient-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/amni-scient-com/well-known/amni-scient-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amni-scient-com-security.txt
- group: agent
  href: https://artifacts.apis.io/amni-scient-com/well-known/amni-scient-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amni-scient-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/amni-scient-com/hosts/amni-scient-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/amni-scient-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/amni-scient-com/vendors/amni-scient-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/amni-scient-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/amni-scient-com/packages/amni-scient-com-packages.yml
  title: ''
  type: SDKs
  url: packages/amni-scient-com-packages.yml
- group: build
  href: https://artifacts.apis.io/amni-scient-com/packages/amni-scient-com-packages.yml
  title: ''
  type: Packages
  url: packages/amni-scient-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/amni-scient-com/security/amni-scient-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amni-scient-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amni-scient-com/security/amni-scient-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amni-scient-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://amni-scient.com/
- group: docs
  title: ''
  type: Documentation
  url: https://amni-scient.com/amni-cad-api
- group: docs
  title: ''
  type: APIReference
  url: https://amni-scient.com/amni-cad-reference/
- group: company
  title: ''
  type: Blog
  url: https://amni-scient.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://amni-scient.com/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://amni-scient.com/terms.html
- group: operate
  title: ''
  type: Support
  url: https://amni-scient.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Amnibro
- group: commercial
  title: ''
  type: Pricing
  url: https://amni-scient.com/amni-cad#pricing
- group: auth
  title: ''
  type: Security
  url: https://amni-scient.com/security
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Amnibro
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://amni-scient.com/privacy
- group: operate
  title: ''
  type: SupportLifetime
  url: https://amni-scient.com/amni-cad
created: '2026-12-24'
description: AMNI-SCIENT (Amniscient, LLC, New York) is an independent engineering software studio founded by mechanical engineer Anthony Reffelt. Its flagship, Amni-CAD, is a free in-browser parametric 3D CAD tool with GPU stress and flow simulation, toleranced drawings, CAM toolpaths and instant manufacturing quotes. Amni-CAD is exposed to AI agents through a remote MCP server (a per-session relay link that drives the Amni-CAD tab open in the user's browser) and to scripts through a headless HTTP API and the amnicad command, which run locally on the user's own computer under a Pro or Enterprise license. The studio also ships privacy-first mobile and desktop apps, the AmniTeX local MCP memory layer for coding assistants, and the Helium and Gold programming languages.
image: https://amni-scient.com/assets/og-home.jpg
json_schemas:
- name: PostV1ArtRequest
  property_count: 9
  slug: amni-scient-com-post-v1-art-request
- name: PostV1MoldResponse
  property_count: 10
  slug: amni-scient-com-post-v1-mold-response
- name: PostV1StressRequest
  property_count: 2
  slug: amni-scient-com-post-v1-stress-request
- name: PostV1TexbakeRequest
  property_count: 7
  slug: amni-scient-com-post-v1-texbake-request
- name: PostV1VatDecodeRequest
  property_count: 5
  slug: amni-scient-com-post-v1-vat-decode-request
- name: PostV1VatRequest
  property_count: 7
  slug: amni-scient-com-post-v1-vat-request
jsonld:
- class_count: 51
  name: Amni Scient Com Context
  property_count: 118
  slug: amni-scient-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at amnicad-relay.amnibro7.workers.dev; 53 tools listed.
  name: Amni-CAD MCP Server
  slug: amni-cad-mcp-server
modified: '2026-12-24'
name: AMNI-SCIENT
nav: Providers
network: true
overview: 'AMNI-SCIENT is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Amni-CAD Headless API, and 1 more. Tagged areas include Company, CAD, Engineering, Simulation, and Manufacturing.


  The AMNI-SCIENT catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AMNI-SCIENT''s developer surface includes CLI, authentication, documentation, API reference, engineering blog, support, pricing, and 29 more developer resources.'
plans:
- name: AMNI-SCIENT Plans Pricing
  plan_count: 6
  slug: amni-scient-com-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: AMNI-SCIENT Rate Limits
  slug: amni-scient-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: AMNI-SCIENT API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 2
  slug: amni-scient-com-rules
score:
  band: developing
  composite: 44.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.64
      facet: regulatory
      mean: 15.1
      score: 39.4
      weight: 0.15
    base: 40.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.0
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 52.9
    discoverability: 78.3
    operational_transparency: 14.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: AMNI-SCIENT Authentication
  slug: amni-scient-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: AMNI-SCIENT Domain Security
  slug: amni-scient-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AMNI-SCIENT Vulnerability Disclosure
  slug: amni-scient-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: amni-scient-com-art-convert-and-review
  slug: amni-scient-com-art-convert-and-review
  url: https://artifacts.apis.io/amni-scient-com/skills/amni-scient-com-art-convert-and-review.md
- name: amni-scient-com-cutter-create-and-generate
  slug: amni-scient-com-cutter-create-and-generate
  url: https://artifacts.apis.io/amni-scient-com/skills/amni-scient-com-cutter-create-and-generate.md
slug: amni-scient-com
tags:
- Company
- CAD
- Engineering
- Simulation
- Manufacturing
- MCP
- CAM
- Finite Element Analysis
website: https://amni-scient.com/
---
