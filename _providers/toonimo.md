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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.3
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.toonimo.com/en
- group: other
  title: ''
  type: Product
  url: https://www.toonimo.com/en/product
- group: commercial
  title: ''
  type: Pricing
  url: https://www.toonimo.com/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.toonimo.com/en/blog
- group: operate
  title: ''
  type: Support
  url: https://www.toonimo.com/en/contact
- group: start
  title: ''
  type: SignUp
  url: https://www.toonimo.com/en/demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.toonimo.com/en/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.toonimo.com/en/legal/privacy-policy
- group: agent
  href: https://artifacts.apis.io/toonimo/llms/toonimo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/toonimo-llms.txt
- group: auth
  href: https://artifacts.apis.io/toonimo/security/toonimo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toonimo-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/toonimo/terms/toonimo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/toonimo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/toonimo/privacy/toonimo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/toonimo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/toonimo/eligibility/toonimo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/toonimo-eligibility.yml
- group: agent
  title: ''
  type: AgentSkills
  url: https://www.toonimo.com/.well-known/agent-skills/index.json
- group: agent
  title: ''
  type: AgentSkills
  url: https://toonimo.com/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Toonimo is a digital adoption platform (DAP) that overlays personalized, interactive on-screen guidance onto enterprise software and websites. Using patented voice, text-bubble, and visual-cue walkthroughs, Toonimo guides end users and employees through onboarding, self-service, and complex workflows to increase conversions, accelerate software adoption, and reduce support costs. It layers on top of platforms such as Salesforce, SAP SuccessFactors, Workday, ServiceNow, Oracle Cloud, Microsoft Dynamics, Coupa, and SharePoint, and enables subject-matter experts (not just developers) to build and maintain adoption content. Toonimo is a marketing/product company backed by Lightspeed Venture Partners; it does not currently publish a public developer API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/toonimo.png
layout: provider
modified: '2026-07-21'
name: Toonimo
nav: Providers
network: true
overview: 'Toonimo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Adoption, Digital Adoption Platform, Employee Onboarding, and User Onboarding.


  Toonimo''s developer surface includes pricing, engineering blog, support, signup flow, and 11 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 17.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.47
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.3
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 13.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 15.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/toonimo/toonimo-2026-09-02T163913.png
security:
- kind: domain-security
  name: Toonimo Domain Security
  slug: toonimo-domain-security
  summary_line: HSTS · DMARC
slug: toonimo
tags:
- Company
- Digital Adoption
- Digital Adoption Platform
- Employee Onboarding
- User Onboarding
- Customer Success
- Guidance
- Self-Service
- Enterprise Software
- Walkthroughs
website: https://www.toonimo.com/en
---
