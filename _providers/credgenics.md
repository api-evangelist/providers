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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Credgenics Agentic Access
  operation_count: 7
  slug: credgenics-agentic-access
  summary_line: 7 operations · 5 acting
api_count: 1
apis:
- baseURL: https://apiprod.credgenics.com
  baseurl_source: declared
  description: Client-credentials access-token exchange.
  name: Credgenics Authentication API
  slug: credgenics-authentication-api
- baseURL: https://apiprod.credgenics.com
  baseurl_source: declared
  description: Customer and transaction ingestion for credit-line products.
  name: Credgenics Credit Line API
  slug: credgenics-credit-line-api
- baseURL: https://apiprod.credgenics.com
  baseurl_source: declared
  description: Loan and payment ingestion and retrieval.
  name: Credgenics Lending API
  slug: credgenics-lending-api
artifact_total: 13
asyncapis:
- description: ''
  name: Credgenics Webhooks
  slug: credgenics-webhooks
collections:
- collection_type: open
  name: Credgenics Recovery Authentication API
  slug: open-credgenics-authentication-api
- collection_type: open
  name: Credgenics Recovery Authentication Credit Line API
  slug: open-credgenics-credit-line-api
- collection_type: open
  name: Credgenics Recovery Authentication Lending API
  slug: open-credgenics-lending-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.credgenics.com/feed/
- group: company
  title: ''
  type: Website
  url: https://www.credgenics.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.credgenics.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.credgenics.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.credgenics.com/#getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.credgenics.com/#getting-started
- group: company
  title: ''
  type: Blog
  url: https://blog.credgenics.com/
- group: start
  title: ''
  type: Login
  url: https://app.credgenics.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.credgenics.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.credgenics.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/credgenics
- group: auth
  title: ''
  type: Compliance
  url: https://www.credgenics.com/security
- group: auth
  href: https://artifacts.apis.io/credgenics/security/credgenics-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/credgenics-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/credgenics/authentication/credgenics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/credgenics-authentication.yml
- group: agent
  href: https://artifacts.apis.io/credgenics/agentic-access/credgenics-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/credgenics-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/credgenics/security/credgenics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/credgenics-domain-security.yml
- group: design
  href: https://artifacts.apis.io/credgenics/conventions/credgenics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/credgenics-conventions.yml
- group: design
  href: https://artifacts.apis.io/credgenics/errors/credgenics-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/credgenics-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/credgenics/well-known/credgenics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/credgenics-well-known.yml
- group: design
  href: https://artifacts.apis.io/credgenics/lifecycle/credgenics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/credgenics-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/credgenics/conformance/credgenics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/credgenics-conformance.yml
- group: design
  href: https://artifacts.apis.io/credgenics/asyncapi/credgenics-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/credgenics-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/credgenics/mcp/credgenics-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/credgenics-mcp.yml
- group: agent
  href: https://artifacts.apis.io/credgenics/llms/credgenics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/credgenics-llms.txt
- group: design
  href: https://artifacts.apis.io/credgenics/data-model/credgenics-data-model.yml
  title: ''
  type: DataModel
  url: data-model/credgenics-data-model.yml
- group: other
  href: https://artifacts.apis.io/credgenics/overlays/credgenics-recovery-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/credgenics-recovery-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/credgenics/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/credgenics/terms/credgenics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/credgenics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/credgenics/privacy/credgenics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/credgenics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/credgenics/eligibility/credgenics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/credgenics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/credgenics/ai-preferences/credgenics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/credgenics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/credgenics/data-license/credgenics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/credgenics-data-license.yml
created: '2026-07-17'
description: Credgenics is an AI-powered debt collection and loan recovery SaaS platform used by banks, NBFCs, housing-finance companies, microfinance institutions, fintechs and asset-reconstruction companies (primarily in India). Its REST Recovery API lets lenders push loan, customer, payment and transaction data into the platform and read collections status, DPD and penalties back, alongside digital communications, a GenAI voicebot (Swara), predictive dialing (DialNext), field collections (CG Collect), litigation management, online dispute resolution and the Billzy loan-repayment payments product. Authentication is a client-credentials exchange returning a short-lived `authenticationtoken`; every request carries the tenant `company_id`.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/credgenics.png
layout: provider
modified: '2026-10-06'
name: Credgenics
nav: Providers
network: true
overview: 'Credgenics publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Authentication API, Credit Line API, and Lending API. Tagged areas include Company, Enterprise, Financial Services, Debt Collection, and Loan Recovery.


  The Credgenics catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Credgenics'' developer surface includes documentation, API reference, getting-started guide, engineering blog, authentication, and 27 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Credgenics API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: credgenics-rules
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.25
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 31.8
    contract_quality: 22.7
    developer_ergonomics: 15.7
    discoverability: 73.2
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 33.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/credgenics/credgenics-2026-07-25T210716.png
security:
- kind: authentication
  name: Credgenics Authentication
  slug: credgenics-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Credgenics Domain Security
  slug: credgenics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Credgenics Trust Center
  slug: credgenics-trust-center
  summary_line: PCI DSS, ISO (certificate displayed; specific ISO standard not named on the page)
skill_count: 1
skills:
- name: Sync a loan and record a payment in Credgenics
  slug: credgenics-loan-collections-sync
  url: https://artifacts.apis.io/credgenics/skills/credgenics-loan-collections-sync.md
slug: credgenics
tags:
- Company
- Enterprise
- Financial Services
- Debt Collection
- Loan Recovery
- Lending
- Collection
- Fintech
- India
website: https://www.credgenics.com/
---
