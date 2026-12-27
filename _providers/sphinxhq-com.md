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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: Sphinx Agentic Access
  operation_count: 35
  slug: sphinxhq-com-agentic-access
  summary_line: 35 operations · 24 acting
api_count: 1
apis:
- baseURL: https://app.sphinxhq.com
  baseurl_source: declared
  description: Cases represent compliance reviews for a customer. Create a case, add checks, then start processing.
  name: Sphinx Cases API
  slug: sphinxhq-com-cases-api
- baseURL: https://app.sphinxhq.com
  baseurl_source: declared
  description: Individual compliance checks within a case (e.g., PEP, Sanctions, Document Verification).
  name: Sphinx Checks API
  slug: sphinxhq-com-checks-api
- baseURL: https://app.sphinxhq.com
  baseurl_source: declared
  description: Customer records linked to cases. Store customer details, type (individual/company), and external IDs.
  name: Sphinx Customers API
  slug: sphinxhq-com-customers-api
- baseURL: https://app.sphinxhq.com
  baseurl_source: declared
  description: Upload and manage documents for cases and checks. Used for identity verification and document-based checks. **Allowed file types:** PDF, PNG, JPG, CSV, XLSX, DOCX, MD.
  name: Sphinx Documents API
  slug: sphinxhq-com-documents-api
- baseURL: https://app.sphinxhq.com
  baseurl_source: declared
  description: 'Timeline of activity on cases and checks: comments, outcome changes, assignments, status changes, reruns, and document activity.'
  name: Sphinx Events API
  slug: sphinxhq-com-events-api
- baseURL: https://app.sphinxhq.com
  baseurl_source: declared
  description: The oauth API from Sphinx, for oauth.
  name: Sphinx OAuth API
  slug: sphinxhq-com-oauth-api
artifact_total: 25
common:
- group: agent
  href: https://artifacts.apis.io/sphinxhq-com/agentic-access/sphinxhq-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sphinxhq-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/sphinxhq-com/rules/sphinxhq-com-rules.yml
  title: ''
  type: Spectral
  url: rules/sphinxhq-com-rules.yml
- group: design
  href: https://artifacts.apis.io/sphinxhq-com/json-ld/sphinxhq-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sphinxhq-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/sphinxhq-com/vocabulary/sphinxhq-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sphinxhq-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sphinxhq-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sphinxhq-com/data-model/sphinxhq-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sphinxhq-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/sphinxhq-com/conventions/sphinxhq-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sphinxhq-com-conventions.yml
- group: operate
  href: https://artifacts.apis.io/sphinxhq-com/lifecycle/sphinxhq-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/sphinxhq-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sphinxhq-com/lifecycle/sphinxhq-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sphinxhq-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sphinxhq-com/errors/sphinxhq-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sphinxhq-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sphinxhq-com/conformance/sphinxhq-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sphinxhq-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/sphinxhq-com/overlays/sphinxhq-com-mcp-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sphinxhq-com-mcp-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sphinxhq-com/llms/sphinxhq-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sphinxhq-com-llms.txt
- group: other
  href: https://artifacts.apis.io/sphinxhq-com/a2a/sphinxhq-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sphinxhq-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/sphinxhq-com/mcp/sphinxhq-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/sphinxhq-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/sphinxhq-com/mcp/sphinxhq-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sphinxhq-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sphinxhq-com/well-known/sphinxhq-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sphinxhq-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sphinxhq-com/hosts/sphinxhq-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sphinxhq-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/sphinxhq-com/integrations/sphinxhq-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/sphinxhq-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sphinxhq-com/vendors/sphinxhq-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sphinxhq-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sphinxhq-com/authentication/sphinxhq-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sphinxhq-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sphinxhq-com/security/sphinxhq-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sphinxhq-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sphinxhq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sphinxhq.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sphinxhq.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sphinxhq.com/api-reference/cases/list-cases
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.sphinxhq.com/llms.txt
- group: build
  title: ''
  type: Postman
  url: https://god.gw.postman.com/run-collection/51493227-e9b95a5c-b6c6-454a-a4e6-5d0fdf1b9f8c?action=collection%2Ffork&source=rip_markdown&collection-url=entityId%3D51493227-e9b95a5c-b6c6-454a-a4e6-5d0fdf1b9f8c%26entityType%3Dcollection%26workspaceId%3D9b41c3ad-2d81-44d8-899b-d0b52ef56a04
- group: start
  title: ''
  type: Sandbox
  url: https://sandbox.sphinxhq.com/accounts/login/?next=/cases/
- group: start
  title: ''
  type: Login
  url: https://app.sphinxhq.com/accounts/login/?next=/cases/
