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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The product API behind the Mitiga cloud detection and response platform. The host is live and fronted by a Kong gateway, and it publishes an anonymous RFC 8414 authorization-server metadata document, '
  name: Mitiga Platform API
  slug: mitiga-platform-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/mitiga/security/mitiga-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mitiga-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mitiga.io/
- group: company
  title: ''
  type: Blog
  url: https://www.mitiga.io/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.mitiga.io/blog/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mitiga
- group: start
  title: ''
  type: Login
  url: https://mitiga.cloud/
- group: operate
  title: ''
  type: Support
  url: https://www.mitiga.io/company
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mitiga.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mitiga.io/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://trust.mitiga.io/
- group: auth
  href: https://artifacts.apis.io/mitiga/security/mitiga-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mitiga-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/mitiga/llms/mitiga-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mitiga-llms.txt
- group: agent
  href: https://artifacts.apis.io/mitiga/well-known/mitiga-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mitiga-well-known.yml
- group: auth
  href: https://artifacts.apis.io/mitiga/authentication/mitiga-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mitiga-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mitiga/scopes/mitiga-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mitiga-scopes.yml
- group: design
  href: https://artifacts.apis.io/mitiga/conformance/mitiga-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mitiga-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/mitiga/terms/mitiga-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mitiga-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mitiga/privacy/mitiga-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mitiga-privacy-policy.yml
created: '2026-08-04'
description: 'Mitiga is a cloud and SaaS security company built around what it calls Zero-Impact Breach Prevention — an AI-native Cloud Detection and Response (CDR) platform that ingests, normalizes and retains activity logs from roughly 100 cloud, SaaS, identity and AI platforms in a Cloud Security Data Lake with 1,000+ days of forensic retention, then detects, investigates and helps contain active attacks. The company was founded by cloud incident responders and sells 24/7 managed cloud detection and response, managed threat hunting, and emergency cloud and SaaS incident response alongside the platform, with Helios AI as its AI SOC analyst layer. Monitoring is agentless and API-based: Mitiga is a heavy consumer of other providers'' APIs rather than a publisher of a public developer program. Its own product API runs at api.mitiga.cloud behind a Kong gateway and an Auth0 OAuth 2.0 authorization server, but no public reference or machine-readable contract is published.'
image: https://cdn.prod.website-files.com/68b741896c644c7106024a46/68e43e28a7c652f90cd2024c_Mitiga-Open-Grpah.png
layout: provider
modified: '2026-08-04'
name: Mitiga
nav: Providers
network: true
overview: 'Mitiga is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cloud Security, SaaS Security, and Cloud Detection and Response.


  Mitiga''s developer surface includes engineering blog, support, authentication, and 15 more developer resources.'
random_paper: 35
scopes:
- name: Mitiga Scopes
  scope_count: 14
  slug: mitiga-scopes
  summary_line: 14 scopes · authorizationCode/clientCredentials/deviceCode
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.44
      facet: regulatory
      mean: 15.1
      score: 31.4
      weight: 0.15
    base: 23.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.07
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 26.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mitiga/mitiga-2026-08-07T183806.png
security:
- kind: authentication
  name: Mitiga Authentication
  slug: mitiga-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Mitiga Domain Security
  slug: mitiga-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Mitiga Trust Center
  slug: mitiga-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001, ISO/IEC 27001:2022, CSA STAR Level 1, HIPAA, GDPR, CCPA, Microsoft SSPA, AWS Qualified Software
slug: mitiga
tags:
- Company
- Security
- Cloud Security
- SaaS Security
- Cloud Detection and Response
- Incident Response
- Threat Detection
- Identity Security
- Managed Security Services
- Artificial Intelligence
website: https://www.mitiga.io/
---
