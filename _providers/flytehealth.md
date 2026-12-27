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
- description: FlyteHealth provides clinical weight‑loss and health‑management services; the developer portal is at the documentation page.
  name: FlyteHealth API
  slug: flytehealth-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.flytehealth.com/security/
- group: other
  href: https://artifacts.apis.io/flytehealth/hosts/flytehealth-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flytehealth-hosts.yml
- group: auth
  href: https://artifacts.apis.io/flytehealth/security/flytehealth-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/flytehealth-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/flytehealth/security/flytehealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flytehealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.flytehealth.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.flytehealth.com/terms/
coverage:
  checked: '2026-12-02'
  detail: Documentation page exists but provides no machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://www.flytehealth.com/docs-seek-obesity-certification/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: FlyteHealth is a clinical weight‑loss and health‑management company that offers evidence‑based programs for individuals, employers, and business partners. Their platform combines medical expertise, digital tools, and personalized coaching to help patients achieve sustainable weight loss and improve chronic disease outcomes. FlyteHealth’s services are backed by clinical research and aim to deliver both health benefits and financial value for employers.
image: https://www.flytehealth.com/wp-content/uploads/2024/07/Untitled-5.png
layout: provider
modified: '2026-12-01'
name: FlyteHealth
nav: Providers
network: true
overview: FlyteHealth is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Weight Loss, Clinical, Digital Health, and Employer Benefits.
random_paper: 18
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 6.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.45
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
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
  previous_composite: 5.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FlyteHealth Domain Security
  slug: flytehealth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: FlyteHealth Trust Center
  slug: flytehealth-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: flytehealth
tags:
- Health
- Weight Loss
- Clinical
- Digital Health
- Employer Benefits
website: https://www.flytehealth.com/
---
