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
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Plixlab API provides endpoints for managing plixes, notebooks and AI integrations. Documentation is at https://docs.plixlab.com/.
  name: Plixlab API
  slug: plixlab-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/plixlab-com/plans/plixlab-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plixlab-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/plixlab-com/well-known/plixlab-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/plixlab-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/plixlab-com/hosts/plixlab-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/plixlab-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/plixlab-com/vendors/plixlab-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/plixlab-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plixlab.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plixlab.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.plixlab.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://docs.plixlab.com/
- group: auth
  href: https://artifacts.apis.io/plixlab-com/security/plixlab-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plixlab-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plixlab.com/
coverage:
  checked: '2026-11-21'
  detail: Documentation at https://docs.plixlab.com/ loads a JavaScript‑rendered site with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.plixlab.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-21'
description: Plixlab provides a platform for creating interactive, self‑contained data and code decks called "plixes" that run in browsers or the cloud. Users can build notebooks with Python, NumPy, Plotly and other libraries, integrate AI assistants like Claude, ChatGPT or Copilot, and share visual, reproducible analyses. The service targets scientific, engineering and data‑science workflows, offering lightweight client‑side execution and scalable cloud compute for heavier tasks. Plixlab emphasizes modular, shareable research artifacts and aims to simplify reproducible research and collaborative AI‑augmented analysis.
image: https://www.plixlab.com/opengraph-image-12jlf3?aadd47ccb4683d7e
layout: provider
modified: '2026-11-21'
name: Plixlab
nav: Providers
network: true
overview: 'Plixlab is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Data Science, Reproducible Research, Interactive Notebooks, AI Integration, and Python.


  Plixlab''s developer surface includes pricing, documentation, and 8 more developer resources.'
plans:
- name: Plixlab Plans Pricing
  plan_count: 3
  slug: plixlab-com-plans-pricing
random_paper: 32
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 17.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.14
  coverage:
    artifact_dirs: 8
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Plixlab Domain Security
  slug: plixlab-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: plixlab-com
tags:
- Data Science
- Reproducible Research
- Interactive Notebooks
- AI Integration
- Python
website: https://plixlab.com/
---
