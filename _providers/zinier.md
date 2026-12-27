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
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.zinier.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zinier.com
- group: company
  title: ''
  type: Blog
  url: https://www.zinier.com/resources/blog
- group: operate
  title: ''
  type: Support
  url: https://www.zinier.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zinier.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zinier.com/terms-and-conditions
- group: auth
  title: ''
  type: Compliance
  url: https://www.zinier.com/resources/security-compliance
- group: auth
  href: https://artifacts.apis.io/zinier/security/zinier-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zinier-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/zinier/security/zinier-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zinier-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/zinier/terms/zinier-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zinier-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zinier/privacy/zinier-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zinier-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zinier/compliance/zinier-compliance.yml
  title: ''
  type: Attestations
  url: compliance/zinier-compliance.yml
- group: other
  href: https://artifacts.apis.io/zinier/eligibility/zinier-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zinier-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/zinier/ai-preferences/zinier-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/zinier-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/zinier/data-license/zinier-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zinier-data-license.yml
created: '2026-07-17'
description: Zinier is a no-code field service management platform that helps enterprises schedule and manage their workforce, assets, and customers, powered by generative AI. Its office and field experiences pair ready-to-use productivity tools with a no-code Task Builder for building custom workflows, and an Integration Marketplace advertising 1,000+ out-of-the-box connections to ERP, CRM, and EAM systems such as SAP, Oracle, Microsoft, Salesforce, Zendesk, ServiceNow, IBM, and Infor. Zinier targets asset-intensive field-service operations, from scheduling and dispatch through mobile task execution and customer communication. The company was surfaced as a portfolio company of Accel and ICONIQ Capital. No public developer API, API reference, or OpenAPI surface is published today — integration is delivered through the marketplace and end-user product documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zinier.png
layout: provider
modified: '2026-07-21'
name: Zinier
nav: Providers
network: true
overview: 'Zinier is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Field Service Management, No-Code, and Workflow Automation.


  Zinier''s developer surface includes documentation, engineering blog, support, and 12 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 18.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.46
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 18.5
  provenance: null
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
screenshot: https://apis.io/screenshots/zinier/zinier-2026-09-02T171750.png
security:
- kind: domain-security
  name: Zinier Domain Security
  slug: zinier-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Zinier Trust Center
  slug: zinier-trust-center
  summary_line: ISO 27001, SOC 2 Type II
slug: zinier
tags:
- Company
- Artificial Intelligence
- Field Service Management
- No-Code
- Workflow Automation
- Enterprise Software
website: https://www.zinier.com
---
