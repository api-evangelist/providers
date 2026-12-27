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
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 0
  name: Fincura Agentic Access
  operation_count: 67
  slug: fincura-agentic-access
  summary_line: 67 operations · 29 acting
api_count: 1
apis:
- baseURL: https://api.fincura.com
  baseurl_source: declared
  description: The Api-Key API from Fincura — 1 operation(s) for api-key.
  name: Fincura Api-Key API
  slug: fincura-api-key-api
- baseURL: https://api.fincura.com
  baseurl_source: declared
  description: A record in our system to link financials and analyses to.
  name: Fincura Borrowers API
  slug: fincura-borrowers-api
- baseURL: https://api.fincura.com
  baseurl_source: declared
  description: The DscrAnalysis API from Fincura — 4 operation(s) for dscranalysis.
  name: Fincura DscrAnalysis API
  slug: fincura-dscranalysis-api
- baseURL: https://api.fincura.com
  baseurl_source: declared
  description: DSCR Templates
  name: Fincura DscrTemplate API
  slug: fincura-dscrtemplate-api
- baseURL: https://api.fincura.com
  baseurl_source: declared
  description: Embedded Document Workflows enable a 3rd party user to use the Fincura UI to complete a portion of our document parsing pipeline and then return to the 3rd parties website.
  name: Fincura EmbeddedDocument API
  slug: fincura-embeddeddocument-api
- baseURL: https://api.fincura.com
  baseurl_source: declared
  description: Embedded DSCR Analysis allows an API user to authenticate and embedded previously created DSCR analysis into a 3rd party workflow.
  name: Fincura EmbeddedDscrAnalysis API
  slug: fincura-embeddeddscranalysis-api
- baseURL: https://api.fincura.com
  baseurl_source: declared
  description: Embedded Financials allows an API user to authenticate and embedded borrower financials into a 3rd party workflow.
  name: Fincura EmbeddedFinancials API
  slug: fincura-embeddedfinancials-api
- baseURL: https://api.fincura.com
  baseurl_source: declared
  description: Embedded Global Cashflow Analysis allows an API user to authenticate and embed previously created Global Cashflow analyses into a 3rd party applications.
  name: Fincura EmbeddedGlobalCashflowAnalysis API
  slug: fincura-embeddedglobalcashflowanalysis-api
- baseURL: https://api.fincura.com
  baseurl_source: declared
  description: Files serve as the source input data for our insights engine. They are represented by a `DocumentFile` record.
  name: Fincura Files API
  slug: fincura-files-api
- baseURL: https://api.fincura.com
  baseurl_source: declared
  description: The FinancialStatementSubmission API from Fincura — 1 operation(s) for financialstatementsubmission.
  name: Fincura FinancialStatementSubmission API
  slug: fincura-financialstatementsubmission-api
- baseURL: https://api.fincura.com
  baseurl_source: declared
  description: The GlobalCashflowAnalysis API from Fincura — 5 operation(s) for globalcashflowanalysis.
  name: Fincura GlobalCashflowAnalysis API
  slug: fincura-globalcashflowanalysis-api
- baseURL: https://api.fincura.com
  baseurl_source: declared
  description: The GlobalCashflowTemplate API from Fincura — 1 operation(s) for globalcashflowtemplate.
  name: Fincura GlobalCashflowTemplate API
  slug: fincura-globalcashflowtemplate-api
- baseURL: https://api.fincura.com
  baseurl_source: declared
  description: A Borrower loan record in our system.
  name: Fincura Loans API
  slug: fincura-loans-api
- baseURL: https://api.fincura.com
  baseurl_source: declared
  description: Portfolios allow for grouping Borrowers.
  name: Fincura Portfolios API
  slug: fincura-portfolios-api
- baseURL: https://api.fincura.com
  baseurl_source: declared
  description: Set rules/covenants for your borrowers
  name: Fincura Requirements API
  slug: fincura-requirements-api
- baseURL: https://api.fincura.com
  baseurl_source: declared
  description: Spreading Templates
  name: Fincura SpreadingTemplate API
  slug: fincura-spreadingtemplate-api
