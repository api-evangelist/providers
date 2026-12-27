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
- description: Expedition Medicines provides a drug discovery platform API (not publicly documented).
  name: Expedition Medicines API
  slug: expedition-medicines-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/expedition-medicines/hosts/expedition-medicines-hosts.yml
  title: ''
  type: Hosts
  url: hosts/expedition-medicines-hosts.yml
- group: other
  href: https://artifacts.apis.io/expedition-medicines/vendors/expedition-medicines-vendors.yml
  title: ''
  type: Vendors
  url: vendors/expedition-medicines-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://expeditionmedicines.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://expeditionmedicines.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://expeditionmedicines.com/news
- group: other
  title: ''
  type: Leadership
  url: https://expeditionmedicines.com/team
- group: auth
  href: https://artifacts.apis.io/expedition-medicines/security/expedition-medicines-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/expedition-medicines-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://expeditionmedicines.com/
coverage:
  checked: '2026-12-01'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's hosts.
  evidence:
  - status: 404
    url: https://expeditionmedicines.com/openapi.json
  - status: 404
    url: https://api.expeditionmedicines.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Expedition Medicines is a Flagship Pioneering Company focused on generative drug design using AI and proteomics. Their platform aims to design medicines for any protein and patient, expanding the boundaries of medicine. The company provides a drug discovery platform that leverages proprietary proteomic analysis and AI to uncover previously undruggable targets, accelerating therapeutic development for millions of patients.
image: https://exp-meds.transforms.svdcdn.com/production/admin/socialshare-1.jpg?w=1200&h=630&q=82&auto=format%2Cavif&fit=crop&dm=1761141599&s=a9874e40ec4c020509c107a9847c7dff
layout: provider
modified: '2026-12-01'
name: Expedition Medicines
nav: Providers
network: true
overview: Expedition Medicines is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Artificial Intelligence, Drug Discovery, Platform, and Healthcare.
random_paper: 31
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 9.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.75
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Expedition Medicines Domain Security
  slug: expedition-medicines-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: expedition-medicines
tags:
- Biotechnology
- Artificial Intelligence
- Drug Discovery
- Platform
- Healthcare
website: https://expeditionmedicines.com/
---
