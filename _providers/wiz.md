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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for querying and managing cloud security inventory, issues, vulnerabilities, misconfigurations, identities, controls, and reports across the Wiz security graph. Authentication uses OAuth 2
  name: Wiz GraphQL API
  slug: graphql-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/wiz/security/wiz-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/wiz-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/wiz/security/wiz-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wiz-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wiz/security/wiz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wiz-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wizsecurity
- group: company
  title: ''
  type: Website
  url: https://www.wiz.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.wiz.io
- group: start
  title: ''
  type: Signup
  url: https://www.wiz.io/demo
- group: commercial
  title: ''
  type: Pricing
  url: https://www.wiz.io/pricing
- group: learn
  title: ''
  type: Academy
  url: https://www.wiz.io/academy
- group: company
  title: ''
  type: Blog
  url: https://www.wiz.io/blog/rss.xml
created: '2026-05-11'
description: Wiz is a cloud-native application protection platform (CNAPP) that provides agentless security across AWS, Azure, GCP, Kubernetes, and containers, covering CSPM, CWPP, CIEM, vulnerability management, DSPM, and threat detection in a unified security graph. The Wiz GraphQL API exposes inventory, issues, vulnerabilities, configurations, and reporting using OAuth 2.0 client credentials authentication.
graphqls:
- description: GraphQL API for querying and managing cloud security inventory, issues, vulnerabilities, misconfigurations, identities, controls, and reports across the Wiz security graph. Authentication uses OAuth 2
  name: Wiz GraphQL API
  slug: wiz-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wiz.png
layout: provider
modified: '2026-05-11'
name: Wiz
nav: Providers
network: true
overview: 'Wiz is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud Security, CNAPP, CSPM, Vulnerability Management, and Cloud-Native.


  Wiz''s developer surface includes documentation, signup flow, pricing, academy / training, engineering blog, and 5 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 15.1
      score: 19.1
      weight: 0.15
    base: 15.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.66
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 15.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wiz/wiz-2026-06-20T201539.png
security:
- kind: domain-security
  name: Wiz Domain Security
  slug: wiz-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Wiz Vulnerability Disclosure
  slug: wiz-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Wiz Trust Center
  slug: wiz-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, HIPAA, FedRAMP, CSA STAR
slug: wiz
tags:
- Cloud Security
- CNAPP
- CSPM
- Vulnerability Management
- Cloud-Native
- DevSecOps
- Security
website: https://www.wiz.io
---
