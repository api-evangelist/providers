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
- group: company
  title: CareMessage Website
  type: Website
  url: https://www.caremessage.org/
- group: operate
  title: CareMessage Help Center
  type: HelpCenter
  url: https://help.caremessage.org/en/
- group: operate
  title: Contact / Request a Demo
  type: Support
  url: https://www.caremessage.org/contact-us/
- group: company
  title: CareMessage Blog
  type: Blog
  url: https://www.caremessage.org/blog/
- group: start
  title: Platform Login
  type: Login
  url: https://app.caremessage.org/
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.caremessage.org/privacy-policy/
- group: commercial
  title: Terms of Use
  type: TermsOfService
  url: https://www.caremessage.org/terms-of-use/
- group: agent
  href: https://artifacts.apis.io/caremessage/well-known/caremessage-well-known.yml
  title: Well-Known Discovery Index
  type: WellKnown
  url: well-known/caremessage-well-known.yml
- group: auth
  href: https://artifacts.apis.io/caremessage/security/caremessage-domain-security.yml
  title: Domain Security Posture
  type: DomainSecurity
  url: security/caremessage-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/caremessage/llms/caremessage-llms.txt
  title: llms.txt
  type: LLMsTxt
  url: llms/caremessage-llms.txt
- group: commercial
  href: https://artifacts.apis.io/caremessage/terms/caremessage-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/caremessage-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/caremessage/privacy/caremessage-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/caremessage-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/caremessage/eligibility/caremessage-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/caremessage-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/caremessage/ai-preferences/caremessage-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/caremessage-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/caremessage/data-license/caremessage-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/caremessage-data-license.yml
created: '2026-07-17'
description: CareMessage is a healthcare technology non-profit that operates one of the largest patient engagement platforms serving low-income and underserved populations across the United States. Since 2013 the platform has reached more than 20 million patients and is used by roughly 1 in 7 federally qualified health centers plus 200+ free clinics. Its products include 1:1 direct messaging, appointment lifecycle messaging, population outreach, health coaching, closed-loop referrals, Social Determinants of Health (SDOH) workflows, and Wellness Copilot, an AI-backed diabetes-management automation. CareMessage does not currently publish a public developer API, SDK, or API reference; access to the platform is through its web application and a login-gated help center. This profile was surfaced as a Y Combinator portfolio company and enriched from CareMessage's public web surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/caremessage.png
layout: provider
modified: '2026-07-18'
name: Caremessage
nav: Providers
network: true
overview: 'Caremessage is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Patient Engagement, Messaging, and Communications.


  Caremessage''s developer surface includes support, engineering blog, and 13 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.95
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 15.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/caremessage/caremessage-2026-07-25T204552.png
security:
- kind: domain-security
  name: Caremessage Domain Security
  slug: caremessage-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: caremessage
tags:
- Company
- Healthcare
- Patient Engagement
- Messaging
- Communications
- Health Equity
- SMS
- Non-Profit
- Digital Health
website: https://www.caremessage.org/
---
