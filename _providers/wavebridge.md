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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/wavebridge/llms/wavebridge-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wavebridge-llms.txt
- group: other
  href: https://artifacts.apis.io/wavebridge/hosts/wavebridge-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wavebridge-hosts.yml
- group: build
  href: https://artifacts.apis.io/wavebridge/integrations/wavebridge-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/wavebridge-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/wavebridge/vendors/wavebridge-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wavebridge-vendors.yml
- group: auth
  href: https://artifacts.apis.io/wavebridge/security/wavebridge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wavebridge-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wavebridge.com/en
- group: company
  title: ''
  type: About
  url: https://www.wavebridge.com/en/about
- group: company
  title: ''
  type: Blog
  url: https://insights.wavebridge.com
- group: start
  title: ''
  type: Login
  url: https://prime.wavebridge.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wavebridgeprivacy.notion.site/Privacy-Policy-1a153d625be580c49827ebc0e4d962f6
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wavebridge/
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/wavebridge
created: '2026-12-24'
description: Wavebridge, Inc. is a Seoul-founded (2018) institutional digital asset company that describes itself as the global digital asset partner for institutions. It provides custody, OTC trading and block-deal brokerage, settlement, and a digital asset management platform with tax, accounting and balance/PnL reporting, alongside the Wave Pricing Engine for derivatives pricing. It is a registered Korean VASP with ISMS certification, operates the Wavebridge Prime platform, and runs a European arm, Wavebridge EU UAB, registered in Vilnius, Lithuania. No public developer API or documentation is published on its site.
image: https://wavebridge.com/assets/logo/og.png
layout: provider
modified: '2026-12-24'
name: Wavebridge
nav: Providers
network: true
overview: 'Wavebridge is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Assets, Cryptocurrency, Custody, and Institutional Finance.


  Wavebridge''s developer surface includes engineering blog and 11 more developer resources.'
plans:
- name: Wavebridge Plans Pricing
  plan_count: 0
  slug: wavebridge-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Wavebridge Rate Limits
  slug: wavebridge-rate-limits
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.46
      facet: regulatory
      mean: 20.6
      score: 10.9
      weight: 0.15
    base: 9.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.37
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 10.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wavebridge Domain Security
  slug: wavebridge-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wavebridge
tags:
- Company
- Digital Assets
- Cryptocurrency
- Custody
- Institutional Finance
- Trading
- Fintech
- South Korea
website: https://www.wavebridge.com/en
---
