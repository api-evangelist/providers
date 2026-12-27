---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - '{''url'': ''https://agari.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.fortra.com/platform/email-security — a different registrable domain (agari.com -> fortra.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: RESTful JSON API for the Agari Platform, secured with OAuth 2.0 Client Credentials. Provides access to Agari email-security telemetry — alerts, domain tracking, DMARC policy-enforcement reporting, and
  name: Agari Platform API
  slug: agari-platform-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://www.fortra.com/blog
- group: company
  title: ''
  type: Website
  url: https://agari.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.agari.com/agari-platform
- group: docs
  title: ''
  type: Documentation
  url: https://developers.agari.com/agari-platform/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developers.agari.com/agari-platform/reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.agari.com/agari-platform/docs/quick-start
- group: auth
  href: https://artifacts.apis.io/agari/authentication/agari-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agari-authentication.yml
- group: design
  href: https://artifacts.apis.io/agari/conventions/agari-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agari-conventions.yml
- group: design
  href: https://artifacts.apis.io/agari/errors/agari-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agari-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agari/conformance/agari-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agari-conformance.yml
- group: design
  href: https://artifacts.apis.io/agari/lifecycle/agari-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agari-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/agari/security/agari-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agari-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/agari/llms/agari-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agari-llms.txt
created: '2026-07-17'
description: Agari is an email-security provider that pioneered and helped author the DMARC email-authentication standard to protect organizations from phishing, business email compromise (BEC), email spoofing, and brand impersonation. Founded in 2009, Agari was acquired by HelpSystems (now Fortra) in May 2021 and is delivered as Fortra's email-security portfolio, including DMARC Protection / Brand Protection, Phishing Defense, and Phishing Response. The Agari Platform exposes a RESTful JSON API secured with OAuth 2.0 Client Credentials for retrieving security telemetry, auditing users and domains, tracking DMARC policy enforcement, and integrating Agari data into SIEM and SOAR tooling. It was originally backed by Norwest Venture Partners and other venture investors before its acquisition.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/agari.png
layout: provider
modified: '2026-10-06'
name: Agari
nav: Providers
network: true
overview: 'Agari is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email Security, Cybersecurity, DMARC, and Email Authentication.


  Agari''s developer surface includes engineering blog, documentation, API reference, getting-started guide, authentication, and 8 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 19.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.34
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 19.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agari/agari-2026-07-25T181754.png
security:
- kind: authentication
  name: Agari Authentication
  slug: agari-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Agari Domain Security
  slug: agari-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: agari
tags:
- Company
- Email Security
- Cybersecurity
- DMARC
- Email Authentication
- Phishing
- Anti-Phishing
- Brand Protection
- REST
website: https://agari.com
---
