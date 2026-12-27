---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    mcp_server: verified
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
  score: 28.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/send4-com-br/mcp/send4-com-br-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/send4-com-br-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/send4-com-br/plans/send4-com-br-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/send4-com-br-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/send4-com-br/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/send4-com-br/llms/send4-com-br-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/send4-com-br-llms.txt
- group: other
  href: https://artifacts.apis.io/send4-com-br/hosts/send4-com-br-hosts.yml
  title: ''
  type: Hosts
  url: hosts/send4-com-br-hosts.yml
- group: other
  href: https://artifacts.apis.io/send4-com-br/vendors/send4-com-br-vendors.yml
  title: ''
  type: Vendors
  url: vendors/send4-com-br-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://send4.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://send4.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://send4.ai/pricing
- group: auth
  href: https://artifacts.apis.io/send4-com-br/security/send4-com-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/send4-com-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://send4.ai
- group: commercial
  href: https://artifacts.apis.io/send4-com-br/terms/send4-com-br-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/send4-com-br-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/send4-com-br/privacy/send4-com-br-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/send4-com-br-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/send4-com-br/eligibility/send4-com-br-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/send4-com-br-eligibility.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://send4.ai
  reason: no-developer-program
  state: none
created: '2026-10-21'
description: Send4 Tecnologia provides a platform that automates lead qualification via SMS and chat, instantly answering inbound inquiries and routing qualified leads into CRM systems such as HubSpot, Pipedrive, and Zapier. The service integrates with popular tools, offers a 14‑day free trial, and aims to accelerate sales pipelines for businesses in Brazil and globally. Founded with backing from 500‑global, Send4 focuses on AI‑driven conversational automation to improve response times and conversion rates.
image: https://send4.ai/og-image.png
layout: provider
modified: '2026-10-21'
name: Send4 Tecnologia
nav: Providers
network: true
overview: 'Send4 Tecnologia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Lead Qualification, SMS, Chatbots, and CRM Integration.


  Send4 Tecnologia''s developer surface includes pricing and 13 more developer resources.'
plans:
- name: Send4 Tecnologia Plans Pricing
  plan_count: 3
  slug: send4-com-br-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.89
      facet: regulatory
      mean: 20.4
      score: 7.8
      weight: 0.15
    base: 19.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.54
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.5
  provenance:
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/send4-com-br/send4-com-br-2026-11-03T143015.png
security:
- kind: domain-security
  name: Send4 Tecnologia Domain Security
  slug: send4-com-br-domain-security
  summary_line: TLSv1.3 · DMARC
slug: send4-com-br
tags:
- Company
- Lead Qualification
- SMS
- Chatbots
- CRM Integration
- Artificial Intelligence
website: https://send4.ai
---
