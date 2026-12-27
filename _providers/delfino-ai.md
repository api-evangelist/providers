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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 12.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/delfino-ai/llms/delfino-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/delfino-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/delfino-ai/mcp/delfino-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/delfino-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/delfino-ai/well-known/delfino-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/delfino-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/delfino-ai/hosts/delfino-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/delfino-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/delfino-ai/vendors/delfino-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/delfino-ai-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.delfino.ai/blog
- group: company
  title: ''
  type: Website
  url: https://www.delfino.ai/
- group: auth
  href: https://artifacts.apis.io/delfino-ai/security/delfino-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/delfino-ai-domain-security.yml
- group: operate
  title: ''
  type: Support
  url: https://www.delfino.ai/contact
- group: start
  title: ''
  type: Login
  url: https://app.delfino.ai/accounts/login/?next=/accounts/login/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.delfino.ai/privacy
created: '2026-12-15'
description: Delfino AI automates repetitive phone calls that healthcare provider teams make to payors and providers. Its AI-powered platform navigates IVR menus, waits on hold and converses with a live representative to handle eligibility and benefit verification, prior authorization requirement and status checks, and claim status inquiries and follow-up, then shares the answers back. Customers submit call requests with patient information and questions; the company states it uses Vanta to monitor HIPAA compliance. Backed by Y Combinator. No public API, developer documentation or SDK is published on its site.
layout: provider
mcp_servers:
- description: 'Wix platform-generated "Site Visitor Assistant" MCP server for the delfino.ai marketing website, advertised in the site''s own llms.txt. It exposes public website content and generic Wix site APIs; it '
  name: Delfino AI Site MCP (Wix Site Visitor Assistant)
  slug: delfino-ai-site-mcp-wix-site-visitor-assistant
modified: '2026-12-15'
name: Delfino AI
nav: Providers
network: true
overview: 'Delfino AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Voice AI, Revenue Cycle Management, and Insurance Verification.


  Delfino AI''s developer surface includes engineering blog, support, and 9 more developer resources.'
plans:
- name: Delfino AI Plans Pricing
  plan_count: 0
  slug: delfino-ai-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Delfino AI Rate Limits
  slug: delfino-ai-rate-limits
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 12.1
      score: 6.3
      weight: 0.15
    base: 11.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.85
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.2
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 65.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Delfino AI Domain Security
  slug: delfino-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: delfino-ai
tags:
- Company
- Healthcare
- Voice AI
- Revenue Cycle Management
- Insurance Verification
- Prior Authorization
- Phone Automation
website: https://www.delfino.ai/
---
