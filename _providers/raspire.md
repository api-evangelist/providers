---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/raspire/security/raspire-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/raspire-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://raspire.com/trust
- group: auth
  href: https://artifacts.apis.io/raspire/security/raspire-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/raspire-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://raspire.com/vulnerability-disclosure
- group: company
  title: ''
  type: Website
  url: https://raspire.com/
- group: auth
  href: https://artifacts.apis.io/raspire/security/raspire-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/raspire-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://raspire.com/blog
- group: operate
  title: ''
  type: Support
  url: https://raspire.com/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RASPIRE-inc
- group: agent
  href: https://artifacts.apis.io/raspire/llms/raspire-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/raspire-llms.txt
created: '2026-07-17'
description: Raspire (RASPIRE) provides runtime security for mobile applications, positioning itself as the first line of defense for Android and iOS apps against AI-powered fraud attacks, API abuse, and runtime threats. Developers upload compiled apps (APK/IPA) and Raspire automatically hardens them with anti-fraud protection, app integrity verification, reverse-engineering prevention, and API protection, without requiring changes to application source code. The platform gives security teams real-time visibility into threats and blocks attacks in real time, and can integrate with existing SIEM systems and application monitoring platforms as part of a CI/CD pipeline. Raspire is a Y Combinator company. As surfaced to the API Evangelist network it does not publish a public developer API, OpenAPI specification, or SDKs; this profile captures its identity and probed domain-security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/raspire.png
layout: provider
modified: '2026-08-08'
name: Raspire
nav: Providers
network: true
overview: 'Raspire is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Mobile, Application Security, and Runtime Application Self-Protection.


  Raspire''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 8.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.41
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 8.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/raspire/raspire-2026-09-02T152926.png
security:
- kind: domain-security
  name: Raspire Domain Security
  slug: raspire-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Raspire Vulnerability Disclosure
  slug: raspire-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Raspire Trust Center
  slug: raspire-trust-center
  summary_line: SOC 2, HIPAA
slug: raspire
tags:
- Company
- Security
- Mobile
- Application Security
- Runtime Application Self-Protection
- RASP
- Fraud Prevention
- API Security
website: https://raspire.com/
---
