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
    consent_identity: signal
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
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: start
  title: ''
  type: Sandbox
  url: https://api.protex.ai/console
- group: docs
  title: ''
  type: Documentation
  url: https://help.protex.ai/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.protex.ai/
- group: auth
  href: https://artifacts.apis.io/protex-ai/security/protex-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/protex-ai-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/protex-ai/llms/protex-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/protex-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/protex-ai/well-known/protex-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/protex-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/protex-ai/hosts/protex-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/protex-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/protex-ai/integrations/protex-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/protex-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/protex-ai/vendors/protex-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/protex-ai-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.protex.ai/_hcms/mem/login?redirect_url=https%3A%2F%2Fhelp.protex.ai%2F
- group: auth
  href: https://artifacts.apis.io/protex-ai/security/protex-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/protex-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.protex.ai
- group: company
  title: ''
  type: Blog
  url: https://www.protex.ai/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.protex.ai/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.protex.ai/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.protex.ai/legal
- group: operate
  title: ''
  type: Contact
  url: https://www.protex.ai/contact-us
- group: start
  title: ''
  type: Login
  url: https://app.protex.ai/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/75876016
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.protex.ai/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.protex.ai/legal/privacy
coverage:
  checked: '2026-12-23'
  detail: docs.protex.ai 302s to a HelpDocs login ("You need to log in first") and help.protex.ai 307s to a HubSpot membership login, so no public API reference or contract exists; api.protex.ai only redirects to a Hasura GraphQL console that the provider does not document, so it was observed and not called.
  evidence:
  - status: 302
    url: https://docs.protex.ai/
  - status: 307
    url: https://help.protex.ai/
  - status: 302
    url: https://api.protex.ai/
  reason: customer-only-docs
  state: gated
created: '2026-12-23'
description: Protex AI is a Dublin-based industrial AI company (founded 2019, US office in Boston) whose computer-vision platform connects to existing CCTV/IP cameras and enterprise systems (WMS, MES, TMS, EHS, CMMS) in manufacturing, logistics and warehouse sites to detect safety risks such as PPE non-compliance, vehicle-pedestrian proximity and restricted-area violations, and to analyse operational flow. It integrates with EHS systems such as EcoOnline and Cority, publishes a Vanta trust centre (ISO/IEC 27001:2022), and keeps its product documentation behind customer logins. Backed by Y Combinator.
image: https://cdn.prod.website-files.com/677c0f3563b47882453866a8/6a3be664238a01635a8ae20b_Hero.png
layout: provider
modified: '2026-12-23'
name: Protex AI
nav: Providers
network: true
overview: 'Protex AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Site Intelligence, Safety Analytics, Operational Risk, Camera Integration, and Enterprise Data Integration.


  Protex AI''s developer surface includes sandbox, documentation, support, engineering blog, and 17 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 15.1
      score: 26.4
      weight: 0.15
    base: 18.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.15
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Protex AI Domain Security
  slug: protex-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Protex AI Trust Center
  slug: protex-ai-trust-center
  summary_line: ISO/IEC 27001:2022
slug: protex-ai
tags:
- Site Intelligence
- Safety Analytics
- Operational Risk
- Camera Integration
- Enterprise Data Integration
- Manufacturing
- Logistics
- Computer Vision
- Workplace Safety
- EHS
website: https://www.protex.ai
---
