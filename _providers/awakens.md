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
  band: agent-aware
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: OAuth 2.0 REST API for requesting a consenting user's genetic trait reports from Genomelink. A report is fetched by trait name and population (for example GET /v1/reports/eye-color/?population=europea
  name: Genomelink Developer API
  slug: genomelink-developer-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://genomelink.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://genomelink.io/developers/
- group: start
  title: ''
  type: SignUp
  url: https://genomelink.io/signup/
- group: start
  title: ''
  type: Login
  url: https://genomelink.io/login/
- group: operate
  title: ''
  type: Support
  url: https://genomelink.io/help
- group: company
  title: ''
  type: Blog
  url: https://genomelink.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://genomelink.io/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.genomelink.io/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/genomelink
- group: build
  href: https://artifacts.apis.io/awakens/packages/awakens-packages.yml
  title: ''
  type: Packages
  url: packages/awakens-packages.yml
- group: build
  href: https://artifacts.apis.io/awakens/packages/awakens-packages.yml
  title: ''
  type: SDKs
  url: packages/awakens-packages.yml
- group: auth
  href: https://artifacts.apis.io/awakens/authentication/awakens-authentication.yml
  title: ''
  type: Authentication
  url: authentication/awakens-authentication.yml
- group: auth
  href: https://artifacts.apis.io/awakens/scopes/awakens-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/awakens-scopes.yml
- group: agent
  href: https://artifacts.apis.io/awakens/well-known/awakens-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/awakens-well-known.yml
- group: design
  href: https://artifacts.apis.io/awakens/lifecycle/awakens-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/awakens-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/awakens/conventions/awakens-conventions.yml
  title: ''
  type: Conventions
  url: conventions/awakens-conventions.yml
- group: auth
  href: https://artifacts.apis.io/awakens/security/awakens-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/awakens-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/awakens/mcp/awakens-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/awakens-mcp.yml
- group: agent
  href: https://artifacts.apis.io/awakens/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/awakens/llms/awakens-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/awakens-llms.txt
- group: start
  href: https://artifacts.apis.io/awakens/sandbox/awakens-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/awakens-sandbox.yml
- group: design
  href: https://artifacts.apis.io/awakens/errors/awakens-oauth-errors.yml
  title: ''
  type: ErrorCatalog
  url: errors/awakens-oauth-errors.yml
- group: design
  href: https://artifacts.apis.io/awakens/conformance/awakens-conformance.yml
  title: ''
  type: Conformance
  url: conformance/awakens-conformance.yml
- group: design
  href: https://artifacts.apis.io/awakens/data-model/awakens-data-model.yml
  title: ''
  type: DataModel
  url: data-model/awakens-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/awakens/terms/awakens-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/awakens-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/awakens/privacy/awakens-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/awakens-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/awakens/eligibility/awakens-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/awakens-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/awakens/ai-preferences/awakens-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/awakens-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/awakens/data-license/awakens-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/awakens-data-license.yml
created: '2026-07-17'
description: AWAKENS (operating the consumer product Genomelink at genomelink.io) is a personal-genomics company that lets people upload the raw DNA data they exported from AncestryDNA, 23andMe, or MyHeritage and receive additional ancestry, trait, nutrition, and wellness reports interpreted from a knowledge base of 100,000+ SNPs across 50+ genetic traits. For developers, AWAKENS published the Genomelink Developer API — an OAuth 2.0 (authorization-code) REST API that lets third-party apps request a user's genetic trait reports (for example eye-color by population) after the user consents, plus an enterprise reports endpoint. Official Python (`genomelink`) and Node.js (`genomelink-node`) SDKs were shipped on PyPI and npm. The public developer API is currently marked "not available" on the developers page, so the artifacts here capture the documented OAuth surface, SDKs, and test credentials from AWAKENS' own first-party sources.
image: https://genomelink.io/favicon.ico
layout: provider
modified: '2026-07-18'
name: AWAKENS
nav: Providers
network: true
overview: 'AWAKENS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Genomics, DNA, Bioinformatics, and Health.


  AWAKENS''s developer surface includes signup flow, support, engineering blog, authentication, sandbox, and 24 more developer resources.'
random_paper: 26
scopes:
- name: AWAKENS Scopes
  scope_count: 0
  slug: awakens-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 12.1
      score: 22.5
      weight: 0.15
    base: 24.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.39
  coverage:
    artifact_dirs: 24
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 43.6
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 26.4
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 22.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/awakens/awakens-2026-07-25T202019.png
security:
- kind: authentication
  name: AWAKENS Authentication
  slug: awakens-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: AWAKENS Domain Security
  slug: awakens-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: Fetch a genetic trait report from Genomelink
  slug: awakens-fetch-report
  url: https://artifacts.apis.io/awakens/skills/awakens-fetch-report.md
slug: awakens
tags:
- Company
- Genomics
- DNA
- Bioinformatics
- Health
- Consumer Genetics
- Ancestry
- OAuth
- Personal Genomics
- Authentication
website: https://genomelink.io
---
