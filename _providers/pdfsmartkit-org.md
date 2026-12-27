---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The PDF Smart Kit provides a browser‑based PDF toolkit accessed via its MCP endpoint. The MCP server defines the available operations (e.g., merge, split, compress) and is the API surface.
  name: PDF Smart Kit API
  slug: pdf-smart-kit-api
- baseURL: https://pdfsmartkit.org
  baseurl_source: declared
  description: PDF Smart Kit API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-23); not the provider's own document.
  name: PDF Smart Kit API
  slug: pdfsmartkit-org-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/pdfsmartkit-org/plans/pdfsmartkit-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pdfsmartkit-org-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pdfsmartkit-org/rules/pdfsmartkit-org-rules.yml
  title: ''
  type: Spectral
  url: rules/pdfsmartkit-org-rules.yml
- group: design
  href: https://artifacts.apis.io/pdfsmartkit-org/json-ld/pdfsmartkit-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pdfsmartkit-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/pdfsmartkit-org/vocabulary/pdfsmartkit-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pdfsmartkit-org-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pdfsmartkit-org/data-model/pdfsmartkit-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pdfsmartkit-org-data-model.yml
- group: design
  href: https://artifacts.apis.io/pdfsmartkit-org/conformance/pdfsmartkit-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pdfsmartkit-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pdfsmartkit-org/llms/pdfsmartkit-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pdfsmartkit-org-llms.txt
- group: other
  href: https://artifacts.apis.io/pdfsmartkit-org/a2a/pdfsmartkit-org-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/pdfsmartkit-org-a2a.yml
- group: agent
  href: https://artifacts.apis.io/pdfsmartkit-org/mcp/pdfsmartkit-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pdfsmartkit-org-mcp.yml
- group: auth
  href: https://artifacts.apis.io/pdfsmartkit-org/well-known/pdfsmartkit-org-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pdfsmartkit-org-security.txt
- group: agent
  href: https://artifacts.apis.io/pdfsmartkit-org/well-known/pdfsmartkit-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pdfsmartkit-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/pdfsmartkit-org/hosts/pdfsmartkit-org-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pdfsmartkit-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/pdfsmartkit-org/vendors/pdfsmartkit-org-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pdfsmartkit-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pdfsmartkit.org/terms
- group: auth
  title: ''
  type: Security
  url: https://pdfsmartkit.org/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pdfsmartkit.org/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://pdfsmartkit.org/pricing.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pdfsmartkit
- group: auth
  href: https://artifacts.apis.io/pdfsmartkit-org/security/pdfsmartkit-org-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pdfsmartkit-org-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pdfsmartkit-org/security/pdfsmartkit-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pdfsmartkit-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pdfsmartkit.org/
- group: docs
  title: ''
  type: Documentation
  url: https://pdfsmartkit.org/developers/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://pdfsmartkit.org/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://pdfsmartkit.org/developers/
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://pdfsmartkit.org/mcp
  - status: 200
    url: https://pdfsmartkit.org/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: PDF Smart Kit provides a free, browser‑based PDF toolkit with 36 tools that process files locally, ensuring privacy as no uploads or accounts are required. Users can merge, split, compress, convert, protect, and edit PDFs entirely in the browser, with offline PWA support and no ads. The service is independent, open‑source, and aims for a seamless, secure PDF workflow.
image: https://pdfsmartkit.org/og.png
json_schemas:
- name: GetLlmsTxtResponse
  property_count: 1
  slug: pdfsmartkit-org-get-llms-txt-response
jsonld:
- class_count: 1
  name: Pdfsmartkit Org Context
  property_count: 1
  slug: pdfsmartkit-org-context
layout: provider
mcp_servers:
- description: Remote MCP server at pdfsmartkit.org.
  name: PDF Smart Kit MCP Server
  slug: pdfsmartkit-org-mcp-yml
modified: '2026-12-23'
name: PDF Smart Kit
nav: Providers
network: true
overview: 'PDF Smart Kit is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, PDF, Toolkit, Browser, and Free.


  The PDF Smart Kit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PDF Smart Kit''s developer surface includes pricing, documentation, API reference, and 21 more developer resources.'
plans:
- name: PDF Smart Kit Plans Pricing
  plan_count: 1
  slug: pdfsmartkit-org-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: PDF Smart Kit API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: pdfsmartkit-org-rules
score:
  band: thin
  composite: 32.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 31.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.77
  coverage:
    artifact_dirs: 18
    catalog_earned: 56.2
    catalog_earned_first_party: 8.0
    catalog_gap: 58.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 21.0
    developer_ergonomics: 25.6
    discoverability: 76.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PDF Smart Kit Domain Security
  slug: pdfsmartkit-org-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: PDF Smart Kit Vulnerability Disclosure
  slug: pdfsmartkit-org-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: pdfsmartkit-org
tags:
- Company
- PDF
- Toolkit
- Browser
- Free
website: https://pdfsmartkit.org/
---
