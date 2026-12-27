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
    mcp_server: platform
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
  score: 20.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://qizsecurity.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://qizsecurity.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://qizsecurity.com/terms-of-use
- group: start
  title: ''
  type: SignUp
  url: https://qizsecurity.com/book-a-demo
- group: auth
  href: https://artifacts.apis.io/qiz-security/security/qiz-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qiz-security-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/qiz-security/llms/qiz-security-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qiz-security-llms.txt
- group: commercial
  href: https://artifacts.apis.io/qiz-security/terms/qiz-security-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/qiz-security-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/qiz-security/privacy/qiz-security-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/qiz-security-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/qiz-security/eligibility/qiz-security-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/qiz-security-eligibility.yml
created: '2026-07-17'
description: QIZ Security is a cybersecurity company delivering a cryptography management platform for quantum-safe security. The platform helps organizations discover, prioritize, remediate, and govern their cryptographic assets across on-premises and cloud environments, making hidden cryptography visible and preparing them for post-quantum cryptography (PQC) adoption. Founded by experts in cybersecurity, networking, and post-quantum cryptography, QIZ Security is API-first and backed by Bessemer Venture Partners, with offices in Lewes, Delaware (US) and Ra'anana, Israel.
image: https://cdn.prod.website-files.com/68aaf9f3e6a3075a7b880ab8/68c1ca80830ee247690e899e_qiz-logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at qizsecurity.com over HTTP.
  name: Qiz Security MCP Server
  slug: qiz-security
modified: '2026-07-20'
name: Qiz Security
nav: Providers
network: true
overview: 'Qiz Security is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Cryptography, Post-Quantum Cryptography, and Quantum-Safe.


  Qiz Security''s developer surface includes signup flow and 8 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.83
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 12.8
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/qiz-security/qiz-security-2026-09-02T152504.png
security:
- kind: domain-security
  name: Qiz Security Domain Security
  slug: qiz-security-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: qiz-security
tags:
- Company
- Cybersecurity
- Cryptography
- Post-Quantum Cryptography
- Quantum-Safe
- Cryptographic Discovery
- Compliance
- Security
website: https://qizsecurity.com/
---
