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
  score: 27.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.wonderful.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.wonderful.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wonderful.ai/legal/privacy
- group: auth
  href: https://artifacts.apis.io/wonderful/well-known/wonderful-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wonderful-security.txt
- group: agent
  href: https://artifacts.apis.io/wonderful/well-known/wonderful-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wonderful-well-known.yml
- group: auth
  title: ''
  type: Security
  url: https://www.wonderful.ai/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/wonderful/security/wonderful-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wonderful-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wonderful/security/wonderful-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wonderful-domain-security.yml
- group: other
  href: https://artifacts.apis.io/wonderful/privacy/wonderful-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wonderful-privacy-policy.yml
created: '2026-07-17'
description: Wonderful is an applied-AI company building an enterprise AI platform for critical, high-volume workflows. It combines an AI platform (run any model, any modality, any use case, fully governed) with local deployment teams and a strategic partnership model to help large organizations accelerate AI adoption. Wonderful powers agentic automation for enterprises such as national telecom operators, energy providers, and financial-services firms, covering customer-service containment, collections across millions of clients, internal IT automation, and end-to-end billing resolution, with reported outcomes like a 91.5% containment rate across millions of customers. Backed by Bessemer Venture Partners, Index Ventures, Insight Partners, and IVP. Wonderful sells an enterprise platform with deployment services rather than a self-serve public developer API; its developer documentation is login-gated.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wonderful.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.wonderful.ai over HTTP.
  name: Wonderful MCP Server
  slug: wonderful
modified: '2026-07-21'
name: Wonderful
nav: Providers
network: true
overview: 'Wonderful is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Enterprise AI, AI Agents, and AI Platform.


  Wonderful''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    base: 9.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.74
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 4.8
  previous_composite: 9.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wonderful/wonderful-2026-09-02T170914.png
security:
- kind: domain-security
  name: Wonderful Domain Security
  slug: wonderful-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Wonderful Vulnerability Disclosure
  slug: wonderful-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: wonderful
tags:
- Company
- Artificial Intelligence
- Enterprise AI
- AI Agents
- AI Platform
- Automation
- Customer Service
- Applied AI
website: https://www.wonderful.ai/
---
