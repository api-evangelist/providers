---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 8.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: build
  href: https://artifacts.apis.io/dashlabsai/integrations/dashlabsai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/dashlabsai-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/dashlabsai/plans/dashlabsai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dashlabsai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/dashlabsai/llms/dashlabsai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dashlabsai-llms.txt
- group: agent
  href: https://artifacts.apis.io/dashlabsai/mcp/dashlabsai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dashlabsai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dashlabsai/well-known/dashlabsai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dashlabsai-well-known.yml
- group: other
  href: https://artifacts.apis.io/dashlabsai/hosts/dashlabsai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dashlabsai-hosts.yml
- group: other
  href: https://artifacts.apis.io/dashlabsai/vendors/dashlabsai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dashlabsai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dashlabsai/security/dashlabsai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dashlabsai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dashlabs.ai
- group: docs
  title: ''
  type: Documentation
  url: https://help.dashlabs.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.dashlabs.ai/getting-started/logging-into-dashlabs.ai
- group: operate
  title: ''
  type: Support
  url: https://www.dashlabs.ai/contact
- group: company
  title: ''
  type: Blog
  url: https://www.dashlabs.ai/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.dashlabs.ai/media
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dashlabs.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://app.dashlabs.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dashlabs.ai/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dashlabs.ai/legal/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/66348825
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@dashlabsai
created: '2026-12-15'
description: Dashlabs.ai (Dashboard Labs Corporation, Y Combinator-backed) builds cloud-based, end-to-end clinic management software and a laboratory information system (LIS) for diagnostic clinics, laboratories and hospitals, covering patient intake, an EMR module, test results and billing. Its help center documents the product modules and is published as a GitBook site with llms.txt and a docs MCP server.
image: https://cdn00.dashlabs.app/url_preview_meta_image.png
layout: provider
mcp_servers:
- description: GitBook-hosted documentation MCP server for the Dashlabs.ai help center, advertised by the provider in https://help.dashlabs.ai/llms.txt ("Agents can also search and read this documentation through it
  name: Dashlabs.ai Docs MCP Server
  slug: dashlabs-ai-docs-mcp-server
modified: '2026-12-15'
name: Dashlabs.ai
nav: Providers
network: true
overview: 'Dashlabs.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Laboratory Information System, Clinic Management, and Electronic Health Records.


  Dashlabs.ai''s developer surface includes documentation, getting-started guide, support, engineering blog, pricing, YouTube channel, and 14 more developer resources.'
plans:
- name: Dashlabs.ai Plans Pricing
  plan_count: 2
  slug: dashlabsai-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Dashlabs.ai Rate Limits
  slug: dashlabsai-rate-limits
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 22.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.64
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.3
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 60.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dashlabs.ai Domain Security
  slug: dashlabsai-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: dashlabsai
tags:
- Company
- Healthcare
- Laboratory Information System
- Clinic Management
- Electronic Health Records
- Medical Billing
- Software-as-a-Service
website: https://dashlabs.ai
---
