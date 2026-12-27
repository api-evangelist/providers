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
- description: The Kodem platform API. The service is reachable at https://api.kodemsecurity.com and is fully authenticated — every path returns HTTP 401 with a JSON {"detail":"Unauthorized"} envelope until a creden
  name: Kodem API
  slug: kodem-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.kodemsecurity.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.kodemsecurity.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kodemsecurity.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.kodemsecurity.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kodemsecurity.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kodemsecurity.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.kodemsecurity.com/resources
- group: operate
  title: ''
  type: Support
  url: https://www.kodemsecurity.com/book-a-demo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kodem/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kodemsecurity.com/
- group: auth
  href: https://artifacts.apis.io/kodem/conformance/kodem-conformance.yml
  title: ''
  type: Compliance
  url: conformance/kodem-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kodem/llms/kodem-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kodem-llms.txt
- group: agent
  href: https://artifacts.apis.io/kodem/well-known/kodem-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kodem-well-known.yml
- group: auth
  href: https://artifacts.apis.io/kodem/authentication/kodem-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kodem-authentication.yml
- group: design
  href: https://artifacts.apis.io/kodem/conformance/kodem-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kodem-conformance.yml
- group: design
  href: https://artifacts.apis.io/kodem/lifecycle/kodem-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kodem-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/kodem/security/kodem-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kodem-domain-security.yml
- group: other
  href: https://artifacts.apis.io/kodem/privacy/kodem-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kodem-privacy-policy.yml
created: '2026-07-17'
description: Kodem Security is an AI-native application security platform built on runtime intelligence, founded in 2021 by Aviv Mussinger, Idan Bartura, and Pavel Furman. Kodem connects code analysis, runtime evidence, AI reasoning, and runtime protection into a single system so security teams prioritize and fix what is actually exploitable in production rather than triaging every theoretical finding. The platform spans runtime-powered software composition analysis (SCA) across transitive and OS-level dependencies, native SAST powered by Opengrep with 1,000+ rules plus secrets detection, and Application Detection & Response (ADR) that detects exploit attempts at the application layer without signatures. Its AI layer, Kai, is grounded in function-level runtime evidence to accelerate triage, prioritization, and repository-grounded remediation. Kodem is SOC 2 Type II and deploys across cloud and on-premise environments in about five minutes.
image: https://cdn.prod.website-files.com/63da9726cdbeda469366f7f2/69446ff571232a027ec80a33_kodem-global-opengraph.png
layout: provider
modified: '2026-07-19'
name: Kodem
nav: Providers
network: true
overview: 'Kodem is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Application Security, Runtime Security, and Software Composition Analysis.


  Kodem''s developer surface includes documentation, signup flow, pricing, engineering blog, support, authentication, and 12 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 19.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.53
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 20.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kodem/kodem-2026-07-25T224243.png
security:
- kind: authentication
  name: Kodem Authentication
  slug: kodem-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Kodem Domain Security
  slug: kodem-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: kodem
tags:
- Company
- Cybersecurity
- Application Security
- Runtime Security
- Software Composition Analysis
- Static Analysis
- Vulnerability Management
- DevSecOps
- SBOM
- AI Security
- Developer Tools
website: https://www.kodemsecurity.com/
---
