---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 40
  human_in_the_loop: 0
  name: Synthetic Agentic Access
  operation_count: 83
  slug: synthetic-agentic-access
  summary_line: 83 operations · 40 acting
api_count: 1
apis:
- baseURL: https://app.synthetic.ai/api/v1
  baseurl_source: declared
  description: The Asset accounts API from Synthetic, for asset accounts.
  name: Synthetic Asset accounts API
  slug: synthetic-asset-accounts-api
- baseURL: https://app.synthetic.ai/api/v1
  baseurl_source: declared
  description: The Contracts API from Synthetic, for contracts.
  name: Synthetic Contracts API
  slug: synthetic-contracts-api
- baseURL: https://app.synthetic.ai/api/v1
  baseurl_source: declared
  description: The Customers API from Synthetic, for customers.
  name: Synthetic Customers API
  slug: synthetic-customers-api
- baseURL: https://app.synthetic.ai/api/v1
  baseurl_source: declared
  description: The General ledger accounts API from Synthetic, for general ledger accounts.
  name: Synthetic General ledger accounts API
  slug: synthetic-general-ledger-accounts-api
- baseURL: https://app.synthetic.ai/api/v1
  baseurl_source: declared
  description: The Import files API from Synthetic, for import files.
  name: Synthetic Import files API
  slug: synthetic-import-files-api
- baseURL: https://app.synthetic.ai/api/v1
  baseurl_source: declared
  description: The Invoices API from Synthetic, for invoices.
  name: Synthetic Invoices API
  slug: synthetic-invoices-api
- baseURL: https://app.synthetic.ai/api/v1
  baseurl_source: declared
  description: The Liability accounts API from Synthetic, for liability accounts.
  name: Synthetic Liability accounts API
  slug: synthetic-liability-accounts-api
- baseURL: https://app.synthetic.ai/api/v1
  baseurl_source: declared
  description: The Payments API from Synthetic, for payments.
  name: Synthetic Payments API
  slug: synthetic-payments-api
- baseURL: https://app.synthetic.ai/api/v1
  baseurl_source: declared
  description: The System API from Synthetic, for system.
  name: Synthetic System API
  slug: synthetic-system-api
- baseURL: https://app.synthetic.ai/api/v1
  baseurl_source: declared
  description: The Usage API from Synthetic, for usage.
  name: Synthetic Usage API
  slug: synthetic-usage-api
artifact_total: 31
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.synthetic.ai\
- group: build
  href: https://artifacts.apis.io/synthetic/mcp/synthetic-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/synthetic-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/synthetic/mcp/synthetic-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/synthetic-mcp.yml
- group: agent
  href: https://artifacts.apis.io/synthetic/agentic-access/synthetic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/synthetic-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/synthetic/rules/synthetic-rules.yml
  title: ''
  type: Spectral
  url: rules/synthetic-rules.yml
- group: design
  href: https://artifacts.apis.io/synthetic/json-ld/synthetic-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/synthetic-context.jsonld
- group: design
  href: https://artifacts.apis.io/synthetic/vocabulary/synthetic-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/synthetic-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/synthetic/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/synthetic/data-model/synthetic-data-model.yml
  title: ''
  type: DataModel
  url: data-model/synthetic-data-model.yml
- group: design
  href: https://artifacts.apis.io/synthetic/conventions/synthetic-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/synthetic-conventions.yml
- group: design
  href: https://artifacts.apis.io/synthetic/conventions/synthetic-conventions.yml
  title: ''
  type: Conventions
  url: conventions/synthetic-conventions.yml
- group: auth
  href: https://artifacts.apis.io/synthetic/authentication/synthetic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/synthetic-authentication.yml
- group: design
  href: https://artifacts.apis.io/synthetic/errors/synthetic-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/synthetic-problem-types.yml
- group: design
  href: https://artifacts.apis.io/synthetic/conformance/synthetic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/synthetic-conformance.yml
- group: agent
  href: https://artifacts.apis.io/synthetic/llms/synthetic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/synthetic-llms.txt
- group: other
  href: https://artifacts.apis.io/synthetic/a2a/synthetic-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/synthetic-a2a.yml
- group: agent
  href: https://artifacts.apis.io/synthetic/well-known/synthetic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/synthetic-well-known.yml
- group: other
  href: https://artifacts.apis.io/synthetic/hosts/synthetic-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/synthetic-hosts.yml
