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
    mcp_server: platform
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
  score: 2.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.corpay.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.corpay.com/login
- group: auth
  href: https://artifacts.apis.io/corpay/security/corpay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corpay-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/corpay
- group: company
  title: ''
  type: Website
  url: https://www.corpay.com
- group: build
  title: ''
  type: Integrations
  url: https://www.corpay.com/ap-automation/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://www.corpay.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.corpay.com/resources
created: '2026-05-04'
description: Corpay (formerly FLEETCOR) is a corporate payments company that provides commercial cards, accounts payable automation, cross-border payment solutions, fuel and fleet cards, and workforce travel management services. The company serves over 800,000 customers globally through its Corpay Complete spend management platform and ERP integrations. A public, openly accessible developer API portal could not be confirmed from the corporate website at the time of this review.
layout: provider
mcp_servers:
- description: Remote MCP server at api.corpay.com over HTTP; 3 tools listed.
  name: Corpay MCP Server
  slug: corpay
modified: '2026-05-04'
name: Corpay
nav: Providers
network: true
overview: 'Corpay is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Corporate Payments, Accounts Payable, Cross-Border Payments, and Commercial Cards.


  Corpay''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 19.5
      score: 7.5
      weight: 0.15
    base: 9.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.48
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 7.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/corpay/corpay-2026-06-20T175038.png
security:
- kind: domain-security
  name: Corpay Domain Security
  slug: corpay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: corpay
tags:
- Payments
- Corporate Payments
- Accounts Payable
- Cross-Border Payments
- Commercial Cards
- Fleet Cards
website: https://www.corpay.com
---
