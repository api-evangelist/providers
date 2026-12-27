---
access_model:
  confidence: low
  label: Free trial
  onboarding: unknown
  pricing: free-trial
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    rate_limit_signal: documented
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
- description: Android SDK from Kaagaz that lets apps add document scanning with on-device scan enhancement, producing single- or multi-page PDF or JPG output. The SDK page advertises free integration with a pay-as-
  name: Kaagaz Document Scanner SDK
  slug: kaagaz-document-scanner-sdk
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/kaagaz/plans/kaagaz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kaagaz-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/kaagaz/hosts/kaagaz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kaagaz-hosts.yml
- group: auth
  href: https://artifacts.apis.io/kaagaz/security/kaagaz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kaagaz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kaagaz.app
- group: company
  title: ''
  type: Blog
  url: https://kaagaz.app/blog
- group: operate
  title: ''
  type: Support
  url: https://kaagaz.app/support-contact
- group: operate
  title: ''
  type: FAQ
  url: https://kaagaz.app/faqs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kaagaz.app/privacy
- group: build
  title: ''
  type: SDKs
  url: https://kaagaz.app/scanning-sdk
- group: other
  title: ''
  type: Leadership
  url: https://kaagaz.app/team
- group: company
  title: ''
  type: Newsroom
  url: https://kaagaz.app/media
- group: company
  title: ''
  type: Careers
  url: https://kaagaz.app/joinus
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kaagazscanner
- group: company
  title: ''
  type: Twitter
  url: https://www.twitter.com/KaagazS
coverage:
  checked: '2026-12-17'
  detail: Kaagaz's only developer offering, the Android Document Scanner SDK at kaagaz.app/scanning-sdk, has no public docs, base URL or contract, and access is requested through an embedded Google Form; pre-flight found no OpenAPI, AsyncAPI, GraphQL or MCP on kaagaz.app, api.kaagaz.app, cloud., dashboard. or posters.kaagaz.app.
  evidence:
  - status: 200
    url: https://kaagaz.app/scanning-sdk
  - status: 200
    url: https://kaagaz.app/scanning-sdk/how-to-get-a-camscanner-sdk-or-camscanner-api
  - status: 200
    url: https://kaagaz.app
  reason: sales-gate
  state: gated
created: '2026-12-17'
description: Kaagaz (Kaagaz Scanner) is an Indian document-scanning company operated by Ordenado Labs Pvt. Ltd. and backed by Y Combinator. Its mobile apps combine a cam scanner, PDF maker and reader, document manager and cloud storage, alongside a QR scanner, poster maker, resume maker and AI travel photo tools. It also offers a Document Scanner SDK for Android apps that performs on-device scan enhancement and produces single- or multi-page PDF/JPG output, aimed at insurance, finance, ed-tech and logistics use cases.
image: https://kaagaz.app/images/kaagaz-square-logo.webp
layout: provider
modified: '2026-12-17'
name: Kaagaz
nav: Providers
network: true
overview: 'Kaagaz is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Document Scanning, PDF, Mobile App, and SDK.


  Kaagaz''s developer surface includes engineering blog, support, FAQ, and 11 more developer resources.'
plans:
- name: Kaagaz Plans Pricing
  plan_count: 1
  slug: kaagaz-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Kaagaz Rate Limits
  slug: kaagaz-rate-limits
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 15.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.75
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 60.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Kaagaz Domain Security
  slug: kaagaz-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: kaagaz
tags:
- Company
- Document Scanning
- PDF
- Mobile App
- SDK
- India
- Y Combinator
website: https://kaagaz.app
---
