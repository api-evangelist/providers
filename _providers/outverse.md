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
- group: company
  title: ''
  type: Website
  url: https://outverse.com
- group: operate
  title: ''
  type: Support
  url: https://outverse.com/contact-sales
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/outverse
- group: commercial
  title: ''
  type: TermsOfService
  url: https://outverse.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://outverse.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://trust.outverse.com
- group: auth
  href: https://artifacts.apis.io/outverse/security/outverse-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/outverse-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/outverse/security/outverse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/outverse-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/outverse/llms/outverse-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/outverse-llms.txt
- group: commercial
  href: https://artifacts.apis.io/outverse/terms/outverse-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/outverse-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/outverse/privacy/outverse-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/outverse-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/outverse/compliance/outverse-compliance.yml
  title: ''
  type: Attestations
  url: compliance/outverse-compliance.yml
- group: other
  href: https://artifacts.apis.io/outverse/eligibility/outverse-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/outverse-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/outverse/data-license/outverse-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/outverse-data-license.yml
created: '2026-07-17'
description: Outverse is an enterprise "service AI operating system" from Outverse Limited, a UK company backed by Seedcamp and Wing Venture Capital. Its platform lets support and operations teams deploy governed AI agents across complex customer-service workflows — email, chat, voice, and API-driven actions — from a single control center. Teams define logic, policies, and human handoffs in natural language SOPs rather than rigid workflow builders, and get observability over every agent decision, tool call, workflow path, and escalation. Outverse integrates with existing CCaaS and CRM stacks (Salesforce, Freshdesk, Genesys, Twilio, Talkdesk) and offers voice agents that verify identity, retrieve data, apply policy, and resolve calls end to end. The company advertises SOC 2 and ISO 27001 certification and does not expose a public developer API at this time. Added to the API Evangelist network as a portfolio company of Seedcamp and Wing Venture Capital.
image: https://outverse.com/favicon.ico
layout: provider
modified: '2026-07-20'
name: Outverse
nav: Providers
network: true
overview: 'Outverse is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Customer Service, and Support Automation.


  Outverse''s developer surface includes support and 13 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 17.9
      score: 10.0
      weight: 0.15
    base: 15.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.0
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 14.0
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/outverse/outverse-2026-08-07T191119.png
security:
- kind: domain-security
  name: Outverse Domain Security
  slug: outverse-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Outverse Trust Center
  slug: outverse-trust-center
  summary_line: SOC 2, ISO 27001
slug: outverse
tags:
- Company
- Artificial Intelligence
- AI Agents
- Customer Service
- Support Automation
- Voice
- Conversational AI
- Contact Center
website: https://outverse.com
---
