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
    mcp_server: verified
    mcp_tool_quality: three_quarters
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
  score: 11.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/harbor-lab/security/harbor-lab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/harbor-lab-domain-security.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.harborlab.com/blog/feed/
- group: company
  title: ''
  type: Website
  url: https://www.harborlab.com/
- group: start
  title: ''
  type: Login
  url: https://dashboard.harborlab.com/authorization
- group: company
  title: ''
  type: Blog
  url: https://www.harborlab.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.harborlab.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.harborlab.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.harborlab.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/harbor-lab/terms/harbor-lab-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/harbor-lab-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/harbor-lab/privacy/harbor-lab-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/harbor-lab-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/harbor-lab/eligibility/harbor-lab-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/harbor-lab-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/harbor-lab/data-license/harbor-lab-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/harbor-lab-data-license.yml
created: '2026-07-17'
description: Harbor Lab is an AI-powered port cost and disbursement account (DA) management platform for the maritime industry, headquartered in Athens, Greece. Its cloud software helps shipowners, ship managers, charterers, and port agents manage port calls, validate and approve disbursement accounts, benchmark and negotiate port service pricing across a marketplace of thousands of port service providers, and automate payment and settlement — improving operational efficiency, digitizing the process, and delivering cost transparency across port cost management. The company is backed by Speedinvest, VentureFriends, Atomico, and others. As of this profile Harbor Lab exposes a web dashboard product only; no public API, developer portal, or documentation surface was found.
image: https://dashboard.harborlab.com/img/pwa/logo-192x192.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.harborlab.com over HTTP; 9 tools listed.
  name: Harbor Lab MCP Server
  slug: harbor-lab
modified: '2026-10-06'
name: Harbor Lab
nav: Providers
network: true
overview: 'Harbor Lab is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Maritime, Shipping, Port Operations, and Disbursement Accounts.


  Harbor Lab''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.43
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - greece
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  previous_composite: 12.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/harbor-lab/harbor-lab-2026-07-25T220741.png
security:
- kind: domain-security
  name: Harbor Lab Domain Security
  slug: harbor-lab-domain-security
  summary_line: TLSv1.3 · DMARC
slug: harbor-lab
tags:
- Company
- Maritime
- Shipping
- Port Operations
- Disbursement Accounts
- Cost Management
- Logistics
- Software-as-a-Service
website: https://www.harborlab.com/
---
