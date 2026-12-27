---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
- group: commercial
  href: https://artifacts.apis.io/autonomous-technologies-group/plans/autonomous-technologies-group-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/autonomous-technologies-group-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/autonomous-technologies-group/llms/autonomous-technologies-group-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/autonomous-technologies-group-llms.txt
- group: other
  href: https://artifacts.apis.io/autonomous-technologies-group/hosts/autonomous-technologies-group-hosts.yml
  title: ''
  type: Hosts
  url: hosts/autonomous-technologies-group-hosts.yml
- group: build
  href: https://artifacts.apis.io/autonomous-technologies-group/integrations/autonomous-technologies-group-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/autonomous-technologies-group-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/autonomous-technologies-group/vendors/autonomous-technologies-group-vendors.yml
  title: ''
  type: Vendors
  url: vendors/autonomous-technologies-group-vendors.yml
- group: auth
  href: https://artifacts.apis.io/autonomous-technologies-group/security/autonomous-technologies-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autonomous-technologies-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://becomeautonomous.com/
- group: company
  title: ''
  type: About
  url: https://atg.science/
- group: start
  title: ''
  type: SignUp
  url: https://becomeautonomous.com/apply
- group: operate
  title: ''
  type: Support
  url: https://becomeautonomous.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://becomeautonomous.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://atg.science/journal
- group: company
  title: ''
  type: Careers
  url: https://atg.science/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/autonomous-technologies-group/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/a____t____g
coverage:
  checked: '2026-12-09'
  detail: ATG ships Autonomous as an invitation-only consumer wealth app (advice via Autonomous Wealth Management LLC, an SEC RIA); neither becomeautonomous.com nor atg.science publishes docs, a spec or any developer surface, and becomeautonomous.com/openapi.json, /docs and /api-docs all return 404.
  evidence:
  - status: 404
    url: https://becomeautonomous.com/openapi.json
  - status: 404
    url: https://becomeautonomous.com/docs
  - status: 200
    url: https://becomeautonomous.com/apply
  - status: 200
    url: https://atg.science/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-09'
description: 'Autonomous Technologies Group (ATG) is a New York-based applied AI research lab that builds Autonomous, an invitation-only system designed to be a superintelligent financial companion: a secure financial vault that monitors a household''s assets, builds an understanding of the person, family and goals, and proactively surfaces and acts on rebalancing, tax-loss harvesting, tax planning and wire review. Advisory services are provided by Autonomous Wealth Management LLC, an SEC-registered investment adviser, with accounts custodied at Apex Clearing Corporation. ATG publishes no public API or developer program.'
image: https://becomeautonomous.com/images/autonomous-logo.svg
layout: provider
modified: '2026-12-09'
name: Autonomous Technologies Group
nav: Providers
network: true
overview: 'Autonomous Technologies Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Wealth Management, Personal Finance, and Financial Services.


  Autonomous Technologies Group''s developer surface includes signup flow, support, engineering blog, and 12 more developer resources.'
plans:
- name: Autonomous Technologies Group Plans Pricing
  plan_count: 1
  slug: autonomous-technologies-group-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Autonomous Technologies Group Rate Limits
  slug: autonomous-technologies-group-rate-limits
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 14.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.59
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Autonomous Technologies Group Domain Security
  slug: autonomous-technologies-group-domain-security
  summary_line: TLSv1.3 · DMARC
slug: autonomous-technologies-group
tags:
- Company
- Artificial Intelligence
- Wealth Management
- Personal Finance
- Financial Services
- Investment Advisory
- Fintech
website: https://becomeautonomous.com/
---
