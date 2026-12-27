---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
api_count: 1
apis:
- description: PubScope provides journal search and analytics APIs documented at the API Documentation page.
  name: PubScope API
  slug: pubscope-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/pubscope-org/plans/pubscope-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pubscope-org-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pubscope-org/conformance/pubscope-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pubscope-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pubscope-org/llms/pubscope-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pubscope-org-llms.txt
- group: other
  href: https://artifacts.apis.io/pubscope-org/hosts/pubscope-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pubscope-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/pubscope-org/vendors/pubscope-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pubscope-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pubscope.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pubscope.org/privacy
- group: auth
  href: https://artifacts.apis.io/pubscope-org/security/pubscope-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pubscope-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pubscope.org/
- group: docs
  title: ''
  type: Documentation
  url: https://pubscope.org/mcp
coverage:
  checked: '2026-11-22'
  detail: The provider documents its API at https://pubscope.org/api-docs but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract is publicly available.
  evidence:
  - status: 200
    url: https://pubscope.org/api-docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: PubScope is an academic journal intelligence platform that helps researchers find suitable journals, verify indexing, and assess integrity signals. Leveraging open scholarly data and AI, it covers over 46,000 journals across publishers, offering tools like Journal Check, Journal Finder, Paper Review, Reference Check, and an AI Advisor to streamline the publishing process.
image: https://pubscope.org/og.png?v=2
layout: provider
modified: '2026-11-22'
name: PubScope
nav: Providers
network: true
overview: 'PubScope is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Academic, Journals, Artificial Intelligence, and Research.


  PubScope''s developer surface includes documentation and 9 more developer resources.'
plans:
- name: PubScope Plans Pricing
  plan_count: 3
  slug: pubscope-org-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 18.4
      score: 13.3
      weight: 0.15
    base: 18.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.23
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.2
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PubScope Domain Security
  slug: pubscope-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pubscope-org
tags:
- Company
- Academic
- Journals
- Artificial Intelligence
- Research
website: https://pubscope.org/
---