- group: company
  title: ''
  type: Blog
  url: https://sphinxhq.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://sphinxhq.com/media
- group: company
  title: ''
  type: About
  url: https://sphinxhq.com/company
- group: operate
  title: ''
  type: Contact
  url: https://sphinxhq.com/contact
- group: company
  title: ''
  type: Careers
  url: https://sphinxhq.com/careers
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.oneleet.com/sphinx
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sphinxhq.com/legal/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sphinxhq.com/legal/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sphinx-hq
- group: other
  title: ''
  type: X
  url: https://x.com/Sphinx_HQ
created: '2026-12-09'
description: Sphinx (sphinxhq.com) is a Y Combinator-backed company that bills itself as an "OS for financial operations". It brings together financial-crime compliance and operations work using AI agents for customer onboarding, KYB research (Atlas), document-fraud detection, transaction monitoring and name screening, investigations and case resolution. It serves banks, fintechs, crypto firms and credit unions. Its public REST API, documented at docs.sphinxhq.com, lets developers create and manage customers, cases, checks (such as PEP and sanctions screening) and documents, read events, and receive webhook notifications. The API uses OAuth access tokens and comes with a sandbox environment and a Postman collection. Sphinx says it is SOC 2 Type II and ISO/IEC 27001:2022 certified.
image: https://sphinxhq.com/og/card/home.png
json_schemas:
- name: CheckRead
  property_count: 14
  slug: sphinxhq-com-check-read
- name: CheckWrite
  property_count: 5
  slug: sphinxhq-com-check-write
- name: EventRead
  property_count: 10
  slug: sphinxhq-com-event-read
- name: GenericCaseRead
  property_count: 18
  slug: sphinxhq-com-generic-case-read
- name: GenericCaseWrite
  property_count: 12
  slug: sphinxhq-com-generic-case-write
- name: NoopStartResponse
  property_count: 20
  slug: sphinxhq-com-noop-start-response
jsonld:
- class_count: 29
  name: Sphinxhq Com Context
  property_count: 59
  slug: sphinxhq-com-context
layout: provider
mcp_servers:
- description: Official hosted remote MCP server from Sphinx that lets Claude, Cursor and other assistants search, review and create compliance cases, checks, customers and documents, screen names, trial-run draft c
  name: Sphinx MCP Server
  slug: sphinx-mcp-server
modified: '2026-12-09'
name: Sphinx
nav: Providers
network: true
overview: 'Sphinx publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Cases API, Checks API, Customers API, and 3 more. Tagged areas include Company, Compliance, Financial Crime, KYC, and KYB.


  The Sphinx catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sphinx''s developer surface includes authentication, documentation, getting-started guide, API reference, sandbox, engineering blog, and 34 more developer resources.'
plans:
- name: Sphinx Plans Pricing
  plan_count: 0
  slug: sphinxhq-com-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: Sphinx Rate Limits
  slug: sphinxhq-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Sphinx API Rules
  rule_count: 54
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 3
  slug: sphinxhq-com-rules
score:
  band: developing
  composite: 52.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 15.1
      score: 26.4
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 47.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.58
  coverage:
    artifact_dirs: 27
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 68.0
    developer_ergonomics: 55.2
    discoverability: 76.7
    operational_transparency: 7.1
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
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Sphinx Authentication
  slug: sphinxhq-com-authentication
  summary_line: http/oauth2-client-credentials · 1 scheme
- kind: domain-security
  name: Sphinx Domain Security
  slug: sphinxhq-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: bulk-case-operations
  slug: sphinxhq-com-bulk-case-operations
  url: https://artifacts.apis.io/sphinxhq-com/skills/sphinxhq-com-bulk-case-operations.md
- name: manage-customers
  slug: sphinxhq-com-manage-customers
  url: https://artifacts.apis.io/sphinxhq-com/skills/sphinxhq-com-manage-customers.md
- name: review-case-checks
  slug: sphinxhq-com-review-case-checks
  url: https://artifacts.apis.io/sphinxhq-com/skills/sphinxhq-com-review-case-checks.md
- name: screen-a-customer
  slug: sphinxhq-com-screen-a-customer
  url: https://artifacts.apis.io/sphinxhq-com/skills/sphinxhq-com-screen-a-customer.md
- name: sphinx
  slug: sphinxhq-com-sphinx-provider-skill
  url: https://artifacts.apis.io/sphinxhq-com/skills/sphinxhq-com-sphinx-provider-skill.md
slug: sphinxhq-com
tags:
- Company
- Compliance
- Financial Crime
- KYC
- KYB
- AI Agents
- Fintech
- Sanctions Screening
- Fraud Prevention
website: https://sphinxhq.com/
---
