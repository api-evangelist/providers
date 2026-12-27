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
- group: company
  title: ''
  type: Website
  url: https://zafran.io
- group: other
  title: ''
  type: Platform
  url: https://www.zafran.io/platform
- group: company
  title: ''
  type: Blog
  url: https://www.zafran.io/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.zafran.io/free-trial
- group: start
  title: ''
  type: Demo
  url: https://www.zafran.io/get-a-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zafran.io/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zafran.io/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zafransecurity
- group: auth
  href: https://artifacts.apis.io/zafran-security/security/zafran-security-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zafran-security-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.zafran.io/
- group: auth
  title: ''
  type: Security
  url: https://www.zafran.io/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/zafran-security/security/zafran-security-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zafran-security-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zafran-security/security/zafran-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zafran-security-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/zafran-security/terms/zafran-security-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zafran-security-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zafran-security/eligibility/zafran-security-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zafran-security-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/zafran-security/data-license/zafran-security-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zafran-security-data-license.yml
created: '2026-07-17'
description: Zafran Security is an AI-native threat exposure management (CTEM) platform for security teams buried in vulnerabilities and manual remediation work. It brings vulnerability findings together across an organization's existing scanners and tools to create a unified view of exposure across the hybrid enterprise, then determines actual exploitability by analyzing runtime presence, internet reachability, and existing compensating controls. Zafran maps vulnerabilities to controls the team already owns to mitigate risk before patching, and its RemOps capability uses generative AI to consolidate overlapping CVEs into a clear get-well plan routed to the right owners through existing ticketing platforms. The platform is delivered as a SaaS product accessed at api.zafran.io behind Descope-based authentication with API-key access for integrations (Axonius, Palo Alto Cortex XSOAR); it does not publish a public developer portal or OpenAPI. Zafran is backed by Menlo Ventures.
image: https://cdn.prod.website-files.com/680f7748aeaac0c97e4b1a7b/683a2e0c6e76020e5ddb494b_zafran-og.png
layout: provider
modified: '2026-07-21'
name: Zafran Security
nav: Providers
network: true
overview: 'Zafran Security is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cybersecurity, Vulnerability Management, and Threat Exposure Management.


  Zafran Security''s developer surface includes engineering blog, signup flow, and 14 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 16.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.19
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 18.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zafran-security/zafran-security-2026-09-02T171422.png
security:
- kind: domain-security
  name: Zafran Security Domain Security
  slug: zafran-security-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Zafran Security Vulnerability Disclosure
  slug: zafran-security-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Zafran Security Trust Center
  slug: zafran-security-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001:2022, ISO/IEC 42001:2023, GDPR, TX-RAMP
slug: zafran-security
tags:
- Company
- Security
- Cybersecurity
- Vulnerability Management
- Threat Exposure Management
- CTEM
- Remediation
- Artificial Intelligence
website: https://zafran.io
---
