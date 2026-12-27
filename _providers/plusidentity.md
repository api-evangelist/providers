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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/plusidentity/plans/plusidentity-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plusidentity-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/plusidentity/hosts/plusidentity-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/plusidentity-hosts.yml
- group: build
  href: https://artifacts.apis.io/plusidentity/integrations/plusidentity-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/plusidentity-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/plusidentity/vendors/plusidentity-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/plusidentity-vendors.yml
- group: auth
  href: https://artifacts.apis.io/plusidentity/security/plusidentity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plusidentity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.plusidentity.com
coverage:
  checked: '2026-12-23'
  detail: PlusIdentity shipped a Slack-app password manager with browser extensions (last released as 0.0.3 on 2022-07-06) and never published API docs or a contract; on 2026-12-23 www.plusidentity.com and app.plusidentity.com both answered Cloudflare 530 (origin unreachable), the archived site links only to product, pricing, login and legal pages, and github.com/plusidentity holds no public repositories.
  evidence:
  - status: 530
    url: https://www.plusidentity.com
  - status: 530
    url: https://app.plusidentity.com/
  - status: 200
    url: https://web.archive.org/web/20250312073123/https://www.plusidentity.com/
  - status: 200
    url: https://api.github.com/orgs/plusidentity
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: PlusIdentity, Inc. is a New York City startup (Y Combinator Summer 2021) building a password manager for startups, delivered first as a Slack app with a companion web app and browser extensions for Chrome, Edge and Firefox. It positioned itself as a security and identity companion for growing teams, covering password sharing, employee onboarding and offboarding, and SOC 2 / ISO 27001 compliance needs. It publishes no public API or developer program.
layout: provider
modified: '2026-12-23'
name: PlusIdentity
nav: Providers
network: true
overview: PlusIdentity is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Password Management, Security, Cybersecurity, and Identity.
plans:
- name: PlusIdentity Plans Pricing
  plan_count: 3
  slug: plusidentity-plans-pricing
random_paper: 6
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 9.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.46
  coverage:
    artifact_dirs: 6
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PlusIdentity Domain Security
  slug: plusidentity-domain-security
  summary_line: TLSv1.3 · DMARC
slug: plusidentity
tags:
- Company
- Password Management
- Security
- Cybersecurity
- Identity
- Slack Apps
- Startups
website: https://www.plusidentity.com
---
