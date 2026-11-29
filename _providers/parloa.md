---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-11-28'
api_count: 2
apis:
- description: The Parloa Agent Management Platform (AMP) is the primary product surface for designing, testing, scaling, optimizing, and securing AI voice and chat agents for contact centers. AMP supports custom RE
  name: Parloa Agent Management Platform (AMP)
  slug: parloa-agent-management-platform
- description: 'Parloa AMP can be extended with custom services exposed over REST that the AI agent calls during a conversation to retrieve customer data from CRM systems, look up orders, verify identity, or trigger '
  name: Parloa Custom REST Services Integration
  slug: parloa-custom-rest-services
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/parloa/plans/parloa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/parloa-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/parloa/rate-limits/parloa-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/parloa-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/parloa/finops/parloa-finops.yml
  title: ''
  type: FinOps
  url: finops/parloa-finops.yml
- group: auth
  href: https://artifacts.apis.io/parloa/security/parloa-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/parloa-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/parloa/security/parloa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parloa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.parloa.com/
- group: other
  title: ''
  type: Developer
  url: https://docs.amp.parloa.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.parloa.com/
- group: company
  title: ''
  type: Blog
  url: https://www.parloa.com/resources/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.amp.parloa.com/getting-started/release-notes
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.parloa.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.parloa.com/terms-and-conditions/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/parloa/
- group: operate
  title: ''
  type: Support
  url: https://www.parloa.com/contact/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.parloa.com/llms.txt
- group: other
  href: https://artifacts.apis.io/parloa/privacy/parloa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/parloa-privacy-policy.yml
created: '2026-05-23'
description: Parloa is an enterprise conversational AI platform for contact centers that automates voice and chat customer interactions across industries including financial services, utilities, eCommerce, healthcare, media, and IT. The Parloa Agent Management Platform (AMP) supports designing, testing, scaling, optimizing, and securing AI agents that integrate with CCaaS, telephony, CRM, and ERP systems. Parloa is a sales-led enterprise product and developer access to its REST APIs and integration tooling is provided through customer and partner accounts rather than a fully public developer portal.
finops:
- has_sources: false
  method: generated
  name: Parloa Finops
  primary_unit: ''
  service_category: API
  slug: parloa-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/parloa.png
layout: provider
modified: '2026-05-23'
name: Parloa
nav: Providers
network: true
overview: 'Parloa is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Agents, Artificial Intelligence, Call Center, CCaaS, and Contact Center.


  Parloa''s developer surface includes documentation, engineering blog, changelog, support, and 12 more developer resources.'
plans:
- name: Parloa Plans Pricing
  plan_count: 1
  slug: parloa-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 2
  name: Parloa Rate Limits
  slug: parloa-rate-limits
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.01
      facet: regulatory
      mean: 17.9
      score: 4.5
      weight: 0.15
    base: 12.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.4
  coverage:
    artifact_dirs: 10
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.9
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 10.4
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 4.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/parloa/parloa-2026-06-20T191418.png
security:
- kind: domain-security
  name: Parloa Domain Security
  slug: parloa-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Parloa Trust Center
  slug: parloa-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR
slug: parloa
tags:
- Agents
- Artificial Intelligence
- Call Center
- CCaaS
- Contact Center
- Conversational AI
- Customer Experience
- Generative AI
- Telephony
- Voice
website: https://www.parloa.com/
---
