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
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/justlife/security/justlife-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/justlife-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/justlife/llms/justlife-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/justlife-llms.txt
- group: company
  title: ''
  type: Website
  url: https://justlife.com
- group: company
  title: ''
  type: Blog
  url: https://www.justlife.com/blog/en-AE
- group: operate
  title: ''
  type: Support
  url: https://www.justlife.com/en-AE/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.justlife.com/en-AE/my-account/help/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.justlife.com/en-AE/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.justlife.com/en-AE/privacy
- group: company
  title: ''
  type: Careers
  url: https://career.justlife.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/justlifemena
- group: commercial
  href: https://artifacts.apis.io/justlife/terms/justlife-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/justlife-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/justlife/privacy/justlife-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/justlife-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/justlife/eligibility/justlife-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/justlife-eligibility.yml
created: '2026-07-17'
description: Justlife is the Middle East's leading home-services super app, connecting customers with vetted professionals for on-demand cleaning, beauty and wellness, healthcare-at-home, laundry, and home maintenance. Founded in 2015 by Cagatay Ozcan and Kerem Kuyucu, the company operates across the UAE, Saudi Arabia, Kuwait, Qatar, Oman, and Bahrain through its consumer mobile apps and website. Justlife publishes no public developer API; this profile captures its public web, policy, security, and AI-agent (llms.txt) surface for the API Evangelist network.
image: https://deax38zvkau9d.cloudfront.net/prod/assets/static/rounded1.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.justlife.com over HTTP.
  name: Justlife MCP Server
  slug: justlife
modified: '2026-07-19'
name: Justlife
nav: Providers
network: true
overview: 'Justlife is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Home Services, Marketplace, Cleaning, and Beauty and Wellness.


  Justlife''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 12.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.13
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 12.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/justlife/justlife-2026-07-25T223341.png
security:
- kind: domain-security
  name: Justlife Domain Security
  slug: justlife-domain-security
  summary_line: TLSv1.3 · DMARC
slug: justlife
tags:
- Company
- Home Services
- Marketplace
- Cleaning
- Beauty and Wellness
- Healthcare
- Consumer App
- Middle East
website: https://justlife.com
---
