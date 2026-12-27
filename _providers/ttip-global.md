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
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/ttip-global/llms/ttip-global-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ttip-global-llms.txt
- group: agent
  href: https://artifacts.apis.io/ttip-global/well-known/ttip-global-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ttip-global-well-known.yml
- group: other
  href: https://artifacts.apis.io/ttip-global/hosts/ttip-global-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ttip-global-hosts.yml
- group: other
  href: https://artifacts.apis.io/ttip-global/vendors/ttip-global-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ttip-global-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ttip-global/security/ttip-global-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ttip-global-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ttipglobal.com/
- group: company
  title: ''
  type: Blog
  url: https://www.ttipglobal.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.ttipglobal.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ttipglobal.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ttipglobal.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ttip-global/
coverage:
  checked: '2026-12-24'
  detail: TTIP Global is a UK industrial-technology consulting and expert-network firm on a Wix site whose pages-sitemap lists only service, blog and legal pages; no API, developer portal or docs exist, /openapi.json and /api-docs 404, /mcp 403s on the Wix edge for any path, and api.ttipglobal.com does not resolve.
  evidence:
  - status: 200
    url: https://www.ttipglobal.com/pages-sitemap.xml
  - status: 404
    url: https://www.ttipglobal.com/openapi.json
  - status: 404
    url: https://www.ttipglobal.com/api-docs
  - status: 403
    url: https://www.ttipglobal.com/mcp
  reason: not-a-software-company
  state: none
created: '2026-12-24'
description: TTIP Global ("The Industrial Growth Experts") is the trading name of TTIP Consulting Ltd, a company registered in England and Wales (Company Number 11736047), founded by Prof Andy Wynn. It gives companies and investors rapid access to senior practitioners across advanced materials, manufacturing, semiconductors, aerospace, cleantech, energy and industrial technology, through expert calls, sprints, assessments and teams, plus its TTIP Rise (start-up commercial growth), TTIP Strategy (growth, M&A and manufacturing scale-up for established companies) and TTIP Talent (recruitment, training and coaching) services. No public API, developer portal or documentation was found on its website.
image: https://static.wixstatic.com/media/331600_40d9526d499247fb9696cde1dc3777cb~mv2.png
layout: provider
modified: '2026-12-24'
name: TTIP Global
nav: Providers
network: true
overview: 'TTIP Global is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consulting, Industrial Technology, Advanced Materials, and Manufacturing.


  TTIP Global''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 11.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.43
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TTIP Global Domain Security
  slug: ttip-global-domain-security
  summary_line: TLSv1.3 · HSTS
slug: ttip-global
tags:
- Company
- Consulting
- Industrial Technology
- Advanced Materials
- Manufacturing
- Expert Network
- United Kingdom
website: https://www.ttipglobal.com/
---
