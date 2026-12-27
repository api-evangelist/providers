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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 16.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.truveta.com/
- group: company
  title: ''
  type: Blog
  url: https://www.truveta.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.truveta.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.truveta.com/privacy-notice/
- group: start
  title: ''
  type: Login
  url: https://studio.truveta.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TruvetaPublic
- group: auth
  title: ''
  type: Compliance
  url: https://trust.truveta.com/
- group: agent
  href: https://artifacts.apis.io/truveta/llms/truveta-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/truveta-llms.txt
- group: agent
  href: https://artifacts.apis.io/truveta/well-known/truveta-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/truveta-well-known.yml
- group: auth
  href: https://artifacts.apis.io/truveta/authentication/truveta-authentication.yml
  title: ''
  type: Authentication
  url: authentication/truveta-authentication.yml
- group: auth
  href: https://artifacts.apis.io/truveta/scopes/truveta-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/truveta-scopes.yml
- group: design
  href: https://artifacts.apis.io/truveta/conformance/truveta-conformance.yml
  title: ''
  type: Conformance
  url: conformance/truveta-conformance.yml
- group: build
  href: https://artifacts.apis.io/truveta/packages/truveta-packages.yml
  title: ''
  type: Packages
  url: packages/truveta-packages.yml
- group: build
  href: https://artifacts.apis.io/truveta/cli/truveta-cli.yml
  title: ''
  type: CLI
  url: cli/truveta-cli.yml
- group: auth
  href: https://artifacts.apis.io/truveta/security/truveta-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/truveta-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/truveta/security/truveta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/truveta-domain-security.yml
- group: other
  href: https://artifacts.apis.io/truveta/privacy/truveta-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/truveta-privacy-policy.yml
coverage:
  checked: '2026-08-05'
  detail: Truveta ships no developer surface at all — developer.truveta.com and docs.truveta.com do not resolve, and the only product entry point, studio.truveta.com, 302s straight into an Auth0 universal login at login.truveta.com, so the API reference (if one exists) requires a signed health-system or life-science subscription to reach.
  evidence:
  - status: 302
    url: https://studio.truveta.com/
  - status: 0
    url: https://developer.truveta.com/
  - status: 0
    url: https://docs.truveta.com/
  - status: 404
    url: https://api.truveta.com/openapi.json
  reason: customer-only-docs
  state: gated
created: '2026-08-05'
description: 'Truveta is a health-system-led data and analytics company founded in 2020 and headquartered in Bellevue, Washington, jointly owned by 30 US health systems. It aggregates daily-updated, de-identified electronic health record data covering more than 120 million US patients, links it with claims, mortality and genomic data, and delivers it as regulatory-grade real-world evidence through Truveta Data and Truveta Studio, a HIPAA-compliant analytics workspace combining serverless SQL with Jupyter notebooks in R and Python. The Truveta Language Model normalizes unstructured clinical text into research-ready concepts, and the Truveta Genome Project links de-identified genetic data to the same longitudinal records. Truveta publishes no public API, developer portal or machine-readable specification: Truveta Studio is reachable only through an authenticated customer tenant at studio.truveta.com.'
image: https://www.truveta.com/wp-content/uploads/2025/01/Truveta-home-featured-image-1.png
layout: provider
modified: '2026-08-05'
name: Truveta
nav: Providers
network: true
overview: 'Truveta is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health Data, Electronic Health Records, and Real-World Evidence.


  Truveta''s developer surface includes engineering blog, support, authentication, CLI, and 13 more developer resources.'
random_paper: 19
scopes:
- name: Truveta Scopes
  scope_count: 14
  slug: truveta-scopes
  summary_line: 14 scopes · authorizationCode/clientCredentials/deviceCode
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 12.1
      score: 23.7
      weight: 0.15
    base: 21.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.91
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 22.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 23.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/truveta/truveta-2026-09-02T164431.png
security:
- kind: authentication
  name: Truveta Authentication
  slug: truveta-authentication
  summary_line: openIdConnect/oauth2 · 2 schemes
- kind: domain-security
  name: Truveta Domain Security
  slug: truveta-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Truveta Trust Center
  slug: truveta-trust-center
  summary_line: HITRUST R2, ISO/IEC 27001, ISO/IEC 27018:2019, ISO/IEC 27701, SOC 2 Type 2
slug: truveta
tags:
- Company
- Healthcare
- Health Data
- Electronic Health Records
- Real-World Evidence
- Clinical Research
- Life Sciences
- Genomics
- Analytics
- Artificial Intelligence
- Data Platform
website: https://www.truveta.com/
---