- baseURL: https://api.fincura.com
  baseurl_source: declared
  description: '## Supported Events The following are events you can listen to via webhooks. | Event Type | Description | | --------------------------------------------- | -------------------------- | | GlobalCashflo'
  name: Fincura Webhooks API
  slug: fincura-webhooks-api
- baseURL: https://api.fincura.com
  baseurl_source: declared
  description: The Custom Attributes API from Fincura — 2 operation(s) for custom attributes.
  name: Fincura Custom Attributes API
  slug: fincura-custom-attributes-api
- baseURL: https://api.fincura.com
  baseurl_source: declared
  description: The data views API from Fincura — 7 operation(s) for data views.
  name: Fincura data views API
  slug: fincura-data-views-api
- baseURL: https://api.fincura.com
  baseurl_source: declared
  description: The Tenant Settings API from Fincura — 1 operation(s) for tenant settings.
  name: Fincura Tenant Settings API
  slug: fincura-tenant-settings-api
arazzos:
- description: Creates a borrower, uploads a financial document for automated spreading, retrieves the normalized data view, then runs a DSCR analysis and downloads it.
  name: Spread a borrower financial statement and run DSCR analysis
  slug: fincura-spread-and-analyze
artifact_total: 49
asyncapis:
- description: ''
  name: Fincura Webhooks
  slug: fincura-webhooks
collections:
- collection_type: open
  name: Automated Spreading and Analysis Api-Key API
  slug: open-fincura-api-key-api
- collection_type: open
  name: Automated Spreading and Analysis Api-Key Borrowers API
  slug: open-fincura-borrowers-api
- collection_type: open
  name: Automated Spreading and Analysis Api-Key CustomAttributes API
  slug: open-fincura-customattributes-api
- collection_type: open
  name: Automated Spreading and Analysis Api-Key DataViews API
  slug: open-fincura-dataviews-api
- collection_type: open
  name: Automated Spreading and Analysis Api-Key DscrAnalysis API
  slug: open-fincura-dscranalysis-api
- collection_type: open
  name: Automated Spreading and Analysis Api-Key DscrTemplate API
  slug: open-fincura-dscrtemplate-api
- collection_type: open
  name: Automated Spreading and Analysis Api-Key EmbeddedDocument API
  slug: open-fincura-embeddeddocument-api
- collection_type: open
  name: Automated Spreading and Analysis Api-Key EmbeddedDscrAnalysis API
  slug: open-fincura-embeddeddscranalysis-api
- collection_type: open
  name: Automated Spreading and Analysis Api-Key EmbeddedFinancials API
  slug: open-fincura-embeddedfinancials-api
- collection_type: open
  name: Automated Spreading and Analysis Api-Key EmbeddedGlobalCashflowAnalysis API
  slug: open-fincura-embeddedglobalcashflowanalysis-api
- collection_type: open
  name: Automated Spreading and Analysis Api-Key Files API
  slug: open-fincura-files-api
- collection_type: open
  name: Automated Spreading and Analysis Api-Key FinancialStatementSubmission API
  slug: open-fincura-financialstatementsubmission-api
- collection_type: open
  name: Automated Spreading and Analysis Api-Key GlobalCashflowAnalysis API
  slug: open-fincura-globalcashflowanalysis-api
- collection_type: open
  name: Automated Spreading and Analysis Api-Key GlobalCashflowTemplate API
  slug: open-fincura-globalcashflowtemplate-api
- collection_type: open
  name: Automated Spreading and Analysis Api-Key Loans API
  slug: open-fincura-loans-api
- collection_type: open
  name: Automated Spreading and Analysis Api-Key Portfolios API
  slug: open-fincura-portfolios-api
- collection_type: open
  name: Automated Spreading and Analysis Api-Key Requirements API
  slug: open-fincura-requirements-api
- collection_type: open
  name: Automated Spreading and Analysis Api-Key SpreadingTemplate API
  slug: open-fincura-spreadingtemplate-api
- collection_type: open
  name: Automated Spreading and Analysis Api-Key TenantSettings API
  slug: open-fincura-tenantsettings-api
- collection_type: open
  name: Automated Spreading and Analysis Api-Key Webhooks API
  slug: open-fincura-webhooks-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.abrigo.com/feed/
