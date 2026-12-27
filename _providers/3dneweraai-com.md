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
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 22.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for 3D New Era AI platform, documented at the developer docs.
  name: 3D New Era AI API
  slug: 3d-new-era-ai-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/3dneweraai-com/llms/3dneweraai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/3dneweraai-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/3dneweraai-com/mcp/3dneweraai-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/3dneweraai-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/3dneweraai-com/well-known/3dneweraai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/3dneweraai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/3dneweraai-com/hosts/3dneweraai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/3dneweraai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/3dneweraai-com/vendors/3dneweraai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/3dneweraai-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://3dneweraai.com/press/
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/leandrodaf/3d-new-era-ai/releases/latest
- group: auth
  href: https://artifacts.apis.io/3dneweraai-com/security/3dneweraai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/3dneweraai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://3dneweraai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://3dneweraai.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://3dneweraai.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://3dneweraai.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://3dneweraai.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://3dneweraai.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/3dneweraai-com/terms/3dneweraai-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/3dneweraai-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/3dneweraai-com/privacy/3dneweraai-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/3dneweraai-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/3dneweraai-com/eligibility/3dneweraai-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/3dneweraai-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/3dneweraai-com/data-license/3dneweraai-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/3dneweraai-com-data-license.yml
coverage:
  checked: '2026-10-31'
  detail: Docs are rendered client‑side JavaScript, no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://3dneweraai.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-31'
description: 3D New Era AI offers an open-source architecture and interiors editor powered by a multi‑modal conversational AI. Users can design homes by speaking to the AI, which draws, furnishes, lights, and renders realistic images in real time. The platform runs on Windows, macOS, and Linux, and includes an MCP server for extensibility. It aims to democratize high‑quality interior design through accessible AI tools.
image: https://3dneweraai.com/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.3dneweraai.com requiring OAuth.
  name: 3D New Era AI MCP Server
  slug: 3dneweraai-com-mcp-yml
modified: '2026-10-31'
name: 3D New Era AI
nav: Providers
network: true
overview: '3D New Era AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Architecture, Interior Design, Open Source, and Multi-Modal.


  3D New Era AI''s developer surface includes changelog, documentation, API reference, pricing, and 14 more developer resources.'
plans:
- name: 3D New Era AI Plans Pricing
  plan_count: 0
  slug: 3dneweraai-com-plans-pricing
random_paper: 39
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 17.9
      score: 14.1
      weight: 0.15
    base: 16.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.78
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 68.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/3dneweraai-com/3dneweraai-com-2026-12-08T090510.png
security:
- kind: domain-security
  name: 3D New Era AI Domain Security
  slug: 3dneweraai-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: 3dneweraai-com
tags:
- Artificial Intelligence
- Architecture
- Interior Design
- Open Source
- Multi-Modal
website: https://3dneweraai.com/
---
