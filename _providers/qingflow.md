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
  band: agent-ready
  band_gated_from: agent-native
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
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
asyncapis:
- description: ''
  name: Qingflow Webhooks
  slug: qingflow-webhooks
common:
- group: company
  title: ''
  type: Blog
  url: https://qingflow.com/blog/
- group: company
  title: ''
  type: Website
  url: https://qingflow.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://qingflow.com/product/open-platform
- group: docs
  title: ''
  type: Documentation
  url: https://help.qingflow.com/help-docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.qingflow.com/index
- group: operate
  title: ''
  type: Support
  url: https://help.qingflow.com/help-docs/
- group: company
  title: ''
  type: Blog
  url: https://news.qingflow.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://qingflow.com/price
- group: start
  title: ''
  type: SignUp
  url: https://qingflow.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://qingflow.com/agreement/service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://qingflow.com/agreement/privacy
- group: design
  href: https://artifacts.apis.io/qingflow/asyncapi/qingflow-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/qingflow-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/qingflow/security/qingflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qingflow-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/qingflow/llms/qingflow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qingflow-llms.txt
created: '2026-07-17'
description: Qingflow (轻流) is an AI-powered no-code and low-code business management platform that lets enterprises build digital operations systems — forms, workflows and approval processes, portals, reports, data management, and automation — without writing code. Its Open Platform exposes OpenAPI interfaces, an outbound Webhook connector, single sign-on / account integration, and no-code connectors (Q-Linker, Q-Source) for pushing and collecting data across systems such as DingTalk, WeChat Work, and Feishu. Qingflow also ships AI features (QingClaw assistant, QingBuilder one-sentence app generation) and prebuilt ERP/CRM/OA/project-management solution templates. The company is backed by Qiming Venture Partners.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/qingflow.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.qingflow.com over HTTP.
  name: qingflow MCP Server
  slug: qingflow
modified: '2026-10-06'
name: qingflow
nav: Providers
network: true
overview: 'qingflow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, No-Code, Low-Code, Workflows, and Automation.


  The qingflow catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  qingflow''s developer surface includes engineering blog, documentation, getting-started guide, support, pricing, signup flow, and 8 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 26.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.5
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 31.4
    discoverability: 58.3
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 24.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/qingflow/qingflow-2026-09-02T152503.png
security:
- kind: domain-security
  name: qingflow Domain Security
  slug: qingflow-domain-security
  summary_line: TLSv1.2 · DMARC
slug: qingflow
tags:
- Company
- No-Code
- Low-Code
- Workflows
- Automation
- Business Process Management
- Open Platform
- Enterprise Software
- Forms
- China
website: https://qingflow.com
---
