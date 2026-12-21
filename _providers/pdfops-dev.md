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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.4
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: pdfops-dev Agentic Access
  operation_count: 29
  slug: pdfops-dev-agentic-access
  summary_line: 29 operations · 23 acting
api_count: 1
apis:
- baseURL: https://pdfops.dev
  baseurl_source: declared
  description: Deterministic PDF manipulation API for filling AcroForm fields, merging, inspecting form fields, finding and extracting text and tables, generating invoices (including Factur-X), and rendering PDFs fr
  name: PDFops API
  slug: pdfops-api
artifact_total: 19
asyncapis:
- description: ''
  name: Pdfops Dev Webhooks
  slug: pdfops-dev-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/pdfops-dev/agentic-access/pdfops-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pdfops-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pdfops-dev/finops/pdfops-dev-finops.yml
  title: ''
  type: FinOps
  url: finops/pdfops-dev-finops.yml
- group: auth
  href: https://artifacts.apis.io/pdfops-dev/security/pdfops-dev-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/pdfops-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pdfops-dev/well-known/pdfops-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pdfops-dev-security.txt
- group: build
  href: https://artifacts.apis.io/pdfops-dev/integrations/pdfops-dev-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/pdfops-dev-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/pdfops-dev/security/pdfops-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pdfops-dev-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/pdfops-dev/rules/pdfops-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/pdfops-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/pdfops-dev/json-ld/pdfops-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pdfops-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/pdfops-dev/vocabulary/pdfops-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pdfops-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pdfops-dev/conformance/pdfops-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pdfops-dev-conformance.yml
- group: operate
  href: https://artifacts.apis.io/pdfops-dev/rate-limits/pdfops-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pdfops-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pdfops-dev/plans/pdfops-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pdfops-dev-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/pdfops-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pdfops-dev/data-model/pdfops-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pdfops-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/pdfops-dev/cli/pdfops-dev-cli.yml
  title: ''
  type: CLI
  url: cli/pdfops-dev-cli.yml
- group: auth
  href: https://artifacts.apis.io/pdfops-dev/authentication/pdfops-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pdfops-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/pdfops-dev/errors/pdfops-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pdfops-dev-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/pdfops-dev/llms/pdfops-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pdfops-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/pdfops-dev/mcp/pdfops-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pdfops-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pdfops-dev/well-known/pdfops-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pdfops-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/pdfops-dev/hosts/pdfops-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pdfops-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/pdfops-dev/vendors/pdfops-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pdfops-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/pdfops-dev/packages/pdfops-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/pdfops-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/pdfops-dev/packages/pdfops-dev-packages.yml
  title: ''
  type: Packages
  url: packages/pdfops-dev-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pdfops.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pdfops.dev/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pdfops
- group: auth
  href: https://artifacts.apis.io/pdfops-dev/security/pdfops-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pdfops-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pdfops.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://pdfops.dev/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://pdfops.dev/pricing
- group: company
  title: ''
  type: Blog
  url: https://pdfops.dev/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://pdfops.dev/playground
- group: operate
  title: ''
  type: Support
  url: https://pdfops.dev/contact
- group: commercial
  href: https://artifacts.apis.io/pdfops-dev/terms/pdfops-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pdfops-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pdfops-dev/privacy/pdfops-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pdfops-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pdfops-dev/eligibility/pdfops-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pdfops-dev-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pdfops/pdfops-mcp
created: '2026-10-30'
description: PDFops provides a hosted PDF manipulation API designed for AI agents, no‑code platforms like n8n, and Python developers. It offers endpoints to fill AcroForm fields, merge PDFs, list form fields, generate invoices from JSON, and more, with deterministic, byte‑identical output. Free tier allows 100 requests per IP per month without a key, and paid plans start at $16/mo for higher limits. The service emphasizes low latency, global distribution, and easy integration across languages.
finops:
- has_sources: true
  method: derived
  name: pdfops-dev Finops
  primary_unit: subscription
  service_category: ''
  slug: pdfops-dev-finops
  template: false
image: https://pdfops.dev/og/home.png
json_schemas:
- name: InspectResult
  property_count: 5
  slug: pdfops-dev-inspect-result
- name: InvoiceItem
  property_count: 4
  slug: pdfops-dev-invoice-item
- name: InvoiceParty
  property_count: 9
  slug: pdfops-dev-invoice-party
- name: InvoiceRecipient
  property_count: 9
  slug: pdfops-dev-invoice-recipient
- name: PdfMetadata
  property_count: 14
  slug: pdfops-dev-pdf-metadata
- name: Usage
  property_count: 6
  slug: pdfops-dev-usage
jsonld:
- class_count: 6
  name: Pdfops Dev Context
  property_count: 25
  slug: pdfops-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at pdfops.dev requiring an API key.
  name: pdfops-dev MCP Server
  slug: pdfops-dev-mcp-yml
modified: '2026-12-16'
name: pdfops-dev
nav: Providers
network: true
overview: 'pdfops-dev publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: PDFops API. Tagged areas include Company, PDF, Artificial Intelligence, No-Code, and Python.


  The pdfops-dev catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  pdfops-dev''s developer surface includes CLI, authentication, documentation, pricing, engineering blog, getting-started guide, support, and 31 more developer resources.'
plans:
- name: pdfops-dev Plans Pricing
  plan_count: 4
  slug: pdfops-dev-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 1
  name: pdfops-dev Rate Limits
  slug: pdfops-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: pdfops-dev API Rules
  rule_count: 56
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 16
  slug: pdfops-dev-rules
score:
  band: strong
  composite: 60.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.36
  coverage:
    artifact_dirs: 35
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 8.2
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 73.6
    developer_ergonomics: 57.6
    discoverability: 85.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.2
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
    score: 28.8
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pdfops-dev/pdfops-dev-2026-11-03T141030.png
security:
- kind: authentication
  name: pdfops-dev Authentication
  slug: pdfops-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: pdfops-dev Domain Security
  slug: pdfops-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: pdfops-dev Vulnerability Disclosure
  slug: pdfops-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: pdfops-dev-fill-pdf-form
  slug: pdfops-dev-fill-pdf-form
slug: pdfops-dev
tags:
- Company
- PDF
- Artificial Intelligence
- No-Code
- Python
website: https://pdfops.dev/
---
