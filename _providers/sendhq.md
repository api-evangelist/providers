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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://sendhq.cc/api/v1
  baseurl_source: declared
  description: Session-authenticated workspace administration.
  name: SendHQ Account and billing API
  slug: sendhq-account-and-billing-api
- baseURL: https://sendhq.cc/api/v1
  baseurl_source: declared
  description: Inspect events, reputation outcomes, and blocked recipients.
  name: SendHQ Deliverability API
  slug: sendhq-deliverability-api
- baseURL: https://sendhq.cc/api/v1
  baseurl_source: declared
  description: Provision sender identities and understand DNS verification state.
  name: SendHQ Domains API
  slug: sendhq-domains-api
- baseURL: https://sendhq.cc/api/v1
  baseurl_source: declared
  description: Build composer flows with private attachment storage.
  name: SendHQ Drafts and attachments API
  slug: sendhq-drafts-and-attachments-api
- baseURL: https://sendhq.cc/api/v1
  baseurl_source: declared
  description: Send, retrieve, search, reply, and inspect delivery events.
  name: SendHQ Emails and threads API
  slug: sendhq-emails-and-threads-api
- baseURL: https://sendhq.cc/api/v1
  baseurl_source: declared
  description: Draft, render, test, version, publish, and send reusable content.
  name: SendHQ Hosted templates API
  slug: sendhq-hosted-templates-api
- baseURL: https://sendhq.cc/api/v1
  baseurl_source: declared
  description: Create addresses and work with received conversations.
  name: SendHQ Inbound email API
  slug: sendhq-inbound-email-api
artifact_total: 10
common:
- group: auth
  href: https://artifacts.apis.io/sendhq/security/sendhq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sendhq-domain-security.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://sendhq.cc/feed.xml
- group: agent
  href: https://artifacts.apis.io/sendhq/llms/sendhq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sendhq-llms.txt
- group: company
  title: ''
  type: Website
  url: https://sendhq.cc/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://sendhq.cc/docs
- group: start
  title: ''
  type: Console
  url: https://app.sendhq.cc/
- group: build
  title: ''
  type: Tools
  url: https://sendhq.cc/tools
- group: other
  title: ''
  type: Templates
  url: https://sendhq.cc/templates
- group: other
  title: ''
  type: Glossary
  url: https://sendhq.cc/glossary
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sendhq.cc/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sendhq.cc/privacy
- group: operate
  title: ''
  type: Support
  url: https://sendhq.cc/contact
- group: commercial
  href: https://artifacts.apis.io/sendhq/terms/sendhq-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sendhq-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sendhq/privacy/sendhq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sendhq-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/sendhq/data-license/sendhq-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sendhq-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://sendhq.cc/.well-known/agent-skills/index.json
created: '2026-08-24'
description: SendHQ is a transactional email API for product teams and AI agents — verified-domain sending, inbound email, hosted templates, drafts and attachments, delivery events, suppressions and workspace-scoped API keys, with a web dashboard at app.sendhq.cc. The public contract is an OpenAPI 3.1 document of 32 paths and 47 operations served from sendhq.cc/api/v1, authenticated with a bearer token or a session cookie. The largest operation groups are hosted templates, drafts and attachments, emails and threads, account and billing, domains, inbound email and deliverability. The company markets the product explicitly at coding agents.
layout: provider
mcp_servers:
- description: Remote MCP server at sendhq.cc over HTTP; 4 tools listed.
  name: SendHQ MCP Server
  slug: sendhq
modified: '2026-10-06'
name: SendHQ
nav: Providers
network: true
overview: 'SendHQ publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account and billing API, Deliverability API, Domains API, and 4 more. Tagged areas include Email API, Transactional Email, Inbound Email, and Deliverability.


  The SendHQ catalog on APIs.io includes 1 Spectral governance ruleset.


  SendHQ''s developer surface includes developer console, tooling, support, and 13 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: SendHQ API Rules
  rule_count: 57
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 3
  slug: sendhq-rules
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.85
  coverage:
    artifact_dirs: 16
    catalog_earned: 34.5
    catalog_earned_first_party: 0.0
    catalog_gap: 80.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 13.6
    contract_quality: 57.7
    developer_ergonomics: 48.1
    discoverability: 63.3
    operational_transparency: 0.0
  previous_composite: 35.9
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sendhq/sendhq-2026-09-02T154838.png
security:
- kind: domain-security
  name: SendHQ Domain Security
  slug: sendhq-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sendhq
tags:
- Email API
- Transactional Email
- Inbound Email
- Deliverability
website: https://sendhq.cc/
---
