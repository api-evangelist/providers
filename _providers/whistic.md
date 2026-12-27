---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/whistic/plans/whistic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/whistic-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.whistic.com
- group: operate
  title: ''
  type: Support
  url: https://whistichelp.zendesk.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.whistic.com/resources
- group: commercial
  title: ''
  type: Pricing
  url: https://www.whistic.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://console.whistic.co/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.whistic.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.whistic.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/whistic
- group: auth
  title: ''
  type: Security
  url: https://www.whistic.com/security
- group: auth
  href: https://artifacts.apis.io/whistic/security/whistic-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/whistic-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.whistic.com/security
- group: design
  href: https://artifacts.apis.io/whistic/conformance/whistic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/whistic-conformance.yml
- group: auth
  href: https://artifacts.apis.io/whistic/security/whistic-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/whistic-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/whistic/security/whistic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whistic-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/whistic/llms/whistic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/whistic-llms.txt
- group: commercial
  href: https://artifacts.apis.io/whistic/terms/whistic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/whistic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/whistic/privacy/whistic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/whistic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/whistic/eligibility/whistic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/whistic-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/whistic/ai-preferences/whistic-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/whistic-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/whistic/data-license/whistic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/whistic-data-license.yml
created: '2026-07-17'
description: Whistic is an AI-driven Third-Party Risk Management (TPRM) platform that helps organizations assess vendor security, monitor third-party risk continuously, and share their own security posture through a Trust Center. The platform combines assessment AI (automated questionnaire responses and SOC 2 summarization), vendor monitoring with breach detection and structured alerts, compliance controls testing, and a Trust Center Exchange of verified security information for thousands of vendors. It integrates with Jira, Salesforce, Slack, and BitSight. Whistic itself holds SOC 2, ISO 27001, ISO 42001, NIST, GDPR, TX-RAMP, and START Level One / Shared Assessments certifications, backed by Battery Ventures and Emergence Capital.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/whistic.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.whistic.com over HTTP.
  name: Whistic MCP Server
  slug: whistic
modified: '2026-07-21'
name: Whistic
nav: Providers
network: true
overview: 'Whistic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Third-Party Risk Management, Vendor Security, Security Assessments, and Trust Center.


  Whistic''s developer surface includes support, engineering blog, pricing, signup flow, and 17 more developer resources.'
plans:
- name: Whistic Plans Pricing
  plan_count: 3
  slug: whistic-plans-pricing
random_paper: 3
score:
  band: thin
  composite: 29.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.09
      facet: regulatory
      mean: 15.1
      score: 29.0
      weight: 0.15
    base: 27.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.54
  coverage:
    artifact_dirs: 15
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 14.3
  previous_composite: 29.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/whistic/whistic-2026-09-02T170709.png
security:
- kind: domain-security
  name: Whistic Domain Security
  slug: whistic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Whistic Vulnerability Disclosure
  slug: whistic-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Whistic Trust Center
  slug: whistic-trust-center
  summary_line: SOC 2, ISO 27001, ISO 42001, NIST, GDPR, TX-RAMP, START Level One, Shared Assessments
slug: whistic
tags:
- Company
- Third-Party Risk Management
- Vendor Security
- Security Assessments
- Trust Center
- Compliance
- GRC
- Cybersecurity
- Artificial Intelligence
website: https://www.whistic.com
---
