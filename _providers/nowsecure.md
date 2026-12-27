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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 7.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for NowSecure platform exposing queries and mutations for mobile security data.
  name: NowSecure GraphQL API
  slug: nowsecure-graphql-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/nowsecure/well-known/nowsecure-bugbop-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nowsecure-bugbop-security.txt
- group: auth
  title: ''
  type: Security
  url: https://bugbop.com/programs/6cd18c88-7066-431b-a595-0d9ec9c94bf4
- group: agent
  href: https://artifacts.apis.io/nowsecure/llms/nowsecure-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nowsecure-llms.txt
- group: auth
  href: https://artifacts.apis.io/nowsecure/well-known/nowsecure-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nowsecure-security.txt
- group: auth
  href: https://artifacts.apis.io/nowsecure/well-known/nowsecure-nowsecure-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nowsecure-nowsecure-security.txt
- group: agent
  href: https://artifacts.apis.io/nowsecure/well-known/nowsecure-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nowsecure-well-known.yml
- group: other
  href: https://artifacts.apis.io/nowsecure/hosts/nowsecure-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nowsecure-hosts.yml
- group: other
  href: https://artifacts.apis.io/nowsecure/vendors/nowsecure-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nowsecure-vendors.yml
- group: build
  href: https://artifacts.apis.io/nowsecure/packages/nowsecure-packages.yml
  title: ''
  type: SDKs
  url: packages/nowsecure-packages.yml
- group: build
  href: https://artifacts.apis.io/nowsecure/packages/nowsecure-packages.yml
  title: ''
  type: Packages
  url: packages/nowsecure-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nowsecure.com/terms-and-conditions/
- group: operate
  title: ''
  type: Support
  url: https://support.nowsecure.com/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nowsecure.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nowsecure.com/legal/privacy-notice/
- group: company
  title: ''
  type: Newsroom
  url: https://www.nowsecure.com/media/
- group: company
  title: ''
  type: Blog
  url: https://www.nowsecure.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nowsecure.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nowsecure
- group: auth
  href: https://artifacts.apis.io/nowsecure/security/nowsecure-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nowsecure-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nowsecure/security/nowsecure-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nowsecure-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nowsecure.com
created: '2026-12-17'
description: NowSecure provides enterprise mobile application security testing, AI‑driven risk governance, and comprehensive mobile DevSecOps solutions. Their platform offers automated static, dynamic, and interactive analysis, integrates with CI/CD pipelines, and delivers actionable remediation guidance for iOS and Android apps. NowSecure serves industries such as finance, healthcare, and retail, helping organizations secure mobile apps against vulnerabilities, supply‑chain risks, and emerging threats like post‑quantum cryptography.
image: https://www.nowsecure.com/wp-content/uploads/2026/09/nowsecure-default-share-card.png
layout: provider
modified: '2026-12-17'
name: NowSecure
nav: Providers
network: true
overview: 'NowSecure is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Mobile Security, Application Security, DevSecOps, Artificial Intelligence, and Enterprise.


  NowSecure''s developer surface includes support, engineering blog, documentation, and 18 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    base: 20.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.03
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 85.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NowSecure Domain Security
  slug: nowsecure-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: NowSecure Vulnerability Disclosure
  slug: nowsecure-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: nowsecure
tags:
- Mobile Security
- Application Security
- DevSecOps
- Artificial Intelligence
- Enterprise
website: https://www.nowsecure.com
---
