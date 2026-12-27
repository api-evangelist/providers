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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
  score: 33.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: ProSights Agentic Access
  operation_count: 10
  slug: prosights-agentic-access
  summary_line: 10 operations · 6 acting
api_count: 3
apis:
- baseURL: https://prism-api.prosights.co
  baseurl_source: declared
  description: The enterprise-api API from ProSights, for enterprise-api.
  name: ProSights Enterprise API
  slug: prosights-enterprise-api-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/prosights/agentic-access/prosights-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/prosights-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/prosights/plans/prosights-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prosights-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/prosights/rules/prosights-rules.yml
  title: ''
  type: Spectral
  url: rules/prosights-rules.yml
- group: design
  href: https://artifacts.apis.io/prosights/json-ld/prosights-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/prosights-context.jsonld
- group: design
  href: https://artifacts.apis.io/prosights/vocabulary/prosights-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/prosights-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/prosights/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/prosights/data-model/prosights-data-model.yml
  title: ''
  type: DataModel
  url: data-model/prosights-data-model.yml
- group: design
  href: https://artifacts.apis.io/prosights/conventions/prosights-conventions.yml
  title: ''
  type: Conventions
  url: conventions/prosights-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.prosights.co/
- group: auth
  href: https://artifacts.apis.io/prosights/security/prosights-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/prosights-trust-center.yml
- group: design
  href: https://artifacts.apis.io/prosights/errors/prosights-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/prosights-problem-types.yml
- group: design
  href: https://artifacts.apis.io/prosights/conformance/prosights-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prosights-conformance.yml
- group: agent
  href: https://artifacts.apis.io/prosights/llms/prosights-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prosights-llms.txt
- group: other
  href: https://artifacts.apis.io/prosights/a2a/prosights-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/prosights-a2a.yml
- group: build
  href: https://artifacts.apis.io/prosights/mcp/prosights-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/prosights-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/prosights/mcp/prosights-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/prosights-mcp.yml
- group: agent
  href: https://artifacts.apis.io/prosights/well-known/prosights-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prosights-well-known.yml
- group: other
  href: https://artifacts.apis.io/prosights/hosts/prosights-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/prosights-hosts.yml
- group: other
  href: https://artifacts.apis.io/prosights/vendors/prosights-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/prosights-vendors.yml
- group: build
  href: https://artifacts.apis.io/prosights/packages/prosights-packages.yml
  title: ''
  type: SDKs
  url: packages/prosights-packages.yml
- group: build
  href: https://artifacts.apis.io/prosights/packages/prosights-packages.yml
  title: ''
  type: Packages
  url: packages/prosights-packages.yml
- group: auth
  href: https://artifacts.apis.io/prosights/authentication/prosights-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prosights-authentication.yml
- group: auth
  href: https://artifacts.apis.io/prosights/security/prosights-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prosights-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prosights.co/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.prosights.co/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.prosights.co
- group: docs
  title: ''
  type: APIReference
  url: https://docs.prosights.co/api-reference/quickstart
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.prosights.co/python-sdk/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.prosights.co/pricing
- group: start
  title: ''
  type: Login
  url: https://prism.prosights.co/?autoSignIn=true
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prism.prosights.co/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prism.prosights.co/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/prosights
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/prosightsco/
- group: other
  title: ''
  type: Subprocessors
  url: https://security.prosights.co/
created: '2026-12-23'
description: ProSights is a Y Combinator-backed company that helps private equity firms and their portfolio companies put AI to work, including enterprise data migration and transformation after M&A. Its developer platform exposes the ProSights data extraction API (the Recreate API) and a Python SDK for extracting complex financial tables and charts from PDFs and images into Excel, PowerPoint and JSON, with API-key authentication, an asynchronous submit-and-poll workflow, a free credit tier and per-page paid plans.
image: https://framerusercontent.com/images/tios9d0fbhknjhug3WJZKxA57g.png
json_schemas:
- name: Body_enterprise_create_recreate_enterprise_api_recreate__post
  property_count: 8
  slug: prosights-body-enterprise-create-recreate-enterprise-api-recreate-post
- name: Body_enterprise_templates_1d_process_pdf_enterprise_api_templates_1d_process_pdf__post
  property_count: 4
  slug: prosights-body-enterprise-templates-1d-process-pdf-enterprise-api-templates-1d-process-pdf-post
- name: Body_enterprise_templates_1d_process_xlsx_enterprise_api_templates_1d_process_xlsx__post
  property_count: 3
  slug: prosights-body-enterprise-templates-1d-process-xlsx-enterprise-api-templates-1d-process-xlsx-post
- name: Body_enterprise_unprotect_pdf_enterprise_api_unprotect_pdf__post
  property_count: 2
  slug: prosights-body-enterprise-unprotect-pdf-enterprise-api-unprotect-pdf-post
- name: EnterpriseApiResponseModel
  property_count: 2
  slug: prosights-enterprise-api-response-model
- name: TokenValidationResponse
  property_count: 2
  slug: prosights-token-validation-response
jsonld:
- class_count: 109
  name: Prosights Context
  property_count: 246
  slug: prosights-context
layout: provider
mcp_servers:
- description: Hosted documentation MCP server for the ProSights docs site (served by the Mintlify docs platform and advertised in the docs page contextual menu, option "mcp"). It searches and reads the public ProSi
  name: ProSights Documentation MCP server
  slug: prosights-documentation-mcp-server
modified: '2026-12-23'
name: ProSights
nav: Providers
network: true
overview: 'ProSights publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 1 API: Enterprise API. Tagged areas include Company, Data Extraction, Document AI, Financial Data, and PDF.


  The ProSights catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ProSights'' developer surface includes authentication, documentation, API reference, getting-started guide, pricing, and 30 more developer resources.'
plans:
- name: ProSights Plans Pricing
  plan_count: 5
  slug: prosights-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: ProSights Rate Limits
  slug: prosights-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: ProSights API Rules
  rule_count: 48
  severity_counts:
    error: 40
    hint: 0
    info: 3
    warn: 5
  slug: prosights-rules
score:
  band: strong
  composite: 56.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 15.1
      score: 28.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.98
  coverage:
    artifact_dirs: 25
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 68.1
    developer_ergonomics: 57.6
    discoverability: 80.0
    operational_transparency: 4.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ProSights Authentication
  slug: prosights-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ProSights Domain Security
  slug: prosights-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: ProSights Trust Center
  slug: prosights-trust-center
  summary_line: SOC 2 Type II, SOC 2 Type I
skill_count: 2
skills:
- name: prosights-extract-financial-tables
  slug: prosights-extract-financial-tables
  url: https://artifacts.apis.io/prosights/skills/prosights-extract-financial-tables.md
- name: prosights-unprotect-pdf
  slug: prosights-unprotect-pdf
  url: https://artifacts.apis.io/prosights/skills/prosights-unprotect-pdf.md
slug: prosights
tags:
- Company
- Data Extraction
- Document AI
- Financial Data
- PDF
- OCR
- Private Equity
- Artificial Intelligence
website: https://prosights.co/
---
