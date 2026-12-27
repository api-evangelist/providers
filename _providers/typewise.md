---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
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
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The Typewise platform API behind the headless Chat SDK: sessions, conversations, AI and human-agent replies in real time, attachments, CSAT, email verification and transcription for a Typewise AI supp'
  name: Typewise Platform API
  slug: typewise-platform-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/typewise/plans/typewise-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/typewise-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/typewise/components/typewise-components.yml
  title: ''
  type: Components
  url: components/typewise-components.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.typewise.app/trust
- group: auth
  href: https://artifacts.apis.io/typewise/authentication/typewise-authentication.yml
  title: ''
  type: Authentication
  url: authentication/typewise-authentication.yml
- group: agent
  href: https://artifacts.apis.io/typewise/llms/typewise-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/typewise-llms.txt
- group: other
  href: https://artifacts.apis.io/typewise/hosts/typewise-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/typewise-hosts.yml
- group: build
  href: https://artifacts.apis.io/typewise/integrations/typewise-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/typewise-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/typewise/vendors/typewise-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/typewise-vendors.yml
- group: build
  href: https://artifacts.apis.io/typewise/packages/typewise-packages.yml
  title: ''
  type: SDKs
  url: packages/typewise-packages.yml
- group: build
  href: https://artifacts.apis.io/typewise/packages/typewise-packages.yml
  title: ''
  type: Packages
  url: packages/typewise-packages.yml
- group: company
  title: ''
  type: Website
  url: https://typewise.app
- group: docs
  title: ''
  type: Documentation
  url: https://docs.typewise.app/
- group: company
  title: ''
  type: Blog
  url: https://www.typewise.app/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.typewise.app/pricing
- group: start
  title: ''
  type: SignUp
  url: https://platform.typewise.app/signup
- group: start
  title: ''
  type: Login
  url: https://www.typewise.app/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.typewise.app/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.typewise.app/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.typewise.app/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Typewise
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.typewise.app/legal/privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://www.typewise.app/trust#subprocessors
- group: other
  title: ''
  type: DataResidency
  url: https://www.typewise.app/trust
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.typewise.app/legal/terms-of-service#schedule-1
- group: other
  title: ''
  type: AITransparency
  url: https://www.typewise.app/trust#ai-act-check
- group: auth
  href: https://artifacts.apis.io/typewise/security/typewise-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/typewise-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/typewise/security/typewise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/typewise-domain-security.yml
created: '2026-12-24'
description: Typewise (Typewise AG, Zurich, Switzerland; Y Combinator-backed) is an AI customer experience platform whose AI agents resolve customer support requests end to end across email, chat and other digital channels, in any language, while handing what they cannot finish to human agents in Typewise or in an existing helpdesk such as Zendesk or Salesforce. It connects to business systems through native integrations and the Model Context Protocol, is hosted on AWS in Frankfurt, and is priced per plan plus per resolution. Developers can embed conversations with the headless @typewise/chat-sdk and read tickets with workspace-scoped API keys; the developer documentation sits behind a platform login. Typewise earlier sold a smartphone keyboard and a text-prediction API.
image: https://www.typewise.app/assets/shared/logos/organization-logo.svg
layout: provider
modified: '2026-12-24'
name: Typewise
nav: Providers
network: true
overview: 'Typewise is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Customer Service, AI Agents, and Help Desk.


  Typewise''s developer surface includes authentication, documentation, engineering blog, pricing, signup flow, and 22 more developer resources.'
plans:
- name: Typewise Plans Pricing
  plan_count: 4
  slug: typewise-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Typewise Rate Limits
  slug: typewise-rate-limits
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.67
      facet: regulatory
      mean: 17.9
      score: 35.7
      weight: 0.15
    base: 31.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.68
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 7.8
    developer_ergonomics: 30.2
    discoverability: 75.0
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Typewise Authentication
  slug: typewise-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Typewise Domain Security
  slug: typewise-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Typewise Trust Center
  slug: typewise-trust-center
  summary_line: ISO 27001, GDPR
slug: typewise
tags:
- Company
- Artificial Intelligence
- Customer Service
- AI Agents
- Help Desk
- Chat
- Conversational AI
website: https://typewise.app
---
