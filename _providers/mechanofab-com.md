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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for MechanoFab providing manufacturing analysis tools.
  name: MechanoFab API
  slug: mechanofab-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/mechanofab-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/mechanofab-com/llms/mechanofab-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mechanofab-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/mechanofab-com/well-known/mechanofab-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mechanofab-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mechanofab-com/hosts/mechanofab-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mechanofab-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mechanofab-com/vendors/mechanofab-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mechanofab-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.mechanofab.com/sign-in
- group: auth
  href: https://artifacts.apis.io/mechanofab-com/security/mechanofab-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mechanofab-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mechanofab.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.mechanofab.com/developers/api
- group: docs
  title: ''
  type: Documentation
  url: https://www.mechanofab.com/developers/api
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mechanofab.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mechanofab.com/terms
- group: company
  title: ''
  type: About
  url: https://www.mechanofab.com/about
coverage:
  checked: '2026-11-18'
  detail: The API documentation page is a JavaScript‑rendered site with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://www.mechanofab.com/developers/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-18'
description: MechanoFab is an AI‑native B2B manufacturing platform that helps engineers move from CAD files or part descriptions to reviewed quotes and production with vetted Chinese factories. The platform provides AI‑driven design‑for‑manufacturing checks, process matching, quoting, and end‑to‑end production coordination while keeping technical context and accountability. It offers a developer‑friendly CLI and web console, proprietary knowledge base, and integration with messaging apps for seamless workflow.
layout: provider
modified: '2026-11-18'
name: MechanoFab
nav: Providers
network: true
overview: 'MechanoFab is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Manufacturing, Artificial Intelligence, B2B, Platform, and Engineering.


  MechanoFab''s developer surface includes documentation and 12 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 16.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.44
  coverage:
    artifact_dirs: 10
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 24.9
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.4
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mechanofab-com/mechanofab-com-2026-12-08T230531.png
security:
- kind: domain-security
  name: MechanoFab Domain Security
  slug: mechanofab-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mechanofab-com
tags:
- Manufacturing
- Artificial Intelligence
- B2B
- Platform
- Engineering
website: https://mechanofab.com/
---
