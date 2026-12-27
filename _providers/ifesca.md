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
    agent_skills: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/ifesca/well-known/ifesca-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ifesca-well-known.yml
- group: agent
  href: https://artifacts.apis.io/ifesca/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/ifesca/changelog/ifesca-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ifesca-changelog.yml
- group: agent
  href: https://artifacts.apis.io/ifesca/llms/ifesca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ifesca-llms.txt
- group: other
  href: https://artifacts.apis.io/ifesca/hosts/ifesca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ifesca-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ifesca.de/en/contact/legal-notice/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ifesca.de/datenschutz
- group: company
  title: ''
  type: Newsroom
  url: https://www.ifesca.de/en/news/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.ifesca.de/en/developers/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.ifesca.de/entwickler/release-notes/
- group: company
  title: ''
  type: Blog
  url: https://blog.ifesca.de/
- group: auth
  href: https://artifacts.apis.io/ifesca/security/ifesca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ifesca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ifesca.de/en/
coverage:
  checked: '2026-12-04'
  detail: Developer portal pages render via JavaScript and provide no machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://www.ifesca.de/en/developers/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-03'
description: Ifesca GmbH provides comprehensive energy management solutions for industrial sectors, including energy screening, load and storage management, charging management, and optimal expansion planning. Their platform supports self‑generation systems, demand and generation forecasts, and prosumer‑residual load balancing, serving industries such as glass, steel, logistics, vehicle manufacturing, and paper. The company also offers services for grid operators, suppliers, and balancing group managers, aiming to improve efficiency and sustainability across the energy value chain.
layout: provider
modified: '2026-12-03'
name: ifesca GmbH
nav: Providers
network: true
overview: 'ifesca GmbH is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Management, Industrial, and Sustainability.


  ifesca GmbH''s developer surface includes changelog, engineering blog, and 11 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 13.2
      score: 7.2
      weight: 0.15
    base: 14.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.3
  coverage:
    artifact_dirs: 13
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 53.6
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.3
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ifesca/ifesca-2026-12-08T215910.png
security:
- kind: domain-security
  name: ifesca GmbH Domain Security
  slug: ifesca-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ifesca
tags:
- Company
- Energy
- Management
- Industrial
- Sustainability
website: https://www.ifesca.de/en/
---
