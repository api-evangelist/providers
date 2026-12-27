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
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.assured.com
- group: other
  title: ''
  type: Platform
  url: https://www.assured.com/platform
- group: company
  title: ''
  type: About
  url: https://www.assured.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.assured.com/blog
- group: company
  title: ''
  type: Careers
  url: https://www.assured.com/careers
- group: auth
  title: ''
  type: Security
  url: https://www.assured.com/disclosure
- group: auth
  href: https://artifacts.apis.io/assured/security/assured-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/assured-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.assured.com/security
- group: auth
  href: https://artifacts.apis.io/assured/security/assured-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/assured-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/assured/security/assured-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/assured-domain-security.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.assured.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.assured.com/terms
- group: commercial
  href: https://artifacts.apis.io/assured/terms/assured-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/assured-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/assured/privacy/assured-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/assured-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/assured/compliance/assured-compliance.yml
  title: ''
  type: Attestations
  url: compliance/assured-compliance.yml
- group: other
  href: https://artifacts.apis.io/assured/eligibility/assured-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/assured-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/assured/ai-preferences/assured-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/assured-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/assured/data-license/assured-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/assured-data-license.yml
created: '2026-07-17'
description: 'Assured is an AI platform for end-to-end property and casualty (P&C) insurance claims processing, positioning itself as the most widely deployed AI in P&C and processing tens of millions of claims annually. Its modular, interconnected products span the claims lifecycle: FNOL (First Notice of Loss) digital intake, Voice AI telephonic intake, First Contact document gathering, Service Assignment contractor scheduling, omnichannel Messaging, the Emma agentic claim-analysis assistant, the Sidekick telephonic FNOL assistant for adjusters, Fraud Detection, and CAT catastrophe triage. The platform is model-agnostic (working across multiple frontier AI providers), with claims-specific safety controls, explainability, human-in-the-loop workflows, and enterprise-grade monitoring and guardrails. Assured serves personal and commercial auto, homeowners, commercial property, and workers'' compensation lines. It is an enterprise, sales-led product and does not publish a public developer API,
  OpenAPI, or self-serve documentation. Backed by Costanoa Ventures, DCM Ventures, ICONIQ Capital, Kindred Ventures, and Kleiner Perkins.'
image: https://www.assured.com/og-image.jpg
layout: provider
modified: '2026-07-18'
name: Assured
nav: Providers
network: true
overview: 'Assured is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurtech, Insurance, Claims, and Artificial Intelligence.


  Assured''s developer surface includes engineering blog and 17 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.72
      facet: regulatory
      mean: 16.6
      score: 21.4
      weight: 0.15
    base: 17.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.74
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 17.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/assured/assured-2026-07-25T201459.png
security:
- kind: domain-security
  name: Assured Domain Security
  slug: assured-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Assured Vulnerability Disclosure
  slug: assured-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Assured Trust Center
  slug: assured-trust-center
  summary_line: SOC 2 Type II, ISO 27001, HIPAA
slug: assured
tags:
- Company
- Insurtech
- Insurance
- Claims
- Artificial Intelligence
- Property and Casualty
- Claims Automation
- FNOL
- Fraud Prevention
website: https://www.assured.com
---
