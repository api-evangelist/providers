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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/cobalt-ai/security/cobalt-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cobalt-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cobaltai.com/
- group: company
  title: ''
  type: Blog
  url: https://www.cobaltai.com/category/news_insights/
- group: operate
  title: ''
  type: Support
  url: https://www.cobaltai.com/knowledge-base-redir/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.cobaltai.com/knowledge-base-redir/
- group: operate
  title: ''
  type: Contact
  url: https://www.cobaltai.com/contact/
- group: start
  title: ''
  type: Login
  url: http://customer.cobaltai.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cobaltai.com/privacy-policy
- group: build
  title: ''
  type: Integrations
  url: https://cobaltai.com/integrations/
- group: company
  title: ''
  type: Careers
  url: https://www.cobaltai.com/careers/
- group: auth
  href: https://artifacts.apis.io/cobalt-ai/security/cobalt-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cobalt-ai-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.cobaltai.com/responsible_disclosure/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/just-cobalt-ai/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/Just_CobaltAI
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Just_Cobalt
- group: company
  title: ''
  type: Blog
  url: https://blog.cobaltrobotics.com/
- group: other
  href: https://artifacts.apis.io/cobalt-ai/privacy/cobalt-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cobalt-ai-privacy-policy.yml
created: '2026-07-17'
description: Cobalt AI (formerly Cobalt Robotics) is a San Francisco based physical security automation company whose Cobalt Monitoring Intelligence platform uses AI handlers to investigate security events across access control systems and video feeds, determine root cause, and trigger automated responses so security teams focus on genuine threats instead of alarm triage. Its offerings include the Cobalt Command Center remote monitoring service and an indoor autonomous security robot, with integrations spanning LenelS2, Genetec, Avigilon, Brivo, Eagle Eye Networks, Milestone, Okta, ServiceNow, Salesforce, and Slack. The company was founded in 2016, backed early by Bloomberg Beta and Sequoia, and acquired in 2024 by Dean Drako, who rebranded it to Cobalt AI.
image: https://www.cobaltai.com/wp-content/uploads/2024/04/cropped-favicon-InfinityMark-blue-192x192.png
layout: provider
modified: '2026-07-18'
name: Cobalt AI
nav: Providers
network: true
overview: 'Cobalt AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Physical Security, Security Automation, Artificial Intelligence, and Video Monitoring.


  Cobalt AI''s developer surface includes engineering blog, support, YouTube channel, and 14 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.42
      facet: regulatory
      mean: 15.1
      score: 17.9
      weight: 0.15
    base: 12.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.28
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 13.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cobalt-ai/cobalt-ai-2026-07-25T205842.png
security:
- kind: domain-security
  name: Cobalt AI Domain Security
  slug: cobalt-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cobalt AI Vulnerability Disclosure
  slug: cobalt-ai-vulnerability-disclosure
  summary_line: contact published
slug: cobalt-ai
tags:
- Company
- Physical Security
- Security Automation
- Artificial Intelligence
- Video Monitoring
- Access Control
- Robotics
- Remote Monitoring
- Security Operations
- Security
- Automation
website: https://www.cobaltai.com/
---
