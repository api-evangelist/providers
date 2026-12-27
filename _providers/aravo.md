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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/aravo/security/aravo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aravo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aravo.com/
- group: start
  title: ''
  type: CustomerPortal
  url: https://aravo.my.site.com/
- group: operate
  title: ''
  type: Support
  url: https://aravo.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://aravo.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://aravo.com/feed/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aravo.com/lp/aravo-solutions-privacy-policy/
- group: company
  title: ''
  type: Press
  url: https://aravo.com/press-releases/
- group: company
  title: ''
  type: Partners
  url: https://aravo.com/partner-integrations/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aravo-solutions/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/aravo
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCwMoKa7-Zznupeinre7h4qw
- group: agent
  href: https://artifacts.apis.io/aravo/well-known/aravo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aravo-well-known.yml
- group: design
  href: https://artifacts.apis.io/aravo/conformance/aravo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aravo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aravo/llms/aravo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aravo-llms.txt
- group: other
  href: https://artifacts.apis.io/aravo/privacy/aravo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aravo-privacy-policy.yml
coverage:
  checked: '2026-08-06'
  detail: Aravo publishes no developer host (developer/docs/api.aravo.com all NXDOMAIN) and its only API documentation sits inside the Aravo Customer Portal, a Salesforce Experience Cloud site whose every path 301s then JS-redirects to https://aravo.my.site.com/login?ec=302, so the SOAP/REST integration framework it markets is describable only from marketing prose.
  evidence:
  - status: 301
    url: https://aravo.my.site.com/s/
  - status: 200
    url: https://aravo.my.site.com/.well-known/openid-configuration
  - status: 404
    url: https://aravo.com/.well-known/agent-card.json
  - status: 404
    url: https://aravo.com/openapi.json
  - status: 404
    url: https://aravo.com/llms.txt
  reason: customer-only-docs
  state: gated
created: '2026-08-06'
description: Aravo Solutions is a San Francisco based enterprise software company providing third-party risk management (TPRM), supplier and procurement risk management, and governance, risk and compliance software. Its Intelligence First platform covers vendor nomination and intake, onboarding, due diligence, continuous monitoring, contracts, performance management, issue remediation and offboarding, with risk-domain applications for anti-bribery and corruption, data privacy and GDPR, information security, ESG, DORA and the German Supply Chain Due Diligence Act (LkSG). Aravo markets an integration framework that exchanges data with ERP, procure-to-pay, accounts payable and GRC systems, and with risk-intelligence providers including Refinitiv World-Check One, LexisNexis, Dow Jones, BitSight, SecurityScorecard, RapidRatings and Dun & Bradstreet, over SOAP and REST web-services APIs in XML and JSON. That API surface is described only on marketing pages; the reference documentation sits behind
  the login-gated Aravo customer portal.
image: https://aravo.com/wp-content/themes/aravo/img/logo-desktop-v2.svg
layout: provider
mcp_servers:
- description: Remote MCP server at aravo.com over HTTP.
  name: Aravo MCP Server
  slug: aravo
modified: '2026-08-06'
name: Aravo
nav: Providers
network: true
overview: 'Aravo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Third-Party Risk Management, Supplier Risk Management, Governance Risk and Compliance, and Vendor Management.


  Aravo''s developer surface includes support, engineering blog, YouTube channel, and 13 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 9.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.15
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 53.3
    operational_transparency: 0.0
  previous_composite: 10.1
  provenance:
    conformance: derived
    mcp: site-plugin
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aravo/aravo-2026-08-07T161612.png
security:
- kind: domain-security
  name: Aravo Domain Security
  slug: aravo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aravo
tags:
- Company
- Third-Party Risk Management
- Supplier Risk Management
- Governance Risk and Compliance
- Vendor Management
- Continuous Monitoring
- Compliance
- Enterprise Software
website: https://aravo.com/
---
