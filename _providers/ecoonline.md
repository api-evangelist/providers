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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/ecoonline/llms/ecoonline-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ecoonline-llms.txt
- group: auth
  href: https://artifacts.apis.io/ecoonline/well-known/ecoonline-insights-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ecoonline-insights-security.txt
- group: agent
  href: https://artifacts.apis.io/ecoonline/well-known/ecoonline-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ecoonline-well-known.yml
- group: other
  href: https://artifacts.apis.io/ecoonline/hosts/ecoonline-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ecoonline-hosts.yml
- group: other
  href: https://artifacts.apis.io/ecoonline/vendors/ecoonline-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ecoonline-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.ecoonline.com/contact-support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ecoonline.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.ecoonline.com/news/ecoonline-earns-dual-g2-leader-recognition/
- group: start
  title: ''
  type: Login
  url: https://www.info.ecoonline.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.ecoonline.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EcoOnline
- group: auth
  href: https://artifacts.apis.io/ecoonline/security/ecoonline-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ecoonline-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ecoonline.com
coverage:
  checked: '2026-12-13'
  detail: The provider's documentation is served as a JavaScript‑rendered SPA, preventing the crawler from retrieving a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://www.ecoonline.com/whitepapers/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-13'
description: EcoOnline provides cloud‑based health, safety and environmental (HSE) software solutions for chemical management, incident reporting, risk assessment, ESG reporting and lone‑worker safety. Their platform helps organisations automate compliance, manage safety data, and reduce workplace incidents across multiple countries.
image: https://www.ecoonline.com/wp-content/uploads/2026/11/image-9.webp
layout: provider
modified: '2026-12-13'
name: Ecoonline
nav: Providers
network: true
overview: 'Ecoonline is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Safety, Environmental, and Software.


  Ecoonline''s developer surface includes support, engineering blog, and 11 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 12.1
      score: 15.3
      weight: 0.15
    base: 13.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.35
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 67.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ecoonline Domain Security
  slug: ecoonline-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ecoonline
tags:
- Company
- Health
- Safety
- Environmental
- Software
- Compliance
website: https://ecoonline.com
---
