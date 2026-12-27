---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation and access details are provided on the Nestr website.
  name: Nestr API
  slug: nestr-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/nestr-io/plans/nestr-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nestr-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nestr-io/conformance/nestr-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nestr-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nestr-io/llms/nestr-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nestr-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/nestr-io/well-known/nestr-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nestr-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/nestr-io/hosts/nestr-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nestr-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/nestr-io/vendors/nestr-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nestr-io-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://nestr.io/help/using-nestr
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nestr.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://nestr.io/help/getting-started
- group: auth
  href: https://artifacts.apis.io/nestr-io/security/nestr-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nestr-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nestr.io/
- group: company
  title: ''
  type: Blog
  url: https://nestr.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://nestr.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nestr.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nestr.io/privacy
- group: operate
  title: ''
  type: Contact
  url: https://nestr.io/contact
coverage:
  checked: '2026-11-19'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract could be found despite probing known API hosts.
  evidence:
  - status: unreachable
    url: https://api.nestr.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Nestr is a purpose‑driven platform enabling organisations to start, find, contribute to, evolve and invest in Purposes that align with personal values. It offers tools for Holacracy, Sociocracy and role‑based self‑management, supporting governance, collaboration, communication and structured meetings. Nestr aims to build a world where people contribute to impact they care about, integrating OKRs, projects and daily work within circles and roles.
image: https://cdn.prod.website-files.com/64736cdfcf0509055525f33a/64a3c0313ed50dab58c2df9d_homepage_image_optimised.webp
layout: provider
modified: '2026-11-19'
name: Nestr
nav: Providers
network: true
overview: 'Nestr is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Governance, Collaboration, Role‑Based Work, Holacracy, and Sociocracy.


  Nestr''s developer surface includes support, getting-started guide, engineering blog, pricing, and 12 more developer resources.'
plans:
- name: Nestr Plans Pricing
  plan_count: 1
  slug: nestr-io-plans-pricing
random_paper: 17
score:
  band: emerging
  composite: 24.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 23.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.65
  coverage:
    artifact_dirs: 13
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 24.7
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nestr Domain Security
  slug: nestr-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: nestr-io
tags:
- Governance
- Collaboration
- Role‑Based Work
- Holacracy
- Sociocracy
- AI Agent Governance
- Decentralisation
website: https://nestr.io/
---
