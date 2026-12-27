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
    consent_identity: signal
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
  score: 3.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://storecashapp.com/
- group: company
  title: ''
  type: Blog
  url: https://www.storecashapp.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.storecashapp.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.storecashapp.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.storecashapp.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/storecash/mcp/storecash-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/storecash-mcp.yml
- group: agent
  href: https://artifacts.apis.io/storecash/llms/storecash-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/storecash-llms.txt
- group: auth
  href: https://artifacts.apis.io/storecash/security/storecash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/storecash-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/storecash/terms/storecash-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/storecash-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/storecash/privacy/storecash-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/storecash-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/storecash/eligibility/storecash-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/storecash-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/storecash/ai-preferences/storecash-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/storecash-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/storecash/data-license/storecash-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/storecash-data-license.yml
created: '2026-07-17'
description: StoreCash, operated by G Cards, Inc., is a Los Angeles-based cashback and payments company whose mobile app (iOS and Android) lets shoppers earn instant, unlimited cashback on everyday purchases at hundreds of online and in-store retailers. Users buy a store card for a purchase amount, receive cashback immediately, then redeem the digital card at checkout like a gift card. The product works with debit and credit cards, stacks with existing store promos, and offers sign-up, referral, and birthday bonuses under a free-trial-then- subscription model. StoreCash also markets a plug-and-play cashback API to businesses and banks to power their own loyalty and engagement, though that B2B API is contact-sales only and not publicly documented. The public website is Wix-hosted and exposes a Wix Site MCP endpoint for agentic AI access.
image: https://static.wixstatic.com/media/9fcfab_db730e80885e4019b5bb52110e3deb09~mv2.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.storecashapp.com over HTTP; 7 tools listed.
  name: StoreCash MCP Server
  slug: storecash-site
modified: '2026-07-21'
name: StoreCash
nav: Providers
network: true
overview: 'StoreCash is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cashback, Rewards, Payments, and Fintech.


  StoreCash''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 13.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.01
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.0
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/storecash/storecash-2026-09-02T160925.png
security:
- kind: domain-security
  name: StoreCash Domain Security
  slug: storecash-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: storecash
tags:
- Company
- Cashback
- Rewards
- Payments
- Fintech
- Loyalty
- Consumer Finance
- Mobile App
website: https://storecashapp.com/
---
