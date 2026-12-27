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
- group: auth
  href: https://artifacts.apis.io/supafax/security/supafax-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/supafax-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/supafax/security/supafax-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/supafax-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/supafax/security/supafax-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/supafax-domain-security.yml
- group: auth
  title: ''
  type: Security
  url: https://supafax.com/security
- group: auth
  title: ''
  type: Compliance
  url: https://supafax.com/security
- group: company
  title: ''
  type: Website
  url: https://supafax.com
- group: commercial
  title: ''
  type: Pricing
  url: https://supafax.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.supafax.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.supafax.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://supafax.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://supafax.com/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:rohan@supafax.com
- group: agent
  href: https://artifacts.apis.io/supafax/well-known/supafax-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/supafax-well-known.yml
- group: auth
  href: https://artifacts.apis.io/supafax/well-known/supafax-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/supafax-security.txt
- group: commercial
  href: https://artifacts.apis.io/supafax/terms/supafax-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/supafax-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/supafax/privacy/supafax-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/supafax-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/supafax/compliance/supafax-compliance.yml
  title: ''
  type: Attestations
  url: compliance/supafax-compliance.yml
- group: other
  href: https://artifacts.apis.io/supafax/eligibility/supafax-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/supafax-eligibility.yml
created: '2026-07-17'
description: Supafax is an AI email assistant and autonomous inbox agent from Veriad, Inc. (Y Combinator Winter 2026) that lives inside Gmail and Outlook to proactively manage email and calendar. It drafts context-aware replies in your writing style, auto-labels and prioritizes messages, schedules and books meetings through back-and-forth coordination, answers inbox queries, and runs custom automation rules defined in plain English. Founded in 2025 in San Francisco by Rohan Mahendraker and Anton Muratov, Supafax sells a Professional plan and an Enterprise tier with SSO/SCIM, custom integrations, and dedicated support. It is a consumer/B2B productivity product with no public developer API at this time; its security posture (security.txt, CASA Tier 2, ICO registration, GDPR) is its most developer-relevant public surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/supafax.png
layout: provider
modified: '2026-07-21'
name: Supafax
nav: Providers
network: true
overview: 'Supafax is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email, Calendar, AI Assistant, and AI Agents.


  Supafax''s developer surface includes pricing, signup flow, support, and 15 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 17.9
      score: 24.3
      weight: 0.15
    base: 17.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.6
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 18.6
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/supafax/supafax-2026-09-02T161156.png
security:
- kind: domain-security
  name: Supafax Domain Security
  slug: supafax-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Supafax Vulnerability Disclosure
  slug: supafax-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Supafax Trust Center
  slug: supafax-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: supafax
tags:
- Company
- Email
- Calendar
- AI Assistant
- AI Agents
- Email Automation
- Productivity
- Y Combinator
website: https://supafax.com
---
