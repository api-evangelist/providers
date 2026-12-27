---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- group: commercial
  href: https://artifacts.apis.io/mela-works/plans/mela-works-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mela-works-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.mela.work/
- group: company
  title: ''
  type: Blog
  url: https://www.mela.work/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mela.work/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.mela.work/support
- group: start
  title: ''
  type: SignUp
  url: https://app.mela.work/auth/signup/password
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mela.work/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mela.work/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.mela.work/compliance-center-legality-security-and-evidential-validity
- group: auth
  href: https://artifacts.apis.io/mela-works/security/mela-works-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mela-works-trust-center.yml
- group: design
  href: https://artifacts.apis.io/mela-works/conformance/mela-works-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mela-works-conformance.yml
- group: auth
  href: https://artifacts.apis.io/mela-works/security/mela-works-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mela-works-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/mela-works/well-known/mela-works-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mela-works-well-known.yml
- group: agent
  href: https://artifacts.apis.io/mela-works/llms/mela-works-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mela-works-llms.txt
- group: commercial
  href: https://artifacts.apis.io/mela-works/terms/mela-works-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mela-works-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mela-works/privacy/mela-works-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mela-works-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mela-works/compliance/mela-works-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mela-works-compliance.yml
- group: other
  href: https://artifacts.apis.io/mela-works/eligibility/mela-works-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mela-works-eligibility.yml
created: '2026-07-17'
description: Mela Works (mela.work) is a mobile-first construction and maintenance site-management platform that connects field teams with the back office. It turns voice dictation into structured daily reports and site minutes using AI, manages an annotated cloud photo archive, tracks attendance with clock-in/clock-out, reads DDT/invoices, controls costs (AI-calculated hours and materials), and produces blockchain-notarized digital site logs with legal/evidential validity. The app works offline with automatic sync and is offered in Italian, English, and Spanish for construction firms, works directors (DL), safety coordinators (CSE), and installers. It integrates with WhatsApp, Google Calendar, Outlook, Gmail, Excel, and accounting/management systems (RIB Presto, Holded, Billin, Zucchetti). Mela Works is a Techstars portfolio company. As of this enrichment pass it publishes no public developer API, SDK, or webhook surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mela-works.png
layout: provider
modified: '2026-07-20'
name: Mela Works
nav: Providers
network: true
overview: 'Mela Works is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Construction Technology, Field Service Management, and Site Management.


  Mela Works'' developer surface includes engineering blog, pricing, support, signup flow, and 14 more developer resources.'
plans:
- name: Mela Works Plans Pricing
  plan_count: 13
  slug: mela-works-plans-pricing
random_paper: 26
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 24.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.24
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 25.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mela-works/mela-works-2026-08-07T172445.png
security:
- kind: domain-security
  name: Mela Works Domain Security
  slug: mela-works-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Mela Works Trust Center
  slug: mela-works-trust-center
  summary_line: ISO/IEC 27001, GDPR
slug: mela-works
tags:
- Company
- Construction
- Construction Technology
- Field Service Management
- Site Management
- Project Management
- Productivity
- Mobile
- Artificial Intelligence
- Document Management
- Software-as-a-Service
website: https://www.mela.work/
---
