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
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: FHIR R4 (v4.3.0) Universal API for Genentech Patient Support Services, documented in the Universal API Implementation Guide. Supports Access Solutions patient enrollment, Copay enrollment, Patient Fou
  name: Genentech Universal API (UAPI)
  slug: genentech-universal-api-uapi
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://www.gene.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.gene.com/s/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.gene.com/s/api-library
- group: docs
  title: ''
  type: APIReference
  url: https://fhir.developer.gene.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.gene.com/s/how-will-this-help-me-or-my-customers
- group: operate
  title: ''
  type: Support
  url: https://developer.gene.com/s/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.gene.com/s/terms-of-use
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Genentech
- group: agent
  href: https://artifacts.apis.io/genentech/well-known/genentech-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/genentech-well-known.yml
- group: auth
  href: https://artifacts.apis.io/genentech/well-known/genentech-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/genentech-security.txt
- group: auth
  href: https://artifacts.apis.io/genentech/authentication/genentech-authentication.yml
  title: ''
  type: Authentication
  url: authentication/genentech-authentication.yml
- group: auth
  href: https://artifacts.apis.io/genentech/scopes/genentech-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/genentech-scopes.yml
- group: design
  href: https://artifacts.apis.io/genentech/conformance/genentech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/genentech-conformance.yml
- group: design
  href: https://artifacts.apis.io/genentech/conventions/genentech-conventions.yml
  title: ''
  type: Conventions
  url: conventions/genentech-conventions.yml
- group: design
  href: https://artifacts.apis.io/genentech/lifecycle/genentech-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/genentech-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/genentech/security/genentech-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/genentech-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.gene.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/genentech/security/genentech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genentech-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/genentech/llms/genentech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/genentech-llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/genentech/openfe_skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/genentech/basicBulk
created: '2026-07-17'
description: Genentech is a biotechnology company founded in 1976 and headquartered in South San Francisco, California, and a member of the Roche Group since 2009. It discovers, develops, manufactures, and commercializes medicines across oncology, immunology, ophthalmology, neuroscience, infectious disease, and rare disease. For developers and health-system integration partners, Genentech operates a public Developer Portal (developer.gene.com) and an Integration Marketplace that exposes FHIR R4 "Universal API" (UAPI) services for Patient Support Services — including Access Solutions patient enrollment, Copay program enrollment, Patient Foundation enrollment, and status query services. Access is registration-based with API keys and an OAuth2 / OpenID Connect authorization surface. Genentech also maintains a large open-source GitHub organization (github.com/Genentech, 150+ repositories) focused on computational biology, genomics, and AI/ML for drug discovery.
image: https://www.gene.com/favicon.ico
layout: provider
modified: '2026-07-19'
name: Genentech
nav: Providers
network: true
overview: 'Genentech is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Healthcare, and Life Sciences.


  Genentech''s developer surface includes documentation, API reference, getting-started guide, support, authentication, and 16 more developer resources.'
random_paper: 25
scopes:
- name: Genentech Scopes
  scope_count: 36
  slug: genentech-scopes
  summary_line: 36 scopes · authorizationCode
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 12.1
      score: 27.9
      weight: 0.15
    base: 20.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.05
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 42.3
    discoverability: 73.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 23.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/genentech/genentech-2026-07-25T215539.png
security:
- kind: authentication
  name: Genentech Authentication
  slug: genentech-authentication
  summary_line: oauth2/openIdConnect/apiKey · 3 schemes
- kind: domain-security
  name: Genentech Domain Security
  slug: genentech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Genentech Vulnerability Disclosure
  slug: genentech-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: genentech
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Healthcare
- Life Sciences
- FHIR
- Patient Support Services
- Drug Discovery
- Genomics
website: https://www.gene.com/
---