- group: other
  href: https://artifacts.apis.io/fincura/capabilities/fincura-capability-edges.yml
  title: Fincura Business Capability Map
  type: CapabilityMap
  url: capabilities/fincura-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/fincura/overlays/fincura-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fincura-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/fincura/agentic-access/fincura-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fincura-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fincura/security/fincura-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fincura-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fincura/authentication/fincura-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fincura-authentication.yml
- group: build
  href: https://artifacts.apis.io/fincura/packages/fincura-packages.yml
  title: ''
  type: Packages
  url: packages/fincura-packages.yml
- group: build
  href: https://artifacts.apis.io/fincura/packages/fincura-packages.yml
  title: ''
  type: SDKs
  url: packages/fincura-packages.yml
- group: agent
  href: https://artifacts.apis.io/fincura/mcp/fincura-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/fincura-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fincura/llms/fincura-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fincura-llms.txt
- group: design
  href: https://artifacts.apis.io/fincura/conformance/fincura-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fincura-conformance.yml
- group: design
  href: https://artifacts.apis.io/fincura/errors/fincura-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fincura-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fincura/lifecycle/fincura-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fincura-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fincura/conventions/fincura-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fincura-conventions.yml
- group: design
  href: https://artifacts.apis.io/fincura/components/fincura-components.yml
  title: ''
  type: Components
  url: components/fincura-components.yml
- group: design
  href: https://artifacts.apis.io/fincura/data-model/fincura-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fincura-data-model.yml
- group: design
  href: https://artifacts.apis.io/fincura/asyncapi/fincura-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fincura-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/fincura/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fincura/arazzo/fincura-spread-and-analyze.yml
  title: Spread a borrower financial statement and run DSCR analysis
  type: Arazzo
  url: arazzo/fincura-spread-and-analyze.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fincura
- group: start
  title: ''
  type: Login
  url: https://app.fincura.com/
- group: company
  title: ''
  type: Website
  url: https://www.abrigo.com/
created: '2026-07-17'
description: Fincura (now part of Abrigo) provides automated financial statement spreading and credit analysis for banks, credit unions, and other lenders. Its Automated Spreading and Analysis API ingests borrower financial documents (PDF, Excel, and images), spreads them into normalized data views, and runs debt-service-coverage-ratio (DSCR) and global cashflow analyses. The REST API (v1) covers borrowers, loans, portfolios, document files, data views, spreading/DSCR/global-cashflow templates, financial requirements, custom attributes, embeddable workflow UIs, and HMAC-signed webhooks. Authentication is a bearer JWT API key issued per Fincura user account. Originally a Techstars-backed startup, Fincura was acquired by Abrigo.
image: https://avatars.githubusercontent.com/u/71975225?v=4
layout: provider
modified: '2026-10-06'
name: Fincura
nav: Providers
network: true
overview: 'Fincura publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Api-Key API, Borrowers API, DscrAnalysis API, and 17 more. Tagged areas include Financial Services, Lending, Credit Analysis, Financial Spreading, and Banking.


  The Fincura catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Fincura''s developer surface includes authentication and 21 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Fincura API Rules
  rule_count: 54
  severity_counts:
    error: 47
    hint: 0
    info: 2
    warn: 5
  slug: fincura-rules
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 16.6
      score: 12.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.04
  coverage:
    artifact_dirs: 27
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 51.1
    developer_ergonomics: 27.3
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 30.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fincura/fincura-2026-07-25T214509.png
security:
- kind: authentication
  name: Fincura Authentication
  slug: fincura-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Fincura Domain Security
  slug: fincura-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Run a DSCR analysis for a borrower
  slug: fincura-run-dscr-analysis
  url: https://artifacts.apis.io/fincura/skills/fincura-run-dscr-analysis.md
- name: Spread a borrower financial statement
  slug: fincura-spread-financial-statement
  url: https://artifacts.apis.io/fincura/skills/fincura-spread-financial-statement.md
- name: Subscribe to Fincura webhook events
  slug: fincura-subscribe-webhooks
  url: https://artifacts.apis.io/fincura/skills/fincura-subscribe-webhooks.md
slug: fincura
tags:
- Financial Services
- Lending
- Credit Analysis
- Financial Spreading
- Banking
- Fintech
- Underwriting
- Company
website: https://www.abrigo.com/
---
