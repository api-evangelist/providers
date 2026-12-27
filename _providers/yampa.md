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
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.yampa.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.yampa.ai/
- group: start
  title: ''
  type: Login
  url: https://console.yampa.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.yampa.ai/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/yampa-ai
- group: operate
  title: ''
  type: StatusPage
  url: https://status.yampa.ai/
- group: auth
  href: https://artifacts.apis.io/yampa/security/yampa-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/yampa-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://app.eu.vanta.com/yampa.ai/trust/iw4926mop7tstkl23byez
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://notion.yampa.ai/Website-Privacy-Policy-14484576cc7b8056967ade9095b641f8
- group: commercial
  title: ''
  type: TermsOfService
  url: https://notion.yampa.ai/Website-Terms-of-Use-14584576cc7b80099694c162d7100395
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/yampa-ai/
- group: agent
  href: https://artifacts.apis.io/yampa/llms/yampa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yampa-llms.txt
- group: design
  href: https://artifacts.apis.io/yampa/lifecycle/yampa-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/yampa-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/yampa/security/yampa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yampa-domain-security.yml
- group: other
  href: https://artifacts.apis.io/yampa/compliance/yampa-compliance.yml
  title: ''
  type: Attestations
  url: compliance/yampa-compliance.yml
created: '2026-07-17'
description: Yampa is a Paris-based B2B platform for deploying and operating fleets of autonomous AI agents that handle customer service end-to-end across voice, chat, email, ticketing, and messaging channels. Its Y.core orchestration platform provides a visual workflow builder, guardrails, a knowledge layer, multichannel orchestration, QA and auditing tools, and observability, with connectors to CRMs, helpdesks, and telephony systems (Salesforce, Zendesk, Intercom, Twilio, Genesys, and others). Founded in 2024 by Marin Huet, Baptiste Saintot, and Patrice Mazoyer, Yampa raised a ~EUR 3M seed led by Partech and emphasizes sovereign EU-hosted infrastructure with GDPR and SOC 2 aligned security. Developer documentation at docs.yampa.ai is gated behind an access code; the public status page lists an API component alongside chat, email, calls, and console services.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/yampa.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.yampa.ai over HTTP.
  name: Yampa MCP Server
  slug: yampa
modified: '2026-07-21'
name: Yampa
nav: Providers
network: true
overview: 'Yampa is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Customer Service, and Contact Center.


  Yampa''s developer surface includes documentation, engineering blog, and 13 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 13.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.84
  coverage:
    artifact_dirs: 10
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
    discoverability: 58.3
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 11.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/yampa/yampa-2026-09-02T171219.png
security:
- kind: domain-security
  name: Yampa Domain Security
  slug: yampa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Yampa Trust Center
  slug: yampa-trust-center
  summary_line: SOC 2, GDPR
slug: yampa
tags:
- Company
- Artificial Intelligence
- AI Agents
- Customer Service
- Contact Center
- Voice
- Chat
- Email
- Software-as-a-Service
- France
website: https://www.yampa.ai/
---
