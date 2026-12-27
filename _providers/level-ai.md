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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/level-ai/security/level-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/level-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/level-ai/security/level-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/level-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thelevel.ai
- group: other
  title: ''
  type: AIPlatform
  url: https://thelevel.ai/ai-platform/
- group: other
  title: ''
  type: AgentAssist
  url: https://thelevel.ai/agent-assist/
- group: other
  title: ''
  type: AgentGPT
  url: https://thelevel.ai/agentgpt/
- group: other
  title: ''
  type: AutoQA
  url: https://thelevel.ai/auto-qa/
- group: other
  title: ''
  type: Analytics
  url: https://thelevel.ai/analytics/
- group: other
  title: ''
  type: Coaching
  url: https://thelevel.ai/coaching/
- group: build
  title: ''
  type: Integrations
  url: https://thelevel.ai/integrations/
- group: company
  title: ''
  type: ChannelPartners
  url: https://thelevel.ai/channel-partners/
- group: other
  title: ''
  type: ResourceCenter
  url: https://thelevel.ai/resource-center/
- group: company
  title: ''
  type: Blog
  url: https://thelevel.ai/blog/
- group: company
  title: ''
  type: AboutUs
  url: https://thelevel.ai/about-us/
- group: company
  title: ''
  type: Careers
  url: https://thelevel.ai/careers/
- group: operate
  title: ''
  type: ContactUs
  url: https://thelevel.ai/contact-us/
- group: start
  title: ''
  type: Login
  url: https://level.thelevel.ai/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Level-AI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/level-ai
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/thelevelai
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/level-ai
- group: other
  title: ''
  type: G2
  url: https://www.g2.com/products/level-ai/reviews
- group: other
  href: https://artifacts.apis.io/level-ai/compliance/level-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/level-ai-compliance.yml
created: '2026-05-24'
description: 'Level AI (legally Ujwal Inc.) is a Mountain View, California contact center AI company founded in 2019 by Ashish Nagar, a former member of Amazon''s Alexa conversational AI team. The company builds LLM-native customer experience intelligence and service automation for enterprise contact centers, with a platform spanning two product surfaces: a CX Delivery suite (AI Virtual Agent, Agent Assist, AgentGPT, Coaching, Manager Assist, Knowledge Bot, Auto Summary, Agent Screen Recording) and a CX Strategy suite (Auto-QA on 100% of interactions, Voice of the Customer theme detection, omnichannel Analytics, iCSAT, AI Workers). The proprietary full-stack AI platform includes Level AI''s own ASR/Voice AI and semantic-intelligence layer trained on customer-service data, and is positioned for financial services, insurance, healthcare, retail, banking, and collections operations. Level AI exposes a public REST API for bidirectional data exchange with BI tools and existing contact center
  stacks, and ships native integrations across telephony, CRM, customer support, workforce management, CX management, communication, learning management, and SSO categories. The company has raised $73.1M to date (Series A 2021, Series B 2022 led by Battery Ventures, Series C $39.4M 2024 led by Adams Street Partners with Cross Creek, Brightloop, Battery Ventures and Eniac Ventures), holds a 4.7/5 rating on G2, and reports customer outcomes including 25% CSAT lift, 45% agent satisfaction improvement, and 90% time savings on manual QA. The Level AI GitHub organization (github.com/Level-AI) exists but is currently empty — there is no public OpenAPI specification, public SDK, or open-source release; the API is documented and credentialed through the customer''s tenant of the Level AI platform.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/level-ai.png
layout: provider
modified: '2026-05-24'
name: Level AI
nav: Providers
network: true
overview: 'Level AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Contact Center, Customer Experience, Conversational Intelligence, and Auto QA.


  Level AI''s developer surface includes engineering blog, GitHub presence, and 21 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.57
      facet: regulatory
      mean: 17.9
      score: 7.4
      weight: 0.15
    base: 10.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.31
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 9.3
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/level-ai/level-ai-2026-06-20T184434.png
security:
- kind: domain-security
  name: Level AI Domain Security
  slug: level-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Level AI Trust Center
  slug: level-ai-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: level-ai
tags:
- Artificial Intelligence
- Contact Center
- Customer Experience
- Conversational Intelligence
- Auto QA
- Quality Assurance
- Agent Assist
- Voice of the Customer
- Generative AI
- Voice AI
- Speech Recognition
- Sentiment Analysis
- Coaching
- Call Center Analytics
- LLM
website: https://thelevel.ai
---
