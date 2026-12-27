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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://prezi.com
- group: commercial
  title: ''
  type: Pricing
  url: https://prezi.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://prezi.com/signup/
- group: start
  title: ''
  type: Login
  url: https://prezi.com/login/
- group: company
  title: ''
  type: Blog
  url: https://prezi.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://prezi.com/business/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prezi.com/legal/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prezi.com/legal/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/prezi
- group: operate
  title: ''
  type: StatusPage
  url: https://status.prezi.com
- group: design
  href: https://artifacts.apis.io/prezi/lifecycle/prezi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/prezi-lifecycle.yml
- group: auth
  title: ''
  type: Security
  url: https://prezi.com/bug-bounty/
- group: auth
  href: https://artifacts.apis.io/prezi/security/prezi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/prezi-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://prezi.com/security/
- group: auth
  href: https://artifacts.apis.io/prezi/security/prezi-trust-center.yml
  title: ''
  type: Compliance
  url: security/prezi-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/prezi/security/prezi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prezi-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/prezi/terms/prezi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/prezi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/prezi/privacy/prezi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/prezi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/prezi/compliance/prezi-compliance.yml
  title: ''
  type: Attestations
  url: compliance/prezi-compliance.yml
- group: other
  href: https://artifacts.apis.io/prezi/eligibility/prezi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/prezi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/prezi/ai-preferences/prezi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/prezi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/prezi/data-license/prezi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/prezi-data-license.yml
created: '2026-07-17'
description: Prezi is a presentation software company whose cloud platform lets people create and deliver zooming, non-linear presentations as an alternative to traditional slide decks, alongside Prezi Video for on-screen presenting and Prezi Design for visual assets. Its AI features generate studio-quality decks from a prompt or an uploaded PPTX, PDF, or DOCX. Prezi serves individuals, educators, and business teams, and is a portfolio company of Accel. Prezi does not currently publish a public developer API, SDK, or developer portal; this API Evangelist profile captures the company's public developer-adjacent surface (security posture, status, source repositories, and legal/commercial pages) discovered during enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/prezi.png
layout: provider
modified: '2026-07-20'
name: Prezi
nav: Providers
network: true
overview: 'Prezi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Presentations, Productivity, and Software-as-a-Service.


  Prezi''s developer surface includes pricing, signup flow, engineering blog, support, and 18 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 24.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.82
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 28.6
  previous_composite: 25.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/prezi/prezi-2026-09-02T151958.png
security:
- kind: domain-security
  name: Prezi Domain Security
  slug: prezi-domain-security
  summary_line: TLSv1.2 · DMARC
- kind: vulnerability-disclosure
  name: Prezi Vulnerability Disclosure
  slug: prezi-vulnerability-disclosure
  summary_line: Bugcrowd · contact published
- kind: trust-center
  name: Prezi Trust Center
  slug: prezi-trust-center
  summary_line: SOC 2 Type 2, GDPR, CCPA
slug: prezi
tags:
- Company
- Consumer
- Presentations
- Productivity
- Software-as-a-Service
- Content Creation
- Design
- Video
website: https://prezi.com
---
