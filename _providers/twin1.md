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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.twin1.ai/
- group: auth
  href: https://artifacts.apis.io/twin1/security/twin1-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/twin1-trust-center.yml
- group: design
  href: https://artifacts.apis.io/twin1/conformance/twin1-conformance.yml
  title: ''
  type: Conformance
  url: conformance/twin1-conformance.yml
- group: agent
  href: https://artifacts.apis.io/twin1/llms/twin1-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/twin1-llms.txt
- group: other
  href: https://artifacts.apis.io/twin1/hosts/twin1-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/twin1-hosts.yml
- group: build
  href: https://artifacts.apis.io/twin1/integrations/twin1-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/twin1-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/twin1/vendors/twin1-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/twin1-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.twin1.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://twin1.ai/guides/keep-retiring-expert-knowledge
- group: company
  title: ''
  type: Website
  url: https://twin1.ai/
- group: auth
  href: https://artifacts.apis.io/twin1/security/twin1-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/twin1-domain-security.yml
- group: company
  title: ''
  type: About
  url: https://twin1.ai/about
- group: operate
  title: ''
  type: FAQ
  url: https://twin1.ai/faq
- group: operate
  title: ''
  type: Support
  url: https://twin1.ai/support
- group: company
  title: ''
  type: Newsroom
  url: https://twin1.ai/news
- group: company
  title: ''
  type: Careers
  url: https://twin1.ai/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://twin1.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://twin1.ai/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/twin-1-ai/
- group: other
  title: ''
  type: X
  url: https://x.com/twin1ai
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://twin1.ai/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://twin1.ai/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://twin1.ai/ai-governance
coverage:
  checked: '2026-12-24'
  detail: 'Twin1 sells its AI digital twin only as an end-user enterprise product: twin1.ai, its llms.txt index and sitemap list no developer docs, API reference, SDK or MCP server, the only ''API'' mentions are the Zoom and Google APIs Twin1 itself consumes, and its Vanta trust center is request-access only.'
  evidence:
  - status: 200
    url: https://twin1.ai/llms.txt
  - status: 200
    url: https://twin1.ai/sitemap.xml
  - status: 200
    url: https://twin1.ai/zoom_connector
  - status: 200
    url: https://trust.twin1.ai/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: 'Twin1 AI gives every professional an AI digital twin: a secure, permission-aware model of one person''s knowledge, context and judgment that answers colleagues and completes work on their behalf, learning from email, documents, Slack, Teams, calendars and Zoom under the person''s existing access rights. Built for law firms, financial services and enterprise teams, it offers Full SaaS, Single Tenant and Private Cloud deployment with US, EU/UK, Singapore and Australia data residency. Twin-1 AI, Inc. is based in San Mateo, California and London and is backed by Bessemer Venture Partners. Twin1 publishes no public developer API.'
image: https://twin1.ai/images/og/og-default.png
layout: provider
modified: '2026-12-24'
name: Twin1
nav: Providers
network: true
overview: 'Twin1 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Digital Twin, Knowledge Management, and Enterprise.


  Twin1''s developer surface includes documentation, FAQ, support, and 20 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    base: 16.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.57
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 0.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Twin1 Domain Security
  slug: twin1-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Twin1 Trust Center
  slug: twin1-trust-center
  summary_line: SOC 2 Type II, ISO/IEC 27001:2022, Google CASA Tier 2
slug: twin1
tags:
- Company
- Artificial Intelligence
- Digital Twin
- Knowledge Management
- Enterprise
- Legal Tech
- Financial Services
website: https://twin1.ai/
---
