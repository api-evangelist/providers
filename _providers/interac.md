---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The Interac Hub is an HTTP API that simplifies digital identity verification. Relying parties obtain verified identity data through financial-institution authentication (Interac Verification Service, '
  name: Interac Hub Verification API
  slug: interac-hub-verification-api
artifact_total: 5
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.interac.ca/en/content-category/news/feed/
- group: auth
  href: https://artifacts.apis.io/interac/security/interac-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/interac-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.interac.ca/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://innovation.interac.ca/
- group: docs
  title: ''
  type: Documentation
  url: https://documents.hub-verify.innovation.interac.ca/docs/welcome
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Interac
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/interac-corp/
- group: company
  title: ''
  type: Blog
  url: https://www.interac.ca/en/content-category/news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.interac.ca/en/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.interac.ca/en/legal/
- group: start
  title: ''
  type: GettingStarted
  url: https://documents.hub-verify.innovation.interac.ca/docs/quick-start-guide
- group: operate
  title: ''
  type: Support
  url: https://innovation.interac.ca/support/
- group: agent
  href: https://artifacts.apis.io/interac/well-known/interac-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/interac-well-known.yml
- group: auth
  href: https://artifacts.apis.io/interac/authentication/interac-authentication.yml
  title: ''
  type: Authentication
  url: authentication/interac-authentication.yml
- group: auth
  href: https://artifacts.apis.io/interac/scopes/interac-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/interac-scopes.yml
- group: design
  href: https://artifacts.apis.io/interac/conformance/interac-conformance.yml
  title: ''
  type: Conformance
  url: conformance/interac-conformance.yml
- group: design
  href: https://artifacts.apis.io/interac/errors/interac-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/interac-problem-types.yml
- group: design
  href: https://artifacts.apis.io/interac/lifecycle/interac-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/interac-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/interac/conventions/interac-conventions.yml
  title: ''
  type: Conventions
  url: conventions/interac-conventions.yml
- group: start
  href: https://artifacts.apis.io/interac/sandbox/interac-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/interac-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/interac/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/interac/llms/interac-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/interac-llms.txt
- group: commercial
  href: https://artifacts.apis.io/interac/terms/interac-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/interac-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/interac/privacy/interac-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/interac-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/interac/eligibility/interac-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/interac-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/interac/ai-preferences/interac-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/interac-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/interac/data-license/interac-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/interac-data-license.yml
created: '2026-07-23'
description: Interac Corp. is Canada's domestic payments and digital verification network, founded in 1984 as the Interac Association and reorganized as a for-profit corporation in 2018 (through the merger of Interac Association and Acxsys). Headquartered in Toronto and owned by a consortium of Canadian financial institutions and payment processors, Interac is shared national payment infrastructure rather than a chartered bank — it has no Schedule I / Schedule II banking charter. It operates the Interac Debit domestic debit network, Interac e-Transfer (used by roughly 88% of Canadians), and Interac verification / digital identity services, connecting 300+ financial institutions and processing on the order of 18.6 million transactions a day. As one of the core Canadian rails alongside Payments Canada, Interac runs the Interac Innovation Hub developer program. Its most openly documented public API surface is the Interac Hub Verification Service, an HTTP identity-verification API built on OAuth
  2.0 and OpenID Connect (Authorization Code Grant with Pushed Authorization Requests); a self-serve sandbox is available through the Hub Verification developer portal, while full production access and other products (Business Request Money, Interac Direct) are partner-gated behind a commercial relationship with an issuing financial institution.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-10-06'
name: Interac
nav: Providers
network: true
overview: 'Interac is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Payments, Canada, Interac, and Digital Identity.


  Interac''s developer surface includes documentation, engineering blog, getting-started guide, support, authentication, sandbox, and 21 more developer resources.'
random_paper: 22
scopes:
- name: Interac Scopes
  scope_count: 3
  slug: interac-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: thin
  composite: 30.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.29
      facet: regulatory
      mean: 20.4
      score: 29.0
      weight: 0.15
    base: 29.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.7
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 30.7
  provenance:
    conformance: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/interac/interac-2026-07-25T222655.png
security:
- kind: authentication
  name: Interac Authentication
  slug: interac-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Interac Domain Security
  slug: interac-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Verify a user's identity with the Interac Hub
  slug: interac-verify-identity
  url: https://artifacts.apis.io/interac/skills/interac-verify-identity.md
slug: interac
tags:
- Financial Services
- Payments
- Canada
- Interac
- Digital Identity
- Verification
- Open Banking
- Consumer-Driven Banking
- Infrastructure
website: https://www.interac.ca/
---
