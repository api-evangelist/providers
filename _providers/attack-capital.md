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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/attack-capital/hosts/attack-capital-hosts.yml
  title: ''
  type: Hosts
  url: hosts/attack-capital-hosts.yml
- group: other
  href: https://artifacts.apis.io/attack-capital/vendors/attack-capital-vendors.yml
  title: ''
  type: Vendors
  url: vendors/attack-capital-vendors.yml
- group: auth
  href: https://artifacts.apis.io/attack-capital/security/attack-capital-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/attack-capital-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://attack.capital/
- group: company
  title: ''
  type: Blog
  url: https://attackcapital.substack.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://attack.capital/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://attack.capital/terms-of-use
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/attack-capital
coverage:
  checked: '2026-12-09'
  detail: attack.capital is a YC-alumni AI venture studio and fund site whose sitemap lists only studio, investment-thesis and legal pages; /docs, /developers and /llms.txt return 404 and api.attack.capital serves no contract.
  evidence:
  - status: 200
    url: https://attack.capital/
  - status: 200
    url: https://attack.capital/sitemap.xml
  - status: 404
    url: https://attack.capital/docs
  - status: 404
    url: https://attack.capital/developers
  - status: 404
    url: https://attack.capital/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-12-09'
description: Attack Capital is a Y Combinator alumni-founded (Winter 2022) AI venture studio and company builder. It works with founders, operators and domain experts to validate ideas and build AI-native SaaS products on a 30-day build cycle, and runs an AI fund that gives investors access to pre-seed and seed investments in Y Combinator-backed companies. It is an investment and company-building firm, not a software vendor, and publishes no public API or developer program.
image: https://attack.capital/main_logo.png
layout: provider
modified: '2026-12-09'
name: Attack Capital
nav: Providers
network: true
overview: 'Attack Capital is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Venture Capital, Venture Studio, Startup Studio, and Artificial Intelligence.


  Attack Capital''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 8.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.6
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Attack Capital Domain Security
  slug: attack-capital-domain-security
  summary_line: TLSv1.3 · HSTS
slug: attack-capital
tags:
- Company
- Venture Capital
- Venture Studio
- Startup Studio
- Artificial Intelligence
- Y Combinator
- Investing
website: https://attack.capital/
---
