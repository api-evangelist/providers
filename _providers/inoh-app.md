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
- description: API documentation is provided at the Inoh Docs site but no machine‑readable OpenAPI spec was found.
  name: Inoh API
  slug: inoh-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/inoh-app/hosts/inoh-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inoh-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/inoh-app/vendors/inoh-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inoh-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/inoh-app/security/inoh-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inoh-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inoh.app/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.inoh.app/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.inoh.app/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inoh.app/privacy
coverage:
  checked: '2026-11-12'
  detail: Docs are public but no OpenAPI spec was discovered despite probing common spec URLs on the API host.
  evidence:
  - status: 0
    url: https://api.inoh.app/openapi.json
  - status: 0
    url: https://api.inoh.app/openapi.yaml
  - status: 0
    url: https://api.inoh.app/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: Inoh is a vocabulary‑building application that helps users super‑power their English. It lets you collect words from anywhere, turn them into rich vocabulary cards with pictures, audio and example sentences, and practice them using AI‑driven review sessions. The service offers free, Plus and Pro plans with increasing limits on cards, private AI‑made cards and Claude review sessions, catering to learners of all levels.
image: https://inoh.app/images/og-image.png
layout: provider
modified: '2026-11-12'
name: Inoh
nav: Providers
network: true
overview: 'Inoh is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Vocabulary, Language Learning, Artificial Intelligence, and Mobile App.


  Inoh''s developer surface includes documentation, API reference, and 5 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.44
      facet: regulatory
      mean: 18.4
      score: 2.1
      weight: 0.15
    base: 5.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.27
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Inoh Domain Security
  slug: inoh-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: inoh-app
tags:
- Education
- Vocabulary
- Language Learning
- Artificial Intelligence
- Mobile App
website: https://inoh.app/
---
