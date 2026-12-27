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
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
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
- acting_count: 1
  human_in_the_loop: 0
  name: Garner Health Agentic Access
  operation_count: 4
  slug: garner-health-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.getgarner.com
  baseurl_source: declared
  description: The Facilities API from Garner Health — 1 operation(s) for facilities.
  name: Garner Health Facilities API
  slug: garner-health-facilities-api
- baseURL: https://api.getgarner.com
  baseurl_source: declared
  description: The Professionals API from Garner Health — 1 operation(s) for professionals.
  name: Garner Health Professionals API
  slug: garner-health-professionals-api
- baseURL: https://api.getgarner.com
  baseurl_source: declared
  description: The Provider Annotations API from Garner Health — 1 operation(s) for provider annotations.
  name: Garner Health Provider Annotations API
  slug: garner-health-provider-annotations-api
- baseURL: https://api.getgarner.com
  baseurl_source: declared
  description: The Providers API from Garner Health — 1 operation(s) for providers.
  name: Garner Health Providers API
  slug: garner-health-providers-api
artifact_total: 14
collections:
- collection_type: open
  name: Garner Health Facilities API
  slug: open-garner-health-facilities-api
- collection_type: open
  name: Garner Health Facilities Professionals API
  slug: open-garner-health-professionals-api
- collection_type: open
  name: Garner Health Facilities Provider Annotations API
  slug: open-garner-health-provider-annotations-api
- collection_type: open
  name: Garner Health Facilities Providers API
  slug: open-garner-health-providers-api
common:
- group: company
  title: ''
  type: Website
  url: https://garnerhealth.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://garnerhealth.redoc.ly
- group: docs
  title: ''
  type: Documentation
  url: https://garnerhealth.redoc.ly
- group: docs
  title: ''
  type: APIReference
  url: https://garnerhealth.redoc.ly
- group: start
  title: ''
  type: GettingStarted
  url: 'https://garnerhealth.redoc.ly/#section/Authentication:'
- group: auth
  href: https://artifacts.apis.io/garner-health/authentication/garner-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/garner-health-authentication.yml
- group: design
  href: https://artifacts.apis.io/garner-health/conventions/garner-health-conventions.yml
  title: ''
  type: Conventions
  url: conventions/garner-health-conventions.yml
- group: design
  href: https://artifacts.apis.io/garner-health/conventions/garner-health-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/garner-health-conventions.yml
- group: design
  href: https://artifacts.apis.io/garner-health/errors/garner-health-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/garner-health-problem-types.yml
- group: design
  href: https://artifacts.apis.io/garner-health/data-model/garner-health-data-model.yml
  title: ''
  type: DataModel
  url: data-model/garner-health-data-model.yml
- group: design
  href: https://artifacts.apis.io/garner-health/lifecycle/garner-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/garner-health-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/garner-health/conformance/garner-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/garner-health-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://garnerhealth.com/news/garner-completes-soc-2-type-ii-certification
- group: agent
  href: https://artifacts.apis.io/garner-health/mcp/garner-health-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/garner-health-mcp.yml
- group: agent
  href: https://artifacts.apis.io/garner-health/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/garner-health/agentic-access/garner-health-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/garner-health-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/garner-health/well-known/garner-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/garner-health-well-known.yml
- group: auth
  href: https://artifacts.apis.io/garner-health/security/garner-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/garner-health-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/garner-health/llms/garner-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/garner-health-llms.txt
- group: docs
  href: https://artifacts.apis.io/garner-health/overlays/garner-health-openapi-overlay.yaml
  title: ''
  type: OpenAPIOverlay
  url: overlays/garner-health-openapi-overlay.yaml
- group: company
  title: ''
  type: Blog
  url: https://garnerhealth.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://garnerhealth.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://garnerhealth.com/request-demo
- group: start
  title: ''
  type: Login
  url: https://app.getgarner.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://garnerhealth.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://garnerhealth.com/privacy-policy
- group: other
  href: https://artifacts.apis.io/garner-health/compliance/garner-health-compliance.yml
  title: ''
  type: Attestations
  url: compliance/garner-health-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/garner-health/terms/garner-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/garner-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/garner-health/privacy/garner-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/garner-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/garner-health/eligibility/garner-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/garner-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/garner-health/ai-preferences/garner-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/garner-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/garner-health/data-license/garner-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/garner-health-data-license.yml
created: '2026-07-17'
description: Garner Health is a healthcare technology company that helps members find high-quality, in-network doctors and helps employers, benefits advisors, health plans, and providers improve care quality while lowering healthcare costs. Garner analyzes more than 60 billion de-identified medical records from 320M+ patients and scores providers on 550+ specialty-specific quality and efficiency metrics across 80+ specialties to identify Top Providers. Its provider-recommendation API returns rank-ordered providers, professional and facility detail, and a provider-annotation endpoint over the base host api.getgarner.com, authenticated with OAuth 2.0 client credentials. Garner is SOC 2 Type II certified.
image: https://cdn.prod.website-files.com/6994c8f92ae6b0d756f5e541/69b15a86b59f244f1a4d372e_Open%20graph%20img.png
layout: provider
modified: '2026-07-19'
name: Garner Health
nav: Providers
network: true
overview: 'Garner Health publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Facilities API, Professionals API, Provider Annotations API, and 1 more. Tagged areas include Company, Healthcare, Health Data, Provider Directory, and Care Navigation.


  The Garner Health catalog on APIs.io includes 1 Spectral governance ruleset.


  Garner Health''s developer surface includes documentation, API reference, getting-started guide, authentication, engineering blog, pricing, signup flow, and 25 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Garner Health API Rules
  rule_count: 52
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 1
  slug: garner-health-rules
score:
  band: developing
  composite: 47.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 12.1
      score: 19.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.26
  coverage:
    artifact_dirs: 32
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 31.8
    contract_quality: 55.7
    developer_ergonomics: 47.1
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 47.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/garner-health/garner-health-2026-07-25T215450.png
security:
- kind: authentication
  name: Garner Health Authentication
  slug: garner-health-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Garner Health Domain Security
  slug: garner-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Find Garner Top Providers near a patient
  slug: garner-health-find-top-providers
  url: https://artifacts.apis.io/garner-health/skills/garner-health-find-top-providers.md
- name: Resolve Garner professional and facility details
  slug: garner-health-resolve-provider-details
  url: https://artifacts.apis.io/garner-health/skills/garner-health-resolve-provider-details.md
slug: garner-health
tags:
- Company
- Healthcare
- Health Data
- Provider Directory
- Care Navigation
- Claims Analytics
- Health Plans
- Employee Benefits
website: https://garnerhealth.com
---
