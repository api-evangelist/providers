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
artifact_total: 18
common:
- group: auth
  href: https://artifacts.apis.io/west/security/west-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/west-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/west-tg
- group: company
  title: ''
  type: Website
  url: https://www.west.com
- group: start
  title: ''
  type: Portal
  url: https://www.westcx.com
- group: start
  title: ''
  type: Console
  url: https://console.mosaic-cx.com
- group: company
  title: ''
  type: Blog
  url: https://www.mosaicx.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.mosaicx.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.west.com/privacy-policy
created: '2026-05-03'
description: 'West Technology Group is a cloud-based global technology company providing customer experience and communications solutions through its WestCX platform. The company operates through two main brands: Mosaicx, which delivers AI-native conversational automation for enterprise customer engagement, and TeleVox, which provides digital patient engagement solutions for healthcare organizations including providers, payers, and life sciences companies.'
features:
- description: AI-native platform coordinating customer interactions across voice, SMS, RCS, chat, and email channels with intelligent routing and automation.
  name: WestCX Orchestrate
- description: Real-time AI engagement platform combining LinguaAI, journey orchestration, and Insights360 analytics into a unified patient interaction ecosystem.
  name: WestCX Engage
- description: Proactive outreach automation delivering personalized voice, SMS, email, and RCS messages for appointment reminders, health campaigns, and alerts.
  name: WestCX Outreach
- description: End-to-end call analytics solution providing real-time monitoring, conversation intelligence, and performance reporting across all channels.
  name: Insights360
- description: Natural language processing and machine learning models enabling human-like automated interactions across voice and digital channels.
  name: Conversational AI
- description: Rich Communication Services messaging with branded sender identities, rich media, interactive actions, and Twilio-powered global delivery.
  name: RCS Messaging
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/west.png
integrations:
- description: Contact center platform integration enabling seamless AI-assisted agent workflows and omnichannel routing.
  name: Genesys
- description: AWS contact center integration for cloud-native customer engagement and intelligent virtual agent deployments.
  name: Amazon Connect
- description: Cloud contact center integration for unified customer experience management across voice and digital channels.
  name: Five9
- description: Global messaging infrastructure partnership powering RCS, SMS, and voice communication delivery at enterprise scale.
  name: Twilio
- description: Financial services platform integration for banking and fintech customer notification and engagement workflows.
  name: Fiserv
- description: Community banking platform integration for account alerts, servicing notifications, and member communication.
  name: Jack Henry
layout: provider
modified: '2026-05-03'
name: West Technology Group
nav: Providers
network: true
overview: 'West Technology Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Customer Experience, Communications, Artificial Intelligence, Healthcare, and Patient Engagement.


  West Technology Group''s developer surface includes developer portal, developer console, engineering blog, support, and 4 more developer resources.'
press:
- date: ''
  title: Agencies Extend Comment Period on Request for ...
  url: https://www.fdic.gov/news/press-releases/2021/pr21045.html
- date: ''
  title: Millions of Americans Now Consult AI Before, After, and ...
  url: https://westhealth.org/news/millions-of-americans-now-consult-ai-before-after-and-sometimes-instead-of-seeing-a-doctor/
- date: ''
  title: AALS and West Academic Announce Strategic Partnership ...
  url: https://www.aals.org/newsroom/ai-partnership/
- date: ''
  title: News Releases | West Technology Group, LLC
  url: https://ir.west.com/press-releases
- date: ''
  title: California Community Colleges Launches Nation's Most ...
  url: https://www.facebook.com/CACommColleges/posts/press-release-california-community-colleges-launches-nations-most-ambitious-ai-i/1205811634924793/
random_paper: 11
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 12.1
      score: 0.8
      weight: 0.15
    base: 9.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.31
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/west/west-2026-06-20T201357.png
security:
- kind: domain-security
  name: West Technology Group Domain Security
  slug: west-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: west
tags:
- Customer Experience
- Communications
- Artificial Intelligence
- Healthcare
- Patient Engagement
- Fortune 1000
use_cases:
- description: Automated appointment reminders, confirmations, and scheduling for healthcare providers reducing no-shows and improving patient adherence.
  name: Patient Appointment Management
- description: Agentic AI solutions for pharmacy operations including prescription notifications, refill reminders, and medication adherence programs.
  name: Pharmacy Engagement
- description: Member engagement campaigns for preventive care, benefits information, and care gap closure for health insurance organizations.
  name: Healthcare Payer Outreach
- description: Conversational AI automation for enterprise contact centers handling high-volume inquiries across voice, chat, and messaging channels.
  name: Enterprise Customer Service
- description: Patient recruitment, clinical trial communication, and post-market surveillance outreach for pharmaceutical and medical device companies.
  name: Life Sciences Communication
website: https://www.west.com
---
