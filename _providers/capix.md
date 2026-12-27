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
- group: other
  href: https://artifacts.apis.io/capix/hosts/capix-hosts.yml
  title: ''
  type: Hosts
  url: hosts/capix-hosts.yml
- group: other
  href: https://artifacts.apis.io/capix/vendors/capix-vendors.yml
  title: ''
  type: Vendors
  url: vendors/capix-vendors.yml
- group: auth
  href: https://artifacts.apis.io/capix/security/capix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/capix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.capix.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.capix.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.capix.ai/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.capix.ai/legal/privacy-policy
created: '2026-12-09'
description: Capix (Capix, Inc., New York, NY; Y Combinator S22) uses AI to instantly find and aggregate accurate, up-to-date private company data. Its natural-language search lets investment bankers and private equity firms automate deal sourcing, for example finding strategic buyers or recently funded companies by sector, location and leadership profile, with contact information included in firm profiles. The product is in private beta and publishes no public API or developer documentation.
image: https://cdn.prod.website-files.com/677d2a76d839dc35bbeacc54/6989034e0357c7049c1f1183_Screenshot%202026-02-08%20at%204.42.15%E2%80%AFPM.png
layout: provider
modified: '2026-12-09'
name: Capix
nav: Providers
network: true
overview: 'Capix is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Private Equity, Deal Sourcing, and Company Data.


  Capix''s developer surface includes engineering blog and 6 more developer resources.'
plans:
- name: Capix Plans Pricing
  plan_count: 0
  slug: capix-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Capix Rate Limits
  slug: capix-rate-limits
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.72
      facet: regulatory
      mean: 20.4
      score: 8.9
      weight: 0.15
    base: 8.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.96
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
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
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Capix Domain Security
  slug: capix-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: capix
tags:
- Company
- Artificial Intelligence
- Private Equity
- Deal Sourcing
- Company Data
- Investment Banking
- Market Intelligence
website: https://www.capix.ai/
---
