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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/processbolt/security/processbolt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/processbolt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://perimeter.net/
- group: company
  title: ''
  type: Blog
  url: https://perimeter.net/insights/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://perimeter.net/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://perimeter.net/terms-and-conditions/
- group: start
  title: ''
  type: SignUp
  url: https://perimeter.net/request-demo/
- group: start
  title: ''
  type: Login
  url: https://app.perimeter.net/
- group: operate
  title: ''
  type: Support
  url: https://perimeter.net/contact/
- group: company
  title: ''
  type: About
  url: https://perimeter.net/about/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.processbolt.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ProcessBolt
- group: company
  title: ''
  type: Blog
  url: https://perimeter.net/insights/blog/
- group: commercial
  href: https://artifacts.apis.io/processbolt/terms/processbolt-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/processbolt-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/processbolt/privacy/processbolt-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/processbolt-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/processbolt/eligibility/processbolt-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/processbolt-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/processbolt/data-license/processbolt-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/processbolt-data-license.yml
created: '2026-07-17'
description: Perimeter (formerly ProcessBolt) is a vendor risk management (VRM) platform built for regulated industries. It covers the full third-party risk lifecycle through six modules — Monitor (continuous vendor surveillance and alerts), Assess (automated risk assessments with a drag-and-drop template builder), Extract (AI-powered document intelligence), Verify (attack-surface validation), Share (a document management and collaboration hub), and Respond (RFP and assessment response automation). The product centralizes vendor information, scores and reports vendor risk, and supports no-code integration and API-based / CSV vendor imports across US, EU, and Australia data regions. ProcessBolt rebranded to Perimeter and now serves the platform from perimeter.net; processbolt.com redirects there. No public developer portal, OpenAPI, or SDKs are published — the platform's integration APIs are exposed to customers rather than through an open developer surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/processbolt.png
layout: provider
modified: '2026-07-20'
name: Perimeter VRM (formerly ProcessBolt)
nav: Providers
network: true
overview: 'Perimeter VRM (formerly ProcessBolt) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Third-Party Risk Management, Governance Risk Compliance, Cybersecurity, and Risk Assessment.


  Perimeter VRM (formerly ProcessBolt)''s developer surface includes engineering blog, signup flow, support, documentation, and 12 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.96
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 16.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/processbolt/processbolt-2026-09-02T152108.png
security:
- kind: domain-security
  name: Perimeter VRM (formerly ProcessBolt) Domain Security
  slug: processbolt-domain-security
  summary_line: TLSv1.3 · DMARC
slug: processbolt
tags:
- Company
- Third-Party Risk Management
- Governance Risk Compliance
- Cybersecurity
- Risk Assessment
- Security
- Attack Surface Management
website: https://perimeter.net/
---
