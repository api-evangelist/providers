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
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://orionsec.io
- group: company
  title: ''
  type: Blog
  url: https://orionsec.io/blog
- group: start
  title: ''
  type: SignUp
  url: https://orionsec.io/book-a-demo
- group: start
  title: ''
  type: Login
  url: https://app.orionsec.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://orionsec.io/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://orionsec.io/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/orionsec/security/orionsec-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/orionsec-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.orionsec.io/
- group: auth
  href: https://artifacts.apis.io/orionsec/security/orionsec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orionsec-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/orionsec/terms/orionsec-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/orionsec-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/orionsec/privacy/orionsec-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/orionsec-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/orionsec/eligibility/orionsec-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/orionsec-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/orionsec/data-license/orionsec-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/orionsec-data-license.yml
created: '2026-07-17'
description: Orionsec (ORION Security) is a data loss prevention (DLP) platform that uses AI-powered, context-aware agents to detect and prevent data exfiltration across endpoints, SaaS, web, cloud, email, on-premises systems, storage, and print. Rather than relying on static policies, ORION analyzes data classification, lineage, identity, environment, and external relationships to cut false positives and deploy in minutes. The company is backed by Norwest Venture Partners and IBM Ventures and maintains a public trust center documenting SOC 2, ISO/IEC 27001, HIPAA, and GDPR posture. As of this profile, Orionsec does not publish a public developer API, reference, or documentation surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/orionsec.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.orionsec.io over HTTP.
  name: Orionsec MCP Server
  slug: orionsec
modified: '2026-07-20'
name: Orionsec
nav: Providers
network: true
overview: 'Orionsec is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Data Loss Prevention, DLP, and Cybersecurity.


  Orionsec''s developer surface includes engineering blog, signup flow, and 11 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 16.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.81
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 16.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/orionsec/orionsec-2026-08-07T190944.png
security:
- kind: domain-security
  name: Orionsec Domain Security
  slug: orionsec-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Orionsec Trust Center
  slug: orionsec-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: orionsec
tags:
- Company
- Security
- Data Loss Prevention
- DLP
- Cybersecurity
- Artificial Intelligence
- Data Protection
- Compliance
website: https://orionsec.io
---
