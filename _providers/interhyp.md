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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.interhyp.de/submission/v2
  baseurl_source: declared
  description: provides endpoints to access to commands sent to the submission API
  name: Interhyp Commands API
  slug: interhyp-commands-api
- baseURL: https://api.interhyp.de/submission/v2
  baseurl_source: declared
  description: access to submission documents
  name: Interhyp Documents API
  slug: interhyp-documents-api
- baseURL: https://api.interhyp.de/submission/v2
  baseurl_source: declared
  description: provides endpoints for financing application resources not associate to a specific financing partner
  name: Interhyp Financing Application API
  slug: interhyp-financing-application-api
- baseURL: https://api.interhyp.de/submission/v2
  baseurl_source: declared
  description: provides basic info about service status and version of the submission API specs used
  name: Interhyp Info API
  slug: interhyp-info-api
- baseURL: https://api.interhyp.de/submission/v2
  baseurl_source: declared
  description: provides endpoints to access submission logbook
  name: Interhyp Logbook API
  slug: interhyp-logbook-api
- baseURL: https://api.interhyp.de/submission/v2
  baseurl_source: declared
  description: provides endpoints for pre-submission resources associated with a specific financing partner
  name: Interhyp Pre Submission Checks API
  slug: interhyp-pre-submission-checks-api
- baseURL: https://api.interhyp.de/submission/v2
  baseurl_source: declared
  description: access to submission protocol
  name: Interhyp Protocol API
  slug: interhyp-protocol-api
- baseURL: https://api.interhyp.de/submission/v2
  baseurl_source: declared
  description: provides endpoints for submission resources associated with a specific financing partner
  name: Interhyp Submissions API
  slug: interhyp-submissions-api
artifact_total: 21
collections:
- collection_type: open
  name: Interhyp Submission commands API
  slug: open-interhyp-commands-api
- collection_type: open
  name: Interhyp Submission commands documents API
  slug: open-interhyp-documents-api
- collection_type: open
  name: Interhyp Submission commands financing-application API
  slug: open-interhyp-financing-application-api
- collection_type: open
  name: Interhyp Submission commands info API
  slug: open-interhyp-info-api
- collection_type: open
  name: Interhyp Submission commands logbook API
  slug: open-interhyp-logbook-api
- collection_type: open
  name: Interhyp Submission commands pre-submission-checks API
  slug: open-interhyp-pre-submission-checks-api
- collection_type: open
  name: Interhyp Submission commands protocol API
  slug: open-interhyp-protocol-api
- collection_type: open
  name: Interhyp Submission commands submissions API
  slug: open-interhyp-submissions-api
common:
- group: other
  href: https://artifacts.apis.io/interhyp/capabilities/interhyp-capability-edges.yml
  title: Interhyp Business Capability Map
  type: CapabilityMap
  url: capabilities/interhyp-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/interhyp/overlays/interhyp-submission-documents-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/interhyp-submission-documents-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ehyphome.de/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.ehyphome.de/products
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.ehyphome.de/first-steps
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.ehyphome.de/changelog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.ehyphome.de/assets/AGB.pdf
- group: start
  title: ''
  type: SignUp
  url: https://www.prohyp.de/partner-werden/
- group: operate
  title: ''
  type: Support
  url: mailto:am@prohyp.de
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Interhyp
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.interhyp.de/datenschutz.html
- group: auth
  href: https://artifacts.apis.io/interhyp/authentication/interhyp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/interhyp-authentication.yml
- group: design
  href: https://artifacts.apis.io/interhyp/conventions/interhyp-conventions.yml
  title: ''
  type: Conventions
  url: conventions/interhyp-conventions.yml
- group: design
  href: https://artifacts.apis.io/interhyp/conventions/interhyp-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/interhyp-conventions.yml
- group: design
  href: https://artifacts.apis.io/interhyp/errors/interhyp-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/interhyp-problem-types.yml
- group: design
  href: https://artifacts.apis.io/interhyp/errors/interhyp-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/interhyp-error-codes.yml
- group: design
  href: https://artifacts.apis.io/interhyp/lifecycle/interhyp-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/interhyp-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/interhyp/lifecycle/interhyp-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/interhyp-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/interhyp/data-model/interhyp-data-model.yml
  title: ''
  type: DataModel
  url: data-model/interhyp-data-model.yml
- group: design
  href: https://artifacts.apis.io/interhyp/conformance/interhyp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/interhyp-conformance.yml
- group: agent
  href: https://artifacts.apis.io/interhyp/mcp/interhyp-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/interhyp-mcp.yml
- group: agent
  href: https://artifacts.apis.io/interhyp/llms/interhyp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/interhyp-llms.txt
- group: auth
  href: https://artifacts.apis.io/interhyp/security/interhyp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/interhyp-domain-security.yml
- group: start
  href: https://artifacts.apis.io/interhyp/sandbox/interhyp-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/interhyp-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/interhyp/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/interhyp/terms/interhyp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/interhyp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/interhyp/privacy/interhyp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/interhyp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/interhyp/eligibility/interhyp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/interhyp-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/interhyp/ai-preferences/interhyp-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/interhyp-ai-preferences.yml
created: '2026-07-17'
description: Interhyp AG is Germany's leading platform for residential mortgage financing (Baufinanzierung), connecting homebuyers and partners with the best financing options by comparing offers from more than 500 loan partners. Through its Developer Studio (developer.ehyphome.de) Interhyp publishes a partner-facing REST API surface — most notably the Submission API — that lets brokers, referrers and platforms integrate mortgage submission workflows, financing applications, documents, logbooks and pre-submission checks directly into their own applications. The API is designed "API First" and "Mobile First", secured with OAuth 2.0 JWT bearer tokens plus an Api-Key header, uses cursor-based pagination, RFC 7807 problem+json error responses and traceId request tracing. Interhyp is part of the ING Group and operates the broker brand Prohyp.
image: https://developer.ehyphome.de/favicon.ico
layout: provider
modified: '2026-07-19'
name: Interhyp
nav: Providers
network: true
overview: 'Interhyp publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Commands API, Documents API, Financing Application API, and 5 more. Tagged areas include Company, Fintech, Mortgage, Lending, and Baufinanzierung.


  The Interhyp catalog on APIs.io includes 1 Spectral governance ruleset.


  Interhyp''s developer surface includes documentation, getting-started guide, changelog, signup flow, support, authentication, sandbox, and 22 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Interhyp API Rules
  rule_count: 67
  severity_counts:
    error: 58
    hint: 0
    info: 2
    warn: 7
  slug: interhyp-rules
score:
  band: developing
  composite: 45.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 20.4
      score: 15.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.27
  coverage:
    artifact_dirs: 31
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 58.9
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 45.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/interhyp/interhyp-2026-07-25T222702.png
security:
- kind: authentication
  name: Interhyp Authentication
  slug: interhyp-authentication
  summary_line: http/apiKey · 2 schemes
- kind: domain-security
  name: Interhyp Domain Security
  slug: interhyp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Manage a mortgage submission
  slug: interhyp-manage-submission
  url: https://artifacts.apis.io/interhyp/skills/interhyp-manage-submission.md
- name: Read a mortgage financing application
  slug: interhyp-read-financing-application
  url: https://artifacts.apis.io/interhyp/skills/interhyp-read-financing-application.md
slug: interhyp
tags:
- Company
- Fintech
- Mortgage
- Lending
- Baufinanzierung
- Real Estate
- Banking
- Germany
- API-First
website: https://developer.ehyphome.de/
---
