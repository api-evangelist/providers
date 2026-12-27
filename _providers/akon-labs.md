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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GitNexus platform API providing code indexing and knowledge graph capabilities.
  name: GitNexus API
  slug: gitnexus-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/akon-labs/plans/akon-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/akon-labs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/akon-labs/changelog/akon-labs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/akon-labs-changelog.yml
- group: design
  href: https://artifacts.apis.io/akon-labs/conformance/akon-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/akon-labs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/akon-labs/well-known/akon-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/akon-labs-well-known.yml
- group: other
  href: https://artifacts.apis.io/akon-labs/hosts/akon-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/akon-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/akon-labs/vendors/akon-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/akon-labs-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.akonlabs.com/terms
- group: auth
  title: ''
  type: Security
  url: https://www.akonlabs.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.akonlabs.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.akonlabs.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.akonlabs.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.akonlabs.com/blog
- group: auth
  href: https://artifacts.apis.io/akon-labs/security/akon-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/akon-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://akonlabs.com
coverage:
  checked: '2026-12-08'
  detail: Pricing page loads but no machine‑readable OpenAPI spec is available; attempts to fetch common spec URLs returned 403 or 404.
  evidence:
  - status: 403
    url: https://api.akonlabs.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-08'
description: Akon Labs builds GitNexus, a platform that indexes any codebase into a comprehensive knowledge graph, capturing dependencies, call chains, clusters, and execution flow. This enables developers and AI agents to understand and navigate complex software systems without missing critical connections, facilitating better code analysis, debugging, and automation.
image: https://www.akonlabs.com/opengraph-image
layout: provider
modified: '2026-12-08'
name: Akon Labs
nav: Providers
network: true
overview: 'Akon Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Code Analysis, Knowledge Graph, and Developer Tools.


  Akon Labs'' developer surface includes changelog, pricing, engineering blog, and 11 more developer resources.'
plans:
- name: Akon Labs Plans Pricing
  plan_count: 3
  slug: akon-labs-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 21.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.11
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 23.8
  previous_composite: 23.1
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Akon Labs Domain Security
  slug: akon-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: akon-labs
tags:
- Company
- Artificial Intelligence
- Code Analysis
- Knowledge Graph
- Developer Tools
website: https://akonlabs.com
---
