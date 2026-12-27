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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Zetadeck workspace, collaboration, finance features as documented.
  name: Zetadeck API
  slug: zetadeck-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/zetadeck-com/plans/zetadeck-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zetadeck-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/zetadeck-com/llms/zetadeck-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zetadeck-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/zetadeck-com/well-known/zetadeck-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zetadeck-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/zetadeck-com/well-known/zetadeck-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zetadeck-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/zetadeck-com/hosts/zetadeck-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zetadeck-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/zetadeck-com/vendors/zetadeck-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zetadeck-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zetadeck.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zetadeck.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://zetadeck.com/pricing
- group: start
  title: ''
  type: Login
  url: https://zetadeck.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://zetadeck.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://zetadeck.com/docs/workspace-setup
- group: auth
  href: https://artifacts.apis.io/zetadeck-com/security/zetadeck-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zetadeck-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zetadeck.com/
coverage:
  checked: '2026-11-29'
  detail: Documentation is served as a JavaScript‑rendered site with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://zetadeck.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-29'
description: Zetadeck provides an all‑in‑one workspace that integrates tasks, CRM, documents, and finance for small teams. It syncs live bank data to show cash, burn, and runway, offers AI‑assisted drafting of updates, and supports collaboration across tools like Notion, Slack, and Airtable. The platform emphasizes security with two‑factor sign‑in, role‑based access, and encrypted data at rest, while offering free and paid plans for startups.
image: https://zetadeck.com/og-image.png
layout: provider
modified: '2026-11-29'
name: Zetadeck
nav: Providers
network: true
overview: 'Zetadeck is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Workspace, Collaboration, Finance, Artificial Intelligence, and Security.


  Zetadeck''s developer surface includes pricing, documentation, getting-started guide, and 11 more developer resources.'
plans:
- name: Zetadeck Plans Pricing
  plan_count: 2
  slug: zetadeck-com-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 23.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.19
  coverage:
    artifact_dirs: 9
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zetadeck Domain Security
  slug: zetadeck-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zetadeck-com
tags:
- Workspace
- Collaboration
- Finance
- Artificial Intelligence
- Security
website: https://zetadeck.com/
---
