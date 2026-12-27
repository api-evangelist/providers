---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/titratelab-com/plans/titratelab-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/titratelab-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/titratelab-com/llms/titratelab-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/titratelab-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/titratelab-com/well-known/titratelab-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/titratelab-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/titratelab-com/hosts/titratelab-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/titratelab-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/titratelab-com/vendors/titratelab-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/titratelab-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://titratelab.com/terms
- group: auth
  title: ''
  type: Security
  url: https://titratelab.com/security
- group: operate
  title: ''
  type: Roadmap
  url: https://titratelab.com/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://titratelab.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://titratelab.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://titratelab.com/press
- group: start
  title: ''
  type: Login
  url: https://titratelab.com/auth/login
- group: docs
  title: ''
  type: Documentation
  url: https://titratelab.com/research/guides/lab-testing-101
- group: auth
  href: https://artifacts.apis.io/titratelab-com/security/titratelab-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/titratelab-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/titratelab-com/security/titratelab-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/titratelab-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://titratelab.com/
coverage:
  checked: '2026-11-26'
  detail: Provider documentation pages exist but no machine‑readable API specification was found.
  evidence:
  - status: 200
    url: https://titratelab.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: TitrateLab provides public peptide lab reports, vendor evidence and observed prices, connecting source records with testing dates, coverage and clear limitations. It serves as an independent evidence platform for the peptide market, not a vendor, manufacturer, medical provider or paid‑review directory.
image: https://titratelab.com/og/home.png?v=coas-124833
layout: provider
modified: '2026-11-26'
name: TitrateLab
nav: Providers
network: true
overview: 'TitrateLab is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Peptide, Evidence, Market Data, Open Data, and Research.


  TitrateLab''s developer surface includes pricing, documentation, and 14 more developer resources.'
plans:
- name: TitrateLab Plans Pricing
  plan_count: 6
  slug: titratelab-com-plans-pricing
random_paper: 32
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.64
      facet: regulatory
      mean: 20.6
      score: 24.9
      weight: 0.15
    base: 21.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.41
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 24.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TitrateLab Domain Security
  slug: titratelab-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TitrateLab Vulnerability Disclosure
  slug: titratelab-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: titratelab-com
tags:
- Peptide
- Evidence
- Market Data
- Open Data
- Research
website: https://titratelab.com/
---
