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
  type: BlogRSS
  url: https://www.signpost.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.signpost.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.signpost.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.signpost.com/get-demo-now/
- group: start
  title: ''
  type: Login
  url: https://app.signpost.com
- group: operate
  title: ''
  type: Support
  url: https://help.signpost.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.signpost.com
- group: company
  title: ''
  type: Blog
  url: https://www.signpost.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.signpost.com/termsandconditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.signpost.com/privacypolicy/
- group: auth
  title: ''
  type: Security
  url: https://www.signpost.com/security/
- group: auth
  title: ''
  type: Compliance
  url: https://www.signpost.com/security/
- group: auth
  href: https://artifacts.apis.io/signpost/security/signpost-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/signpost-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/signpost/security/signpost-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/signpost-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/signpost/security/signpost-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signpost-domain-security.yml
- group: design
  href: https://artifacts.apis.io/signpost/conformance/signpost-conformance.yml
  title: ''
  type: Conformance
  url: conformance/signpost-conformance.yml
- group: agent
  href: https://artifacts.apis.io/signpost/well-known/signpost-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/signpost-well-known.yml
- group: agent
  href: https://artifacts.apis.io/signpost/llms/signpost-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/signpost-llms.txt
- group: commercial
  href: https://artifacts.apis.io/signpost/terms/signpost-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/signpost-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/signpost/privacy/signpost-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/signpost-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/signpost/eligibility/signpost-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/signpost-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/signpost/ai-preferences/signpost-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/signpost-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/signpost/data-license/signpost-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/signpost-data-license.yml
created: '2026-07-17'
description: Signpost provides AI-powered and live virtual receptionist and answering services for small businesses, with a focus on home-services contractors such as HVAC, plumbing, electrical, and roofing companies. The platform captures and responds to inbound calls, texts, and messages across phone, text, Angi, Thumbtack, and Facebook, unifies every conversation in a single messaging inbox, and integrates with CRM and scheduling systems so businesses never miss a lead. Signpost is backed by GV (Google Ventures). As of this profile it publishes no public developer API surface; this company record captures its identity, security posture, and compliance program.
image: https://www.signpost.com/wp-content/uploads/2021/06/signpost-logo.png
layout: provider
modified: '2026-10-06'
name: Signpost
nav: Providers
network: true
overview: 'Signpost is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Virtual Receptionist, Answering Service, and Small Business.


  Signpost''s developer surface includes pricing, signup flow, support, engineering blog, and 19 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 25.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    base: 23.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.35
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 25.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/signpost/signpost-2026-09-02T155441.png
security:
- kind: domain-security
  name: Signpost Domain Security
  slug: signpost-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Signpost Vulnerability Disclosure
  slug: signpost-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Signpost Trust Center
  slug: signpost-trust-center
  summary_line: SOC 2, ISO 27001
slug: signpost
tags:
- Company
- Enterprise
- Virtual Receptionist
- Answering Service
- Small Business
- Home Services
- Communications
- CRM
- Lead Management
- Messaging
website: https://www.signpost.com
---
