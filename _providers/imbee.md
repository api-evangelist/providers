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
- group: auth
  href: https://artifacts.apis.io/imbee/security/imbee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imbee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.imbee.io/
- group: docs
  title: ''
  type: Documentation
  url: https://imbee-1.gitbook.io/imbee-help-center/
- group: docs
  title: ''
  type: APIReference
  url: https://chat.imbee.io/doc/index.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.imbee.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app1.imbee.io/register
- group: start
  title: ''
  type: Login
  url: https://app1.imbee.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.imbee.io/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.imbee.io/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.imbee.io/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.imbee.io/resource-hub
- group: agent
  href: https://artifacts.apis.io/imbee/llms/imbee-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/imbee-llms.txt
- group: auth
  title: ''
  type: Compliance
  url: https://www.imbee.io/data-governance
- group: design
  href: https://artifacts.apis.io/imbee/conformance/imbee-conformance.yml
  title: ''
  type: Conformance
  url: conformance/imbee-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/imbee/terms/imbee-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/imbee-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/imbee/privacy/imbee-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/imbee-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/imbee/eligibility/imbee-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/imbee-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/imbee/data-license/imbee-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/imbee-data-license.yml
created: '2026-07-17'
description: imBee is an AI-powered business omnichannel messaging platform headquartered in Hong Kong that unifies customer conversations across WhatsApp, Instagram, Facebook Messenger, WeChat, LINE, and SMS into a single enterprise-grade inbox. The platform layers team assignment, tagging, marketing broadcast, chatbot and workflow automation, 300+ pre-built integrations (Shopify, HubSpot, Salesforce, Stripe, Okta SSO), and generative-AI tools (AiskBee knowledge assistant and an autonomous AI Agent) on top of the official WhatsApp Business Platform APIs. imBee is ISO 27001 certified with message-level data masking, role-based access, and audit logging, and serves 10,000+ enterprises across 60+ industries in Asia-Pacific with particular strength in Financial Services, Healthcare, Hospitality, Logistics, Property Management, and Retail. Founded in 2019, imBee raised US$5M in Series A funding led by DCM Ventures in 2022.
image: https://cdn.prod.website-files.com/64019a7138ed08f49f069442/64e8175e99fed816cc62423f_imbee_main_logo.png
layout: provider
modified: '2026-07-19'
name: imbee
nav: Providers
network: true
overview: 'imbee is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Messaging, Omnichannel, and WhatsApp Business.


  imbee''s developer surface includes documentation, API reference, pricing, signup flow, support, engineering blog, and 12 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 17.9
      score: 18.9
      weight: 0.15
    base: 21.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.47
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 21.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/imbee/imbee-2026-07-25T222122.png
security:
- kind: domain-security
  name: imbee Domain Security
  slug: imbee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: imbee
tags:
- Company
- Enterprise
- Messaging
- Omnichannel
- WhatsApp Business
- Customer Engagement
- Conversational AI
- Chatbots
- Customer Service
- Asia Pacific
website: https://www.imbee.io/
---
