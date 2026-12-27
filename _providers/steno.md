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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The private, organization-scoped HTTP API behind Steno's first-party case-management integrations. The Steno-Litify Salesforce managed package is configured with a Steno API URL and an API Key that St
  name: Steno Integration API
  slug: integration-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/steno/security/steno-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/steno-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://steno.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.steno.com/steno-litify-integration
- group: operate
  title: ''
  type: Support
  url: https://help.steno.com/
- group: company
  title: ''
  type: Blog
  url: https://brief.steno.com/
- group: start
  title: ''
  type: Login
  url: https://steno.com/account/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://steno.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://steno.com/privacy
- group: commercial
  title: ''
  type: DataProcessingAgreement
  url: https://steno.com/dpa
- group: operate
  title: ''
  type: StatusPage
  url: https://status.steno.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.steno.com/
- group: auth
  title: ''
  type: Compliance
  url: https://brief.steno.com/soc2-hipaa-compliance
- group: auth
  href: https://artifacts.apis.io/steno/authentication/steno-authentication.yml
  title: ''
  type: Authentication
  url: authentication/steno-authentication.yml
- group: design
  href: https://artifacts.apis.io/steno/lifecycle/steno-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/steno-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/steno/conformance/steno-conformance.yml
  title: ''
  type: Conformance
  url: conformance/steno-conformance.yml
- group: build
  href: https://artifacts.apis.io/steno/packages/steno-packages.yml
  title: ''
  type: Packages
  url: packages/steno-packages.yml
- group: design
  href: https://artifacts.apis.io/steno/components/steno-components.yml
  title: ''
  type: Components
  url: components/steno-components.yml
- group: agent
  href: https://artifacts.apis.io/steno/llms/steno-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/steno-llms.txt
- group: commercial
  href: https://artifacts.apis.io/steno/terms/steno-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/steno-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/steno/privacy/steno-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/steno-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/steno/compliance/steno-compliance.yml
  title: ''
  type: Attestations
  url: compliance/steno-compliance.yml
- group: other
  href: https://artifacts.apis.io/steno/eligibility/steno-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/steno-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/steno/ai-preferences/steno-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/steno-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/steno/data-license/steno-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/steno-data-license.yml
coverage:
  checked: '2026-08-05'
  detail: Steno's API exists and is named on its own status page as "Core API services for Steno platform", but the only way to reach it is a Salesforce AppExchange managed package or a Clio App Directory listing whose key Steno issues per Salesforce Organization ID on request — there is no developer.steno.com or docs.steno.com host at all (both NXDOMAIN) and api.steno.com answers AWS API Gateway {"message":"Forbidden"} on every anonymous spec path.
  evidence:
  - status: 403
    url: https://api.steno.com/openapi.json
  - status: 403
    url: https://api.steno.com/v1/openapi.json
  - status: 200
    url: https://status.steno.com/
  - status: 200
    url: https://help.steno.com/steno-litify-integration
  - status: 404
    url: https://steno.com/llms.txt
  reason: marketplace-only
  state: gated
created: '2026-08-05'
description: 'Steno is a Los Angeles-based legal technology and litigation services company serving more than 1,200 US law firms with court reporting, remote and hybrid depositions, legal videography, interpreting, and record retrieval. Its software products are Steno Connect for Zoom (a videoconferencing and exhibit-handling app purpose-built for remote depositions, hearings, and bench trials), Firm Dashboard (scheduling, job management, file access, invoicing, SAML SSO, MFA, and role-based access control), Transcript Genius (AI-assisted transcript search, summarization, and video clip cutting), and DelayPay deferred-payment financing for plaintiff firms. Steno does not operate a public developer program: its integration surface is distributed through host platforms as a Salesforce AppExchange managed package for Litify, a Clio App Directory listing for Clio Manage, and a Zoom Marketplace app, each authenticated with an organization-scoped API key that Steno issues on request. Steno Connect,
  Firm Dashboard, and Ops are audited SOC 2 Type II and HIPAA by Linford & Company LLP, with posture published at a Vanta-hosted trust center.'
image: https://5816813.fs1.hubspotusercontent-na1.net/hubfs/5816813/Steno_Logo_Square_600x600.png
layout: provider
modified: '2026-08-05'
name: Steno
nav: Providers
network: true
overview: 'Steno is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Legal Tech, Court Reporting, and Depositions.


  Steno''s developer surface includes documentation, support, engineering blog, authentication, and 20 more developer resources.'
random_paper: 33
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 28.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.31
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 29.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa-cpra
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/steno/steno-2026-09-02T160842.png
security:
- kind: authentication
  name: Steno Authentication
  slug: steno-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Steno Domain Security
  slug: steno-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Steno Trust Center
  slug: steno-trust-center
  summary_line: SOC 2 Type II, HIPAA
slug: steno
tags:
- Company
- Legal
- Legal Tech
- Court Reporting
- Depositions
- Litigation Support
- Transcription
- Video
- Artificial Intelligence
- Salesforce
website: https://steno.com/
---