- group: build
  href: https://artifacts.apis.io/synthetic/integrations/synthetic-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/synthetic-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/synthetic/vendors/synthetic-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/synthetic-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://synthetic.ai
- group: auth
  href: https://artifacts.apis.io/synthetic/security/synthetic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synthetic-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.synthetic.ai/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.synthetic.ai/api-reference/amendments/object
- group: start
  title: ''
  type: Login
  url: https://app.synthetic.ai
- group: start
  title: ''
  type: SignUp
  url: https://synthetic.ai/waitlist
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://synthetic.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://synthetic.ai/terms-of-use
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/synthetic
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/synthetic-intelligences
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://synthetic.ai/privacy-policy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://synthetic.ai/privacy-policy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://synthetic.ai/privacy-policy
created: '2026-12-23'
description: Synthetic (Synthetic Intelligences Inc., San Francisco) builds autonomous accounting and billing for software businesses, handling bookkeeping and billing from start to finish. Its REST API at app.synthetic.ai/api/v1 lets businesses and their AI agents read and write customers, contracts and dated amendments, billables, usage, invoices, credit notes, payments and general ledger accounts, with bearer API keys scoped by claims, cursor pagination and idempotency keys on every write.
image: https://synthetic.ai/og-image.png
json_schemas:
- name: AmendmentLineItem
  property_count: 20
  slug: synthetic-amendment-line-item
- name: Contract
  property_count: 33
  slug: synthetic-contract
- name: Customer
  property_count: 23
  slug: synthetic-customer
- name: InvoiceLineItem
  property_count: 19
  slug: synthetic-invoice-line-item
- name: Invoice
  property_count: 35
  slug: synthetic-invoice
- name: Payment
  property_count: 18
  slug: synthetic-payment
jsonld:
- class_count: 30
  name: Synthetic Context
  property_count: 170
  slug: synthetic-context
layout: provider
mcp_servers:
- description: Search and retrieve Synthetic API documentation
  name: Synthetic API Docs MCP
  slug: synthetic-api-docs-mcp
modified: '2026-12-24'
name: Synthetic
nav: Providers
network: true
overview: 'Synthetic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Asset accounts API, Contracts API, Customers API, and 7 more. Tagged areas include Accounting, Billing, Bookkeeping, Invoicing, and Contracts.


  The Synthetic catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Synthetic''s developer surface includes authentication, documentation, API reference, signup flow, and 29 more developer resources.'
plans:
- name: Synthetic Plans Pricing
  plan_count: 0
  slug: synthetic-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Synthetic Rate Limits
  slug: synthetic-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Synthetic API Rules
  rule_count: 57
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 9
  slug: synthetic-rules
score:
  band: developing
  composite: 46.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.03
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 81.7
    developer_ergonomics: 39.0
    discoverability: 75.0
    operational_transparency: 4.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Synthetic Authentication
  slug: synthetic-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Synthetic Domain Security
  slug: synthetic-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 7
skills:
- name: synthetic-create-a-contract
  slug: synthetic-create-a-contract
  url: https://artifacts.apis.io/synthetic/skills/synthetic-create-a-contract.md
- name: synthetic-create-get-update-list-general-ledger-accounts
  slug: synthetic-create-get-update-list-general-ledger-accounts
  url: https://artifacts.apis.io/synthetic/skills/synthetic-create-get-update-list-general-ledger-accounts.md
- name: synthetic-invoice-pdf-workflow
  slug: synthetic-invoice-pdf-workflow
  url: https://artifacts.apis.io/synthetic/skills/synthetic-invoice-pdf-workflow.md
- name: synthetic-issue-a-credit-note
  slug: synthetic-issue-a-credit-note
  url: https://artifacts.apis.io/synthetic/skills/synthetic-issue-a-credit-note.md
- name: synthetic-manage-customers
  slug: synthetic-manage-customers
  url: https://artifacts.apis.io/synthetic/skills/synthetic-manage-customers.md
- name: synthetic-report-usage
  slug: synthetic-report-usage
  url: https://artifacts.apis.io/synthetic/skills/synthetic-report-usage.md
- name: synthetic-review-invoices
  slug: synthetic-review-invoices
  url: https://artifacts.apis.io/synthetic/skills/synthetic-review-invoices.md
slug: synthetic
tags:
- Accounting
- Billing
- Bookkeeping
- Invoicing
- Contracts
- Finance
- Usage-Based Billing
- Company
website: https://synthetic.ai
---
