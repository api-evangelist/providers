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
    markdown_negotiation: true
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/native-security/security/native-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/native-security-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://native.security
- group: company
  title: ''
  type: Blog
  url: https://native.security/blog
- group: operate
  title: ''
  type: Support
  url: https://native.security/contact-us
- group: auth
  href: https://artifacts.apis.io/native-security/security/native-security-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/native-security-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.native.security
- group: start
  title: ''
  type: Login
  url: https://app.native.security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://native.security/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://native.security/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/native-security/terms/native-security-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/native-security-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/native-security/privacy/native-security-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/native-security-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/native-security/eligibility/native-security-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/native-security-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/native-security/ai-preferences/native-security-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/native-security-ai-preferences.yml
created: '2026-07-17'
description: Native Security is a cloud security control plane that unifies security posture and enforcement across AWS, Azure, Google Cloud, and OCI. The platform translates security intent expressed in natural language into enforceable architectural controls, shifting teams from reactive detection toward proactive, secure-by-design defense using built-in cloud security primitives. Capabilities include multi-cloud policy enforcement from a single definition, automated organization topology discovery and mapping, architectural segmentation and perimeter enforcement, AI-agent guardrails through architectural boundaries, and compliance automation with audit readiness. Native Security is backed by General Catalyst. As of this profile the company exposes no public developer API, SDK, or OpenAPI surface; product documentation and the application console sit behind authentication.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/native-security.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.native.security over HTTP.
  name: Native Security MCP Server
  slug: native-security
modified: '2026-07-20'
name: Native Security
nav: Providers
network: true
overview: 'Native Security is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cloud Security, Cloud, and Compliance.


  Native Security''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 15.1
      score: 16.5
      weight: 0.15
    base: 17.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.42
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 7.0
    discoverability: 51.7
    operational_transparency: 0.0
  previous_composite: 17.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/native-security/native-security-2026-10-11T192036.png
security:
- kind: domain-security
  name: Native Security Domain Security
  slug: native-security-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Native Security Trust Center
  slug: native-security-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001, HIPAA, GDPR, CCPA, CIS Controls 8.1
slug: native-security
tags:
- Company
- Security
- Cloud Security
- Cloud
- Compliance
- Governance
- Multi-Cloud
- AI Security
website: https://native.security
---
