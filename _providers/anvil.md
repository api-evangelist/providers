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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 59.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Anvil Agentic Access
  operation_count: 2
  slug: anvil-agentic-access
  summary_line: 2 operations · 2 acting
api_count: 2
apis:
- description: Embed white-labeled e-signature collection into applications. Create e-sign packets, route documents to multiple signers, and receive webhook notifications on completion. Supports interactive, progres
  name: Anvil Etch E-Sign API
  slug: etch-esign-api
- description: The primary query and mutation interface for Anvil. Covers e-sign packets, workflows, PDF operations, webforms, and document AI. The complete schema is downloadable via GET https://app.useanvil.com/gr
  name: Anvil GraphQL API
  slug: graphql-api
- description: Extract structured data from uploaded PDF documents using AI-powered OCR, automatic field detection, box finding, and schema mapping. Accelerates workflow building by inferring field structure from ex
  name: Anvil Document AI & OCR API
  slug: document-ai-api
- description: Event-driven notifications for Anvil workflow events. Receive HTTP POST callbacks when e-sign packets are completed, web forms are submitted, workflow steps are finished, and more. Configurable per or
  name: Anvil Webhooks
  slug: webhooks
- baseURL: https://app.useanvil.com
  baseurl_source: declared
  description: The Fill API from Anvil — 1 operation(s) for fill.
  name: Anvil Fill API
  slug: anvil-fill-api
- baseURL: https://app.useanvil.com
  baseurl_source: declared
  description: The Generate Pdf API from Anvil — 1 operation(s) for generate pdf.
  name: Anvil Generate Pdf API
  slug: anvil-generate-pdf-api
artifact_total: 22
collections:
- collection_type: open
  name: Anvil PDF Filling Fill API
  slug: open-anvil-fill-api
- collection_type: open
  name: Anvil PDF Filling Fill Generate Pdf API
  slug: open-anvil-generate-pdf-api
common:
- group: agent
  href: https://artifacts.apis.io/anvil/agentic-access/anvil-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/anvil-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/anvil/security/anvil-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anvil-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/anvil/authentication/anvil-authentication.yml
  title: ''
  type: Authentication
  url: authentication/anvil-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.useanvil.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.useanvil.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.useanvil.com/docs/api/getting-started/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/anvilco
- group: company
  title: ''
  type: Blog
  url: https://www.useanvil.com/blog/
- group: company
  title: ''
  type: EngineeringBlog
  url: https://www.useanvil.com/blog/engineering/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.useanvil.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.useanvil.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/anvil-foundry
- group: other
  title: ''
  type: X
  url: https://x.com/useanvil
- group: other
  title: ''
  type: OpenSource
  url: https://www.useanvil.com/open-source/
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/anvilco
- group: build
  title: ''
  type: SDKNodeJS
  url: https://github.com/anvilco/node-anvil
- group: build
  title: ''
  type: SDKPython
  url: https://github.com/anvilco/python-anvil
- group: build
  title: ''
  type: SDKCSharp
  url: https://github.com/anvilco/dotnet-anvil
- group: build
  title: ''
  type: SDKReact
  url: https://github.com/anvilco/react-ui
- group: docs
  title: ''
  type: GraphQLReference
  url: https://www.useanvil.com/docs/api/graphql/reference/
- group: commercial
  href: https://artifacts.apis.io/anvil/plans/anvil-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/anvil-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/anvil/rate-limits/anvil-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/anvil-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/anvil/finops/anvil-finops.yml
  title: ''
  type: FinOps
  url: finops/anvil-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/anvilco/anvil-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/anvilco/persist-rp1-artifact
created: '2026-06-13'
description: Anvil is a PDF infrastructure platform providing REST and GraphQL APIs for filling PDF templates with JSON data, generating PDFs from HTML or Markdown, collecting e-signatures (Etch), building web forms, and extracting data from documents via OCR and Document AI. Designed for developers embedding paperwork automation into applications across HR, insurance, financial services, and legal workflows.
examples:
- key_count: 4
  name: Anvil Fill Pdf Example
  slug: anvil-fill-pdf-example
- key_count: 4
  name: Anvil Generate Pdf Html Example
  slug: anvil-generate-pdf-html-example
finops:
- has_sources: false
  method: generated
  name: Anvil Finops
  primary_unit: ''
  service_category: ''
  slug: anvil-finops
  template: true
graphqls:
- description: The Anvil GraphQL API is the primary query and mutation interface for the Anvil platform. It exposes the full range of Anvil's document automation capabilities, including e-signature packet management
  name: Anvil GraphQL API
  slug: anvil-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/anvil.png
json_schemas:
- name: Anvil Fill PDF Request
  property_count: 9
  slug: anvil-fill-pdf-request
- name: Anvil Generate PDF Request
  property_count: 9
  slug: anvil-generate-pdf-request
jsonld:
- class_count: 4
  name: Anvil Context
  property_count: 24
  slug: anvil-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.useanvil.com over HTTP.
  name: Anvil MCP Server
  slug: anvil
modified: '2026-06-13'
name: Anvil
nav: Providers
network: true
overview: 'Anvil publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Fill API, Generate Pdf API, and 4 more. Tagged areas include PDF, PDF Filling, PDF Generation, E-Signature, and Document Automation.


  The Anvil catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Anvil''s developer surface includes authentication, documentation, getting-started guide, engineering blog, pricing, and 20 more developer resources.'
plans:
- name: Anvil Plans Pricing
  plan_count: 4
  slug: anvil-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 3
  name: Anvil Rate Limits
  slug: anvil-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Anvil — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: anvil-jsonschema-spectral-rules
score:
  band: developing
  composite: 40.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.99
  coverage:
    artifact_dirs: 22
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 68.7
    developer_ergonomics: 43.5
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 40.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/anvil/anvil-2026-06-20T172029.png
security:
- kind: authentication
  name: Anvil Authentication
  slug: anvil-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Anvil Domain Security
  slug: anvil-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: anvil
tags:
- PDF
- PDF Filling
- PDF Generation
- E-Signature
- Document Automation
- OCR
- Document AI
- GraphQL
- REST
- Workflows
- Web Forms
- Paperwork Automation
website: https://www.useanvil.com/
---
