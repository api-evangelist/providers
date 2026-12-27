---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
  type: Blog
  url: https://www.remind.com/blog
- group: auth
  href: https://artifacts.apis.io/remind/security/remind-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/remind-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/remind/security/remind-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/remind-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.remind.com
- group: other
  title: ''
  type: Chat
  url: https://www.remind.com/chat
- group: other
  title: ''
  type: Hub
  url: https://www.remind.com/hub
- group: build
  title: ''
  type: Integrations
  url: https://www.remind.com/integrations
- group: build
  title: ''
  type: ShareSDK
  url: https://engineering.remind.com/remind-share-sdk/
- group: build
  title: ''
  type: ComposerIntegration
  url: https://engineering.remind.com/remind-share-sdk/composer/
- group: docs
  title: ''
  type: BrandGuidelines
  url: https://engineering.remind.com/remind-share-sdk/brand/
- group: other
  title: ''
  type: Engineering
  url: https://engineering.remind.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.remind.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.remind.com/pricing
- group: commercial
  title: ''
  type: Privacy
  url: https://www.remind.com/privacy
- group: commercial
  title: ''
  type: Terms
  url: https://www.remind.com/terms-of-service
- group: other
  title: ''
  type: ParentCompany
  url: https://www.parentsquare.com
- group: other
  title: ''
  type: AcquisitionAnnouncement
  url: https://www.parentsquare.com/blog/parentsquare-acquires-remind-expanding-options-for-school-home-engagement/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/remind101
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/RemindHQ
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/remind101
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/remindhq
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/RemindHQ
- group: other
  title: ''
  type: GooglePlay
  url: https://play.google.com/store/apps/details?id=com.remind101
- group: operate
  title: ''
  type: PartnerContact
  url: mailto:partners@remind.com
- group: commercial
  href: https://artifacts.apis.io/remind/terms/remind-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/remind-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/remind/eligibility/remind-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/remind-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/remind/ai-preferences/remind-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/remind-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/remind/data-license/remind-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/remind-data-license.yml
created: '2026-05-25'
description: Remind is a K-12 school-home communication platform that lets teachers, schools, and districts message students and families by text, app, email, and voice without exchanging personal phone numbers. The product line includes Remind Chat, a free two-way messaging service used by individual teachers and classrooms, and Remind Hub, a paid district-wide communications platform with administrative controls, SIS integration, delivery analytics, and translation into 90+ languages. Remind reports use in roughly 80% of US public schools and by a majority of US teachers. In November 2023, Santa Barbara-based ParentSquare acquired Remind, and the combined company now operates under the ParentSquare name with Remind Hub continuing for existing district customers and Remind Chat continuing for classroom-level use; Remind Tutoring was discontinued as part of the combination. Remind's only externally documented developer surface is the Share on Remind SDK (the "Remind Share SDK"), a partner
  program that lets approved third-party content providers embed the Remind composer into their own product, authenticate Remind users via OAuth 2.0, serve shareable content and previews via partner-hosted webhooks, and ship messages back through Remind. The Share SDK is accessed by application through partners@remind.com and the developer console at remind.com/integrations; there is no public self-serve REST API, no published OpenAPI specification, and no general-purpose messaging API for sending Remind messages from third-party systems.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/remind.png
layout: provider
modified: '2026-10-06'
name: Remind
nav: Providers
network: true
overview: 'Remind is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Messaging, Communications, Education, K-12, and School Communication.


  Remind''s developer surface includes engineering blog, pricing, privacy policy, terms of service, GitHub presence, YouTube channel, and 22 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.04
      facet: regulatory
      mean: 18.4
      score: 18.1
      weight: 0.15
    base: 11.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.85
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 11.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/remind/remind-2026-06-20T192839.png
security:
- kind: domain-security
  name: Remind Domain Security
  slug: remind-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Remind Vulnerability Disclosure
  slug: remind-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: remind
tags:
- Messaging
- Communications
- Education
- K-12
- School Communication
- Parent Engagement
- Teacher Messaging
- SMS
- Translation
- OAuth
- Webhook
- Share SDK
- Parent Square
- Authentication
website: https://www.remind.com
---
