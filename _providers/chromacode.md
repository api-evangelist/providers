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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The customer-authenticated REST API behind ChromaCode Cloud 6.1, the browser application that decodes HDPCR run files. Observed resource surface includes analyses, assays and assay downloads, batch re
  name: ChromaCode Cloud API
  slug: chromacode-cloud
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.chromacode.com/
- group: operate
  title: ''
  type: Support
  url: https://www.chromacode.com/contact/
- group: start
  title: ''
  type: Login
  url: https://chromacodecloud.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ChromaCodeINC
- group: company
  title: ''
  type: BlogRSS
  url: https://www.chromacode.com/feed/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.chromacode.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.chromacode.com/privacy-policy/
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.chromacode.com/cookie-notice/
- group: auth
  title: ''
  type: Compliance
  url: https://www.chromacode.com/chromacode-cloud/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/chromacode-inc/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/chromacodeinc
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/chromacodeinc/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/chromacode_stock/
- group: agent
  href: https://artifacts.apis.io/chromacode/well-known/chromacode-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chromacode-well-known.yml
- group: other
  href: https://artifacts.apis.io/chromacode/well-known/chromacode-openid-configuration-apps.json
  title: ''
  type: OpenIDConnect
  url: well-known/chromacode-openid-configuration-apps.json
- group: auth
  href: https://artifacts.apis.io/chromacode/authentication/chromacode-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chromacode-authentication.yml
- group: auth
  href: https://artifacts.apis.io/chromacode/scopes/chromacode-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/chromacode-scopes.yml
- group: design
  href: https://artifacts.apis.io/chromacode/conventions/chromacode-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chromacode-conventions.yml
- group: design
  href: https://artifacts.apis.io/chromacode/errors/chromacode-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chromacode-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chromacode/lifecycle/chromacode-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chromacode-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chromacode/conformance/chromacode-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chromacode-conformance.yml
- group: auth
  href: https://artifacts.apis.io/chromacode/security/chromacode-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chromacode-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/chromacode/llms/chromacode-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chromacode-llms.txt
- group: commercial
  href: https://artifacts.apis.io/chromacode/terms/chromacode-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chromacode-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chromacode/privacy/chromacode-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chromacode-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chromacode/compliance/chromacode-compliance.yml
  title: ''
  type: Attestations
  url: compliance/chromacode-compliance.yml
- group: other
  href: https://artifacts.apis.io/chromacode/eligibility/chromacode-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chromacode-eligibility.yml
created: '2026-08-02'
description: 'ChromaCode, Inc. is a Carlsbad, California molecular diagnostics company that applies digital signal processing and data science to standard PCR chemistry. Its High-Definition PCR (HDPCR) platform multiplexes more than four times the targets of conventional digital PCR on existing qPCR and dPCR instruments, with no new hardware, reagents, or workflow. The chemistry is paired with ChromaCode Cloud, a browser-based analysis platform that decodes raw PCR run files into interpreted variant calls, plate and well-level visualizations, and downloadable PDF reports that can be exported to LIMS and third-party reporting systems. Products span oncology tumor profiling (the HDPCR NSCLC panel), minimal residual disease and disease monitoring, transplant rejection, and previously an FDA EUA high-throughput SARS-CoV-2 assay. ChromaCode Cloud is a closed, customer-authenticated SaaS: it runs a REST API at chromacodecloud.com/api behind a Keycloak OpenID Connect identity provider whose discovery
  documents are publicly readable, but ChromaCode publishes no developer portal, OpenAPI definition, SDKs, or public API documentation.'
image: https://www.chromacode.com/wp-content/uploads/2022/07/CC_logo.png
layout: provider
modified: '2026-08-02'
name: ChromaCode
nav: Providers
network: true
overview: 'ChromaCode is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Molecular Diagnostics, Genomics, Oncology, and PCR.


  ChromaCode''s developer surface includes support, authentication, and 25 more developer resources.'
random_paper: 5
scopes:
- name: ChromaCode Scopes
  scope_count: 12
  slug: chromacode-scopes
  summary_line: 12 scopes · authorizationCode/clientCredentials
score:
  band: emerging
  composite: 25.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 12.1
      score: 27.2
      weight: 0.15
    base: 23.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.43
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 25.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    - jurisdiction: US
      standard: hitrust
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chromacode/chromacode-2026-08-07T163339.png
security:
- kind: authentication
  name: ChromaCode Authentication
  slug: chromacode-authentication
  summary_line: openIdConnect/oauth2/mutualTLS · 2 schemes
- kind: domain-security
  name: ChromaCode Domain Security
  slug: chromacode-domain-security
  summary_line: TLSv1.3 · DMARC
slug: chromacode
tags:
- Company
- Molecular Diagnostics
- Genomics
- Oncology
- PCR
- Life Sciences
- Healthcare
- Bioinformatics
- Clinical Diagnostics
- Cloud Software
website: https://www.chromacode.com/
---
