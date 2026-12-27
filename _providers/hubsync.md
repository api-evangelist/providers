---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://hubsync.com/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/hubsync/security/hubsync-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hubsync-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hubsync.com/
- group: company
  title: ''
  type: Blog
  url: https://hubsync.com/blog
- group: operate
  title: ''
  type: Support
  url: https://hubsync.com/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hubsync
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hubsync.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hubsync.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/hubsync/llms/hubsync-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hubsync-llms.txt
- group: agent
  href: https://artifacts.apis.io/hubsync/mcp/hubsync-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hubsync-mcp.yml
- group: design
  href: https://artifacts.apis.io/hubsync/conformance/hubsync-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hubsync-conformance.yml
- group: auth
  href: https://artifacts.apis.io/hubsync/conformance/hubsync-conformance.yml
  title: ''
  type: Compliance
  url: conformance/hubsync-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/hubsync/plans/hubsync-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hubsync-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hubsync/rate-limits/hubsync-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hubsync-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/hubsync/lifecycle/hubsync-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hubsync-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/hubsync/terms/hubsync-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hubsync-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hubsync/privacy/hubsync-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hubsync-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hubsync/eligibility/hubsync-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hubsync-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hubsync/ai-preferences/hubsync-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hubsync-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hubsync/data-license/hubsync-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hubsync-data-license.yml
coverage:
  checked: '2026-08-22'
  detail: 'HubSync markets an MCP server and bi-directional REST integrations with CCH Axcess, Thomson Reuters and SurePrep, but its only documentation host is a Docsie portal whose content API answers {"error": "Invalid token."} without a customer token, its Integrations and MCP shelves are absent from the public sitemap, and each CPA firm''s tenant at <firm>.hubsync.com refuses anonymous requests with HTTP 403 — so no contract, endpoint or tool list is reachable without an active firm subscription.'
  evidence:
  - status: 403
    url: https://api.docsie.io/api_v2/006/deployment/deployment_SEgpqVq42BLzmcNdl/
  - status: 403
    url: https://eisneramper.hubsync.com/
  - status: 404
    url: https://hubsync.com/openapi.json
  - status: 200
    url: https://docs.hubsync.com/?doc=release-notes/release-notes
  reason: customer-only-docs
  state: gated
created: '2026-08-22'
description: 'HubSync is an AI-powered, end-to-end tax and accounting workflow platform built for CPA firms, founded in 2019 by John McGowan and headquartered in Franklin, Tennessee. The SaaS platform unifies the engagement lifecycle in one interface: engagement letter generation and tracking, tax organizers and prepared-by-client data collection, document management, e-signature (including IRS Form 8879), batch federal and state extensions, tax return breakup and delivery, e-file status tracking, web-based tax workpapers, firm analytics dashboards, and integrated bill-and-pay. Its HubSync Halo layer adds agentic AI orchestration across those stages. HubSync publishes an llms.txt and states that it ships a Model Context Protocol (MCP) server and bi-directional API integrations with CCH Axcess/ProSystem fx, Thomson Reuters GoSystem/UltraTax and SurePrep, but it publishes no public developer portal, API reference, OpenAPI description or endpoint documentation — the entire integration surface
  is provisioned per customer firm.'
image: https://hubsync.com/hubfs/HubSync_primary-logo-white-color.svg
layout: provider
mcp_servers:
- description: 'HubSync publicly states, in its own llms.txt and on its AI product page, that it operates an MCP server that third-party assistants (Microsoft Copilot, Claude, ChatGPT) connect to. The server is real '
  name: HubSync MCP Server
  slug: hubsync-mcp-yml
modified: '2026-10-06'
name: HubSync
nav: Providers
network: true
overview: 'HubSync is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Tax, Accounting, Workflow Automation, and Document Management.


  HubSync''s developer surface includes engineering blog, support, and 18 more developer resources.'
plans:
- name: HubSync Plans Pricing
  plan_count: 0
  slug: hubsync-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: HubSync Rate Limits
  slug: hubsync-rate-limits
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    base: 17.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.89
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 17.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hubsync/hubsync-2026-09-02T145749.png
security:
- kind: domain-security
  name: HubSync Domain Security
  slug: hubsync-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: hubsync
tags:
- Company
- Tax
- Accounting
- Workflow Automation
- Document Management
- E-Signature
- Professional Services
- Artificial Intelligence
- MCP
- Software-as-a-Service
website: https://hubsync.com/
---
